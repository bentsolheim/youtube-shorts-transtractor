"""Hybrid transcript fetcher with ElevenLabs as primary source."""

import json
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    NoTranscriptFound,
    TranscriptsDisabled,
    VideoUnavailable,
)

from ytts.config import get_settings
from ytts.database.models import ErrorCode, TranscriptAvailability, TranscriptSource


class TransientFetchError(Exception):
    """Raised when a transcript fetch fails with a transient error that should be retried."""

    pass


class QuotaExceededError(Exception):
    """Raised when ElevenLabs quota is exceeded - process should exit."""

    pass


@dataclass
class TranscriptResult:
    """Result from transcript fetching."""

    content: str
    source: TranscriptSource
    language: str
    is_auto_generated: bool
    word_count: int
    # ElevenLabs-specific fields
    speakers_detected: Optional[int] = None
    speaker_segments: Optional[list[dict]] = None
    audio_events: Optional[list[dict]] = None


class TranscriptFetcher:
    """Fetches transcripts with ElevenLabs as primary source."""

    def __init__(self):
        self.settings = get_settings()
        self._elevenlabs_client = None
        self._youtube_api = YouTubeTranscriptApi()

        # Track fetch results (set during fetch_all)
        self.youtube_availability: Optional[TranscriptAvailability] = None
        self.error_code: Optional[ErrorCode] = None
        self.error_message: Optional[str] = None

    def fetch(self, video_id: str) -> Optional[TranscriptResult]:
        """Fetch transcript using fallback chain.

        Tries sources in order:
        1. YouTube manual captions (free, fast)
        2. YouTube auto-generated captions (free)
        3. ElevenLabs API (paid, best quality, speaker diarization)
        4. Local Whisper transcription (free, slow)

        Args:
            video_id: YouTube video ID.

        Returns:
            TranscriptResult if successful, None if all sources fail.
        """
        results = self.fetch_all(video_id)
        return results[0] if results else None

    def fetch_all(
        self,
        video_id: str,
        sources: Optional[list[TranscriptSource]] = None,
    ) -> list[TranscriptResult]:
        """Fetch transcripts from multiple sources.

        Args:
            video_id: YouTube video ID.
            sources: List of sources to try. If None, tries all available sources.

        Returns:
            List of TranscriptResults from all successful sources.

        After calling, check self.youtube_availability, self.error_code,
        and self.error_message for detailed status.
        """
        # Reset tracking attributes
        self.youtube_availability = None
        self.error_code = None
        self.error_message = None

        if sources is None:
            sources = [
                TranscriptSource.YOUTUBE_MANUAL,
                TranscriptSource.YOUTUBE_AUTO,
                TranscriptSource.ELEVENLABS_API,
                TranscriptSource.WHISPER_LOCAL,
            ]

        results = []

        for source in sources:
            try:
                result = self._fetch_from_source(video_id, source)
                if result:
                    results.append(result)
            except TransientFetchError:
                # Transient errors should propagate - don't fall back to other sources
                # Discard any results already collected; we want to retry this source
                raise

        # If no results and no error_code set, mark as all sources exhausted
        if not results and self.error_code is None:
            self.error_code = ErrorCode.ALL_SOURCES_EXHAUSTED
            self.error_message = "No transcript available from any source"

        return results

    def _fetch_from_source(
        self, video_id: str, source: TranscriptSource
    ) -> Optional[TranscriptResult]:
        """Fetch transcript from a specific source."""
        if source == TranscriptSource.YOUTUBE_MANUAL:
            return self._fetch_youtube_transcript(video_id, manual_only=True)
        elif source == TranscriptSource.YOUTUBE_AUTO:
            return self._fetch_youtube_transcript(video_id, auto_only=True)
        elif source == TranscriptSource.ELEVENLABS_API:
            return self._fetch_elevenlabs_transcript(video_id)
        elif source == TranscriptSource.WHISPER_LOCAL:
            return self._fetch_whisper_transcript(video_id)
        return None

    def _fetch_youtube_transcript(
        self,
        video_id: str,
        manual_only: bool = False,
        auto_only: bool = False,
    ) -> Optional[TranscriptResult]:
        """Fetch transcript from YouTube captions."""
        try:
            transcript_list = self._youtube_api.list(video_id)

            transcript = None
            is_auto = False
            source = TranscriptSource.YOUTUBE_AUTO

            if manual_only:
                try:
                    transcript = transcript_list.find_manually_created_transcript(["en", "en-US"])
                    is_auto = False
                    source = TranscriptSource.YOUTUBE_MANUAL
                except NoTranscriptFound:
                    return None
            elif auto_only:
                try:
                    transcript = transcript_list.find_generated_transcript(["en", "en-US"])
                    is_auto = True
                    source = TranscriptSource.YOUTUBE_AUTO
                except NoTranscriptFound:
                    # Try any transcript and translate
                    try:
                        # Get all available language codes by iterating the transcript list
                        available = [t.language_code for t in transcript_list]
                        if available:
                            transcript = transcript_list.find_transcript(available)
                            transcript = transcript.translate("en")
                            is_auto = True
                            source = TranscriptSource.YOUTUBE_AUTO
                    except Exception as e:
                        logger.warning(f"YouTube translation fallback failed: {type(e).__name__}")
                        return None
            else:
                # Original behavior: prefer manual, fall back to auto
                try:
                    transcript = transcript_list.find_manually_created_transcript(["en", "en-US"])
                    is_auto = False
                    source = TranscriptSource.YOUTUBE_MANUAL
                except NoTranscriptFound:
                    try:
                        transcript = transcript_list.find_generated_transcript(["en", "en-US"])
                        is_auto = True
                        source = TranscriptSource.YOUTUBE_AUTO
                    except NoTranscriptFound:
                        return None

            if transcript is None:
                return None

            # Fetch the transcript content
            transcript_data = transcript.fetch()
            content = " ".join(item.text for item in transcript_data)
            word_count = len(content.split())

            # Mark YouTube captions as available
            self.youtube_availability = TranscriptAvailability.AVAILABLE

            return TranscriptResult(
                content=content,
                source=source,
                language=transcript.language_code,
                is_auto_generated=is_auto,
                word_count=word_count,
            )

        except TranscriptsDisabled:
            logger.warning(f"YouTube transcripts disabled for {video_id}")
            self.youtube_availability = TranscriptAvailability.DISABLED
            return None
        except VideoUnavailable:
            logger.warning(f"YouTube video unavailable: {video_id}")
            self.youtube_availability = TranscriptAvailability.UNKNOWN
            self.error_code = ErrorCode.VIDEO_UNAVAILABLE
            self.error_message = "Video is unavailable on YouTube"
            return None
        except NoTranscriptFound:
            logger.warning(f"No YouTube transcript found for {video_id}")
            self.youtube_availability = TranscriptAvailability.NOT_FOUND
            return None
        except Exception as e:
            # Extract just the error type, not the full verbose message
            error_type = type(e).__name__
            logger.warning(f"YouTube transcript failed for {video_id}: {error_type}")
            self.youtube_availability = TranscriptAvailability.UNKNOWN
            return None

    def _fetch_elevenlabs_transcript(self, video_id: str) -> Optional[TranscriptResult]:
        """Fetch transcript from ElevenLabs Scribe API with speaker diarization."""
        if not self.settings.elevenlabs_api_key:
            return None

        try:
            # Download audio first (reuse existing method)
            audio_path = self._download_audio(video_id)
            if not audio_path:
                return None

            # Lazy load ElevenLabs client
            if self._elevenlabs_client is None:
                from elevenlabs import ElevenLabs

                self._elevenlabs_client = ElevenLabs(api_key=self.settings.elevenlabs_api_key)

            # Transcribe with speaker diarization and audio event tagging
            with open(audio_path, "rb") as f:
                result = self._elevenlabs_client.speech_to_text.convert(
                    model_id="scribe_v1",
                    file=f,
                    diarize=True,
                    tag_audio_events=True,
                    timestamps_granularity="word",
                )

            if not result or not result.text:
                return None

            # Extract full text
            content = result.text
            word_count = len(content.split())

            # Extract speaker segments
            speaker_segments = []
            speakers_detected = set()

            if hasattr(result, "words") and result.words:
                current_speaker = None
                current_segment = {"speaker": None, "text": "", "start": None, "end": None}

                for word in result.words:
                    speaker_id = getattr(word, "speaker_id", None)
                    if speaker_id is not None:
                        speakers_detected.add(speaker_id)

                    if speaker_id != current_speaker:
                        # Save previous segment if it has content
                        if current_segment["text"]:
                            speaker_segments.append(current_segment)
                        # Start new segment
                        current_segment = {
                            "speaker": speaker_id,
                            "text": getattr(word, "text", ""),
                            "start": getattr(word, "start", None),
                            "end": getattr(word, "end", None),
                        }
                        current_speaker = speaker_id
                    else:
                        # Continue current segment
                        current_segment["text"] += " " + getattr(word, "text", "")
                        current_segment["end"] = getattr(word, "end", None)

                # Don't forget the last segment
                if current_segment["text"]:
                    speaker_segments.append(current_segment)

            # Extract audio events
            audio_events = []
            if hasattr(result, "audio_events") and result.audio_events:
                for event in result.audio_events:
                    audio_events.append({
                        "type": getattr(event, "type", "unknown"),
                        "start": getattr(event, "start", None),
                        "end": getattr(event, "end", None),
                    })

            return TranscriptResult(
                content=content,
                source=TranscriptSource.ELEVENLABS_API,
                language=getattr(result, "language_code", "en") or "en",
                is_auto_generated=True,
                word_count=word_count,
                speakers_detected=len(speakers_detected) if speakers_detected else None,
                speaker_segments=speaker_segments if speaker_segments else None,
                audio_events=audio_events if audio_events else None,
            )

        except Exception as e:
            error_str = str(e).lower()
            # Quota exceeded - fatal error, process should exit
            if "quota_exceeded" in error_str:
                self.error_code = ErrorCode.ELEVENLABS_QUOTA_EXCEEDED
                self.error_message = f"ElevenLabs quota exceeded: {e}"
                logger.error(f"ElevenLabs quota exceeded - stopping process")
                raise QuotaExceededError(self.error_message)
            # Transient errors should be retried, not fall back to other sources
            if any(
                term in error_str
                for term in ["timeout", "timed out", "connection", "rate limit", "503", "502", "504"]
            ):
                self.error_code = ErrorCode.ELEVENLABS_TRANSIENT
                self.error_message = f"ElevenLabs transient error: {e}"
                raise TransientFetchError(self.error_message)
            # Non-transient errors (e.g., invalid API key, unsupported format) fall back
            logger.warning(f"ElevenLabs error (non-transient): {e}")
            self.error_code = ErrorCode.ELEVENLABS_FAILED
            self.error_message = f"ElevenLabs error: {e}"
            return None

    def _fetch_whisper_transcript(self, video_id: str) -> Optional[TranscriptResult]:
        """Fetch transcript using local Whisper transcription."""
        try:
            # Download audio
            audio_path = self._download_audio(video_id)
            if not audio_path:
                return None

            # Transcribe with Whisper
            content = self._transcribe_with_whisper(audio_path)
            if not content:
                return None

            word_count = len(content.split())

            return TranscriptResult(
                content=content,
                source=TranscriptSource.WHISPER_LOCAL,
                language="en",
                is_auto_generated=True,
                word_count=word_count,
            )

        except Exception as e:
            logger.warning(f"Whisper transcription failed: {e}")
            self.error_code = ErrorCode.WHISPER_FAILED
            self.error_message = f"Whisper transcription failed: {e}"
            return None

    def _download_audio(self, video_id: str) -> Optional[Path]:
        """Download audio from YouTube video."""
        try:
            import yt_dlp

            # Create temp directory for audio
            self.settings.audio_cache_dir.mkdir(parents=True, exist_ok=True)
            output_path = self.settings.audio_cache_dir / f"{video_id}.mp3"

            # Skip if already downloaded
            if output_path.exists():
                return output_path

            ydl_opts = {
                # Prefer m4a/webm audio formats that work without JS runtime
                # 140=m4a 128k, 251=webm opus 128k, 250=webm opus 64k, 249=webm opus 48k
                "format": "140/251/250/249/bestaudio/best",
                "postprocessors": [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "192",
                    }
                ],
                "outtmpl": str(self.settings.audio_cache_dir / "%(id)s.%(ext)s"),
                "quiet": True,
                "no_warnings": True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([f"https://www.youtube.com/watch?v={video_id}"])

            return output_path if output_path.exists() else None

        except Exception as e:
            error_str = str(e).lower()
            logger.warning(f"Audio download failed for {video_id}")
            # Check if it's a video unavailable error
            if "unavailable" in error_str or "private" in error_str or "removed" in error_str:
                self.error_code = ErrorCode.VIDEO_UNAVAILABLE
                self.error_message = f"Video unavailable: {e}"
            else:
                self.error_code = ErrorCode.AUDIO_DOWNLOAD_FAILED
                self.error_message = f"Audio download failed: {e}"
            return None

    def _transcribe_with_whisper(self, audio_path: Path) -> Optional[str]:
        """Transcribe audio file with faster-whisper (uses shared singleton model)."""
        try:
            from ytts.transcripts.whisper_singleton import transcribe_audio

            return transcribe_audio(
                audio_path,
                self.settings.whisper_model,
                self.settings.whisper_device,
            )

        except Exception as e:
            logger.warning(f"Whisper transcription failed: {type(e).__name__}")
            return None

    def cleanup_audio(self, video_id: str) -> None:
        """Remove cached audio file for a video."""
        audio_path = self.settings.audio_cache_dir / f"{video_id}.mp3"
        if audio_path.exists():
            audio_path.unlink()
