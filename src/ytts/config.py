"""Configuration management using Pydantic settings."""

from pathlib import Path
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # YouTube OAuth 2.0
    youtube_client_id: Optional[str] = Field(default=None, description="YouTube OAuth client ID")
    youtube_client_secret: Optional[str] = Field(
        default=None, description="YouTube OAuth client secret"
    )

    # Anthropic API
    anthropic_api_key: Optional[str] = Field(default=None, description="Anthropic API key")

    # ElevenLabs API
    elevenlabs_api_key: Optional[str] = Field(default=None, description="ElevenLabs API key")

    # Processing settings
    whisper_model: str = Field(
        default="base",
        description="Whisper model size: tiny, base, small, medium, large",
    )
    whisper_device: str = Field(
        default="cpu",
        description="Whisper device: cpu, cuda",
    )
    llm_model: str = Field(
        default="claude-3-haiku-20240307",
        description="Claude model for analysis",
    )

    # Paths
    database_path: Path = Field(
        default=Path("./data/ytts.db"),
        description="SQLite database path",
    )
    output_dir: Path = Field(
        default=Path("./output/markdown"),
        description="Markdown output directory",
    )
    audio_cache_dir: Path = Field(
        default=Path("./data/audio_cache"),
        description="Temporary audio files directory",
    )

    # Rate limiting
    transcript_rate_limit: int = Field(
        default=30,
        description="Transcript API requests per minute",
    )
    youtube_rate_limit: int = Field(
        default=100,
        description="YouTube API requests per minute",
    )

    # Processing
    max_retries: int = Field(default=3, description="Maximum retry attempts for failed operations")
    batch_size: int = Field(default=50, description="Batch size for LLM analysis")

    def ensure_dirs(self) -> None:
        """Create necessary directories if they don't exist."""
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.audio_cache_dir.mkdir(parents=True, exist_ok=True)


# Global settings instance
_settings: Optional[Settings] = None


def get_settings() -> Settings:
    """Get or create the global settings instance."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
