"""LLM-based video content analysis using Claude API."""

import json
import time
from dataclasses import dataclass
from typing import Optional

import anthropic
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

    def analyze_single(self, video: Video, transcript: Transcript) -> Optional[AnalysisResult]:
        """Analyze a single video transcript.

        Args:
            video: Video model instance.
            transcript: Transcript model instance.

        Returns:
            AnalysisResult if successful, None otherwise.
        """
        # Truncate transcript if too long (leave room for prompt and response)
        max_transcript_chars = 20000
        transcript_text = transcript.content[:max_transcript_chars]
        if len(transcript.content) > max_transcript_chars:
            transcript_text += "... [truncated]"

        prompt = ANALYSIS_PROMPT.format(
            title=video.title,
            channel=video.channel_name or "Unknown",
            duration=video.duration_formatted,
            transcript=transcript_text,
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

    def analyze_batch(
        self,
        videos_with_transcripts: list[tuple[Video, Transcript]],
    ) -> dict[str, Optional[AnalysisResult]]:
        """Analyze multiple videos using Message Batches API.

        Args:
            videos_with_transcripts: List of (Video, Transcript) tuples.

        Returns:
            Dict mapping video_id to AnalysisResult.
        """
        if not videos_with_transcripts:
            return {}

        # Prepare batch requests
        requests = []
        for video, transcript in videos_with_transcripts:
            max_transcript_chars = 20000
            transcript_text = transcript.content[:max_transcript_chars]
            if len(transcript.content) > max_transcript_chars:
                transcript_text += "... [truncated]"

            prompt = ANALYSIS_PROMPT.format(
                title=video.title,
                channel=video.channel_name or "Unknown",
                duration=video.duration_formatted,
                transcript=transcript_text,
            )

            # Use video_id + source as unique key for batch results
            custom_id = f"{video.video_id}_{transcript.source}"
            requests.append({
                "custom_id": custom_id,
                "params": {
                    "model": self.settings.llm_model,
                    "max_tokens": 1024,
                    "messages": [{"role": "user", "content": prompt}],
                },
            })

        try:
            # Submit batch
            batch = self.client.messages.batches.create(requests=requests)

            # Poll for completion
            while batch.processing_status != "ended":
                time.sleep(30)  # Check every 30 seconds
                batch = self.client.messages.batches.retrieve(batch.id)

            # Process results
            results = {}
            for result in self.client.messages.batches.results(batch.id):
                custom_id = result.custom_id  # Format: video_id_source
                if result.result.type == "succeeded":
                    content = result.result.message.content[0].text
                    results[custom_id] = self._parse_response(content, self.settings.llm_model)
                else:
                    results[custom_id] = None

            return results

        except anthropic.APIError as e:
            raise RuntimeError(f"Anthropic Batch API error: {e}")

    def _parse_response(self, content: str, model: str) -> Optional[AnalysisResult]:
        """Parse JSON response from LLM."""
        import re

        original_content = content
        content = content.strip()

        # Normalize curly/smart quotes to straight quotes (Claude sometimes outputs these)
        content = content.replace('"', '"').replace('"', '"')
        content = content.replace(''', "'").replace(''', "'")

        # Fix single-quoted string values (e.g., "key": 'value' -> "key": "value")
        content = self._fix_single_quoted_values(content)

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

    def _fix_single_quoted_values(self, content: str) -> str:
        """Fix JSON with single-quoted string values (e.g., "key": 'value' -> "key": "value")."""
        import re

        # Pattern to match: "key": 'value' (single-quoted value after a colon)
        # This handles the case where the LLM outputs single quotes as string delimiters
        def replace_single_quoted(match):
            key_part = match.group(1)  # The "key": part
            value = match.group(2)  # The content inside single quotes
            # Escape any double quotes inside the value
            value = value.replace('"', '\\"')
            return f'{key_part}"{value}"'

        # Match "key": 'value' patterns, handling escaped single quotes inside
        # The value can contain escaped single quotes (\') which should be preserved
        pattern = r'("[\w_]+":\s*)\'((?:[^\'\\]|\\.)*)\'(?=\s*[,}\]])'
        content = re.sub(pattern, replace_single_quoted, content)

        return content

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
