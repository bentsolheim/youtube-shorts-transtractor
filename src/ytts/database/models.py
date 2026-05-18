"""SQLAlchemy database models for tracking video processing state."""

from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    create_engine,
    event,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker


class Base(DeclarativeBase):
    pass


class VideoStatus(str, Enum):
    PENDING = "pending"
    TRANSCRIPT_FETCHED = "transcript_fetched"
    ANALYZED = "analyzed"
    COMPLETED = "completed"
    FAILED = "failed"


class TranscriptSource(str, Enum):
    YOUTUBE_MANUAL = "youtube_manual"
    YOUTUBE_AUTO = "youtube_auto"
    ELEVENLABS_API = "elevenlabs_api"
    WHISPER_LOCAL = "whisper_local"
    WHISPER_API = "whisper_api"


class TranscriptAvailability(str, Enum):
    """YouTube transcript availability status (metadata, not an error)."""

    AVAILABLE = "available"  # YouTube has captions for this video
    DISABLED = "disabled"  # Uploader disabled captions
    NOT_FOUND = "not_found"  # No captions in any language
    UNKNOWN = "unknown"  # Haven't checked yet


class ErrorCode(str, Enum):
    """Processing error codes for failed videos."""

    # Video access errors
    VIDEO_UNAVAILABLE = "video_unavailable"  # Video deleted/private on YouTube

    # Transcript fetching errors
    AUDIO_DOWNLOAD_FAILED = "audio_download_failed"  # yt-dlp failed to download
    WHISPER_FAILED = "whisper_failed"  # Whisper transcription failed
    ELEVENLABS_FAILED = "elevenlabs_failed"  # ElevenLabs API error (non-transient)
    ELEVENLABS_TRANSIENT = "elevenlabs_transient"  # ElevenLabs timeout/rate limit
    ELEVENLABS_QUOTA_EXCEEDED = "elevenlabs_quota_exceeded"  # ElevenLabs quota exhausted

    # Analysis errors
    ANALYSIS_FAILED = "analysis_failed"  # LLM batch analysis failed
    ANALYSIS_PARSE_FAILED = "analysis_parse_failed"  # Failed to parse LLM response
    PAYLOAD_TOO_LARGE = "payload_too_large"  # Transcript exceeds API token limits

    # Generic
    ALL_SOURCES_EXHAUSTED = "all_sources_exhausted"  # All transcript sources failed
    UNKNOWN = "unknown"  # Catch-all for unexpected errors


