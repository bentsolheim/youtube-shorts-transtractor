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
        try:
            # Try to extract JSON from response
            content = content.strip()

            # Handle markdown code blocks
            if content.startswith("```"):
                lines = content.split("\n")
                content = "\n".join(lines[1:-1])

            data = json.loads(content)

            return AnalysisResult(
                primary_category=data.get("primary_category", "other"),
                subcategory=data.get("subcategory", ""),
                summary=data.get("summary", ""),
                takeaways=data.get("takeaways", []),
                topics=data.get("topics", []),
                tags=data.get("tags", []),
                raw_response=content,
                model_used=model,
            )

        except json.JSONDecodeError:
            return None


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
