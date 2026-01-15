"""Hybrid transcript fetcher with multiple fallback sources."""

import os
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    NoTranscriptFound,
    TranscriptsDisabled,
    VideoUnavailable,
)

from ytts.config import get_settings
from ytts.database.models import TranscriptSource


@dataclass
class TranscriptResult:
    """Result from transcript fetching."""

    content: str
    source: TranscriptSource
    language: str
    is_auto_generated: bool
    word_count: int


class TranscriptFetcher:
    """Fetches transcripts using a hybrid approach with multiple fallback sources."""

    def __init__(self):
        self.settings = get_settings()
        self._whisper_model = None

    def fetch(self, video_id: str) -> Optional[TranscriptResult]:
        """Fetch transcript for a video using available sources.

        Tries sources in order:
        1. YouTube manual captions
        2. YouTube auto-generated captions
        3. Local Whisper transcription

        Args:
            video_id: YouTube video ID.

        Returns:
            TranscriptResult if successful, None if all sources fail.
        """
        # Try YouTube transcript API first (free, fast)
        result = self._fetch_youtube_transcript(video_id)
        if result:
            return result

        # Fall back to local Whisper
        result = self._fetch_whisper_transcript(video_id)
        if result:
            return result

        return None

    def _fetch_youtube_transcript(self, video_id: str) -> Optional[TranscriptResult]:
        """Fetch transcript from YouTube captions."""
        try:
            # Try to get transcript list
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

            # Prefer manual transcripts
            try:
                transcript = transcript_list.find_manually_created_transcript(["en", "en-US"])
                is_auto = False
                source = TranscriptSource.YOUTUBE_MANUAL
            except NoTranscriptFound:
                # Fall back to auto-generated
                try:
                    transcript = transcript_list.find_generated_transcript(["en", "en-US"])
                    is_auto = True
                    source = TranscriptSource.YOUTUBE_AUTO
                except NoTranscriptFound:
                    # Try any available transcript and translate
                    try:
                        transcript = transcript_list.find_transcript(
                            list(transcript_list._manually_created_transcripts.keys())
                            + list(transcript_list._generated_transcripts.keys())
                        )
                        transcript = transcript.translate("en")
                        is_auto = True
                        source = TranscriptSource.YOUTUBE_AUTO
                    except Exception:
                        return None

            # Fetch the transcript content
            transcript_data = transcript.fetch()

            # Combine all text segments
            content = " ".join(item["text"] for item in transcript_data)
            word_count = len(content.split())

            return TranscriptResult(
                content=content,
                source=source,
                language=transcript.language_code,
                is_auto_generated=is_auto,
                word_count=word_count,
            )

        except (TranscriptsDisabled, VideoUnavailable, NoTranscriptFound):
            return None
        except Exception:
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

        except Exception:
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
                "format": "bestaudio/best",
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

        except Exception:
            return None

    def _transcribe_with_whisper(self, audio_path: Path) -> Optional[str]:
        """Transcribe audio file with faster-whisper."""
        try:
            from faster_whisper import WhisperModel

            # Lazy load model
            if self._whisper_model is None:
                self._whisper_model = WhisperModel(
                    self.settings.whisper_model,
                    device=self.settings.whisper_device,
                    compute_type="int8" if self.settings.whisper_device == "cpu" else "float16",
                )

            segments, info = self._whisper_model.transcribe(
                str(audio_path),
                beam_size=5,
                language="en",
            )

            # Combine all segments
            content = " ".join(segment.text.strip() for segment in segments)
            return content

        except Exception:
            return None

    def cleanup_audio(self, video_id: str) -> None:
        """Remove cached audio file for a video."""
        audio_path = self.settings.audio_cache_dir / f"{video_id}.mp3"
        if audio_path.exists():
            audio_path.unlink()
