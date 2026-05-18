"""LLM-based video content analysis using Claude API."""

import asyncio
import json
import logging
from dataclasses import dataclass
from typing import Optional

import anthropic

logger = logging.getLogger(__name__)
from sqlalchemy.orm import Session

from ytts.analysis.prompts import ANALYSIS_PROMPT
from ytts.config import get_settings
from ytts.database.models import Analysis, Transcript, Video


@dataclass
class AnalysisResult:
    """Result from LLM analysis."""

    primary_category: str
    subcategory: str
    summary: str
    takeaways: list[str]
    topics: list[str]
    tags: list[str]
    raw_response: str
    model_used: str


class VideoAnalyzer:
    """Analyzes video transcripts using Claude API."""

    def __init__(self):
        self.settings = get_settings()
        if not self.settings.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY not set in environment")
        self.client = anthropic.Anthropic(api_key=self.settings.anthropic_api_key)
        self.async_client = anthropic.AsyncAnthropic(api_key=self.settings.anthropic_api_key)

    def analyze_single(self, video: Video, transcript: Transcript) -> Optional[AnalysisResult]:
        """Analyze a single video transcript.

        Args:
            video: Video model instance.
            transcript: Transcript model instance.

        Returns:
            AnalysisResult if successful, None otherwise.
        """
        prompt = ANALYSIS_PROMPT.format(
            title=video.title,
            channel=video.channel_name or "Unknown",
            duration=video.duration_formatted,
            transcript=transcript.content,
        )

        try:
            response = self.client.messages.create(
                model=self.settings.llm_model,
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}],
            )

            # Parse response
            content = response.content[0].text
            return self._parse_response(content, self.settings.llm_model)

        except anthropic.APIError as e:
            raise RuntimeError(f"Anthropic API error: {e}")

    async def _analyze_single_async(
        self,
        video: Video,
        transcript: Transcript,
    ) -> tuple[str, Optional[AnalysisResult], Optional[dict]]:
        """Analyze a single video transcript asynchronously with retry logic.

        Args:
            video: Video model instance.
            transcript: Transcript model instance.

        Returns:
            Tuple of (custom_id, AnalysisResult or None, error_info or None).
            error_info contains {"type": "rate_limit"|"overloaded"|"payload_too_large", ...}
        """
        prompt = ANALYSIS_PROMPT.format(
            title=video.title,
            channel=video.channel_name or "Unknown",
            duration=video.duration_formatted,
            transcript=transcript.content,
        )

        custom_id = f"{video.video_id}_{transcript.source}"

        # Check for payload too large before sending
        from ytts.analysis.retry import (
            is_payload_too_large,
            is_overloaded_error,
            is_rate_limit_error,
            get_backoff_delay,
            OVERLOAD_RETRY_DELAY,
        )

        if is_payload_too_large(prompt):
            logger.warning(f"Payload too large for {video.video_id} (transcript: {len(transcript.content)} chars)")
            return (custom_id, None, {"type": "payload_too_large"})

        # Retry loop
        attempt = 0
        last_error = None

        while True:
            try:
                response = await self.async_client.messages.create(
                    model=self.settings.llm_model,
                    max_tokens=1024,
                    messages=[{"role": "user", "content": prompt}],
                )
                content = response.content[0].text
                result = self._parse_response(content, self.settings.llm_model)
                return (custom_id, result, None)

            except anthropic.APIError as e:
                last_error = e
                delay = get_backoff_delay(attempt, e)

                if delay is not None:
                    error_type = "overloaded" if is_overloaded_error(e) else "rate_limit"
                    logger.warning(f"API {error_type} for {video.video_id}, waiting {delay}s (attempt {attempt + 1})")
                    await asyncio.sleep(delay)
                    attempt += 1
                else:
                    # Max retries exceeded or non-retryable error
                    error_type = None
                    if is_overloaded_error(e):
                        error_type = "overloaded"
                    elif is_rate_limit_error(e):
                        error_type = "rate_limit"
                    logger.error(f"API error for {video.video_id}: {e}")
                    return (custom_id, None, {"type": error_type, "error": str(e)})

    def analyze_batch(
        self,
        videos_with_transcripts: list[tuple[Video, Transcript]],
    ) -> dict[str, tuple[Optional[AnalysisResult], Optional[dict]]]:
        """Analyze multiple videos using parallel async API calls.

        Args:
            videos_with_transcripts: List of (Video, Transcript) tuples.

        Returns:
            Dict mapping custom_id (video_id_source) to (AnalysisResult, error_info).
            error_info is None on success, or dict with error details on failure.
        """
        if not videos_with_transcripts:
            return {}

        async def run_all():
            semaphore = asyncio.Semaphore(10)  # Limit to 10 concurrent requests

            async def bounded_analyze(video: Video, transcript: Transcript):
                async with semaphore:
                    return await self._analyze_single_async(video, transcript)

            tasks = [
                bounded_analyze(video, transcript)
                for video, transcript in videos_with_transcripts
            ]
            return await asyncio.gather(*tasks, return_exceptions=True)

        logger.info(f"Analyzing {len(videos_with_transcripts)} transcripts in parallel...")
        results_list = asyncio.run(run_all())

        # Convert list of tuples to dict, including error info
        results = {}
        for item in results_list:
            if isinstance(item, Exception):
                logger.error(f"Analysis failed: {item}")
            elif item is not None:
                custom_id, result, error_info = item
                results[custom_id] = (result, error_info)

        return results

    def _parse_response(self, content: str, model: str) -> Optional[AnalysisResult]:
        """Parse JSON response from LLM."""
        import re

        original_content = content
        content = content.strip()

        # Normalize curly/smart quotes to straight quotes (Claude sometimes outputs these)
        content = content.replace('"', '"').replace('"', '"')
        content = content.replace(''', "'").replace(''', "'")

        # Strategy 1: Try direct JSON parse
        try:
            data = json.loads(content)
            return self._build_result(data, original_content, model)
        except json.JSONDecodeError:
            pass

        # Strategy 2: Extract from markdown code block (```json ... ```)
        code_block_match = re.search(r'```(?:json)?\s*\n(.*?)\n```', content, re.DOTALL)
        if code_block_match:
            try:
                data = json.loads(code_block_match.group(1).strip())
                return self._build_result(data, original_content, model)
            except json.JSONDecodeError:
                pass

        # Strategy 3: Find JSON object anywhere in response
        json_match = re.search(r'\{[^{}]*"primary_category"[^{}]*\}', content, re.DOTALL)
        if json_match:
            # Try to find the full JSON object by matching braces
            start = content.find('{')
            if start != -1:
                brace_count = 0
                end = start
                for i, char in enumerate(content[start:], start):
                    if char == '{':
                        brace_count += 1
                    elif char == '}':
                        brace_count -= 1
                        if brace_count == 0:
                            end = i + 1
                            break
                try:
                    data = json.loads(content[start:end])
                    return self._build_result(data, original_content, model)
                except json.JSONDecodeError:
                    pass

        # Strategy 4: Try to repair JSON with unescaped quotes
        repaired = self._repair_json_quotes(content)
        if repaired:
            try:
                data = json.loads(repaired)
                return self._build_result(data, original_content, model)
            except json.JSONDecodeError:
                pass

        return None

    def _repair_json_quotes(self, content: str) -> Optional[str]:
        """Try to repair JSON with unescaped quotes inside string values."""
        import re

        # Find the JSON object
        start = content.find('{')
        end = content.rfind('}')
        if start == -1 or end == -1:
            return None

        json_str = content[start:end + 1]

        # Use a state machine approach to find and fix unescaped quotes
        result = []
        i = 0
        in_string = False
        string_start = -1

        while i < len(json_str):
            char = json_str[i]

            if char == '"' and (i == 0 or json_str[i - 1] != '\\'):
                if not in_string:
                    # Starting a string
                    in_string = True
                    string_start = i
                    result.append(char)
                else:
                    # Check if this is the end of the string or an unescaped internal quote
                    # Look ahead to see if this looks like end of string
                    rest = json_str[i + 1:].lstrip()
                    if rest and rest[0] in ',}]:\n':
                        # This is the end of the string
                        in_string = False
                        result.append(char)
                    else:
                        # This is an internal quote that needs escaping
                        result.append('\\"')
            else:
                result.append(char)

            i += 1

        return ''.join(result)

    def _build_result(self, data: dict, raw_response: str, model: str) -> AnalysisResult:
        """Build AnalysisResult from parsed data."""
        return AnalysisResult(
            primary_category=data.get("primary_category", "other"),
            subcategory=data.get("subcategory", ""),
            summary=data.get("summary", ""),
            takeaways=data.get("takeaways", []),
            topics=data.get("topics", []),
            tags=data.get("tags", []),
            raw_response=raw_response,
            model_used=model,
        )


def save_analysis(session: Session, transcript_id: int, result: AnalysisResult) -> Analysis:
    """Save analysis result to database.

    Args:
        session: Database session.
        transcript_id: Transcript ID to link analysis to.
        result: Analysis result from LLM.

    Returns:
        Created or updated Analysis model.
    """
    # Check for existing analysis
    existing = session.query(Analysis).filter_by(transcript_id=transcript_id).first()

    if existing:
        existing.primary_category = result.primary_category
        existing.subcategory = result.subcategory
        existing.summary = result.summary
        existing.takeaways = json.dumps(result.takeaways)
        existing.topics = json.dumps(result.topics)
        existing.tags = json.dumps(result.tags)
        existing.raw_response = result.raw_response
        existing.model_used = result.model_used
        return existing

    analysis = Analysis(
        transcript_id=transcript_id,
        primary_category=result.primary_category,
        subcategory=result.subcategory,
        summary=result.summary,
        takeaways=json.dumps(result.takeaways),
        topics=json.dumps(result.topics),
        tags=json.dumps(result.tags),
        raw_response=result.raw_response,
        model_used=result.model_used,
    )
    session.add(analysis)
    return analysis