class Video(Base):
    """Core video metadata from YouTube API."""

    __tablename__ = "videos"

    id: Mapped[int] = mapped_column(primary_key=True)
    video_id: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    channel_id: Mapped[Optional[str]] = mapped_column(String(50))
    channel_name: Mapped[Optional[str]] = mapped_column(String(200))
    description: Mapped[Optional[str]] = mapped_column(Text)
    duration_seconds: Mapped[Optional[int]] = mapped_column(Integer)
    published_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    liked_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    thumbnail_url: Mapped[Optional[str]] = mapped_column(String(500))

    # Processing state
    status: Mapped[str] = mapped_column(
        String(50), default=VideoStatus.PENDING.value, index=True
    )
    transcript_source: Mapped[Optional[str]] = mapped_column(String(50))

    # YouTube transcript availability (metadata, not an error)
    youtube_transcript_availability: Mapped[Optional[str]] = mapped_column(String(20))

    # Error tracking
    error_code: Mapped[Optional[str]] = mapped_column(String(50))
    error_message: Mapped[Optional[str]] = mapped_column(Text)
    retry_count: Mapped[int] = mapped_column(Integer, default=0)

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    transcript_fetched_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    analyzed_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    exported_at: Mapped[Optional[datetime]] = mapped_column(DateTime)

    # Relationships
    transcripts: Mapped[list["Transcript"]] = relationship(
        back_populates="video", cascade="all, delete-orphan"
    )

    @property
    def transcript(self) -> Optional["Transcript"]:
        """Get the best available transcript (for backward compatibility)."""
        if not self.transcripts:
            return None
        # Priority: manual > elevenlabs > youtube_auto > whisper
        priority = {
            TranscriptSource.YOUTUBE_MANUAL.value: 0,
            TranscriptSource.ELEVENLABS_API.value: 1,
            TranscriptSource.YOUTUBE_AUTO.value: 2,
            TranscriptSource.WHISPER_LOCAL.value: 3,
            TranscriptSource.WHISPER_API.value: 4,
        }
        return min(self.transcripts, key=lambda t: priority.get(t.source, 99))

    @property
    def duration_formatted(self) -> str:
        """Format duration as HH:MM:SS or MM:SS."""
        if not self.duration_seconds:
            return "Unknown"
        hours, remainder = divmod(self.duration_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        if hours:
            return f"{hours}:{minutes:02d}:{seconds:02d}"
        return f"{minutes}:{seconds:02d}"

    @property
    def youtube_url(self) -> str:
        return f"https://www.youtube.com/watch?v={self.video_id}"


class Transcript(Base):
    """Transcript content (separated for large text storage)."""

    __tablename__ = "transcripts"
    __table_args__ = (
        # Allow multiple transcripts per video, but only one per source
        UniqueConstraint("video_id", "source", name="uq_transcript_video_source"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    video_id: Mapped[str] = mapped_column(
        String(20), ForeignKey("videos.video_id"), nullable=False, index=True
    )
    source: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en")
    word_count: Mapped[Optional[int]] = mapped_column(Integer)
    is_auto_generated: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # ElevenLabs-specific fields
    speakers_detected: Mapped[Optional[int]] = mapped_column(Integer)
    speaker_segments: Mapped[Optional[str]] = mapped_column(Text)  # JSON array
    audio_events: Mapped[Optional[str]] = mapped_column(Text)  # JSON array

    # Relationship
    video: Mapped["Video"] = relationship(back_populates="transcripts")
    analysis: Mapped[Optional["Analysis"]] = relationship(
        back_populates="transcript", uselist=False, cascade="all, delete-orphan"
    )


class Analysis(Base):
    """LLM analysis results - one per transcript."""

    __tablename__ = "analyses"

    id: Mapped[int] = mapped_column(primary_key=True)
    transcript_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("transcripts.id"), unique=True, nullable=False
    )
    primary_category: Mapped[Optional[str]] = mapped_column(String(100))
    subcategory: Mapped[Optional[str]] = mapped_column(String(100))
    summary: Mapped[Optional[str]] = mapped_column(Text)
    takeaways: Mapped[Optional[str]] = mapped_column(Text)  # JSON array
    topics: Mapped[Optional[str]] = mapped_column(Text)  # JSON array
    tags: Mapped[Optional[str]] = mapped_column(Text)  # JSON array
    raw_response: Mapped[Optional[str]] = mapped_column(Text)
    model_used: Mapped[Optional[str]] = mapped_column(String(100))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationship
    transcript: Mapped["Transcript"] = relationship(back_populates="analysis")

    @property
    def video(self) -> "Video":
        """Get the video this analysis belongs to (via transcript)."""
        return self.transcript.video


class SyncState(Base):
    """Track sync state for incremental updates."""

    __tablename__ = "sync_state"

    id: Mapped[int] = mapped_column(primary_key=True)
    last_sync_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    last_video_liked_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    total_videos_synced: Mapped[int] = mapped_column(Integer, default=0)
    sync_token: Mapped[Optional[str]] = mapped_column(String(500))


def get_engine(database_path: str):
    """Create SQLAlchemy engine."""
    return create_engine(f"sqlite:///{database_path}", echo=False)


def init_db(database_path: str):
    """Initialize database and create tables."""
    engine = get_engine(database_path)

    # Enable foreign keys for SQLite
    @event.listens_for(engine, "connect")
    def set_sqlite_pragma(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)
    return engine


def get_session(engine):
    """Create a new database session."""
    Session = sessionmaker(bind=engine)
    return Session()
