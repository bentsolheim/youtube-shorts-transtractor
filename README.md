# YouTube Liked Videos Transcription & Analysis System

A CLI tool that syncs your liked YouTube videos, transcribes them, and categorizes content using AI.

## Installation

```bash
pip install -e .
```

## Setup

1. Create a Google Cloud project and enable the YouTube Data API v3
2. Create OAuth 2.0 credentials and download `client_secret.json`
3. Set up environment variables:

```bash
cp .env.example .env
# Edit .env with your API keys
```

## Usage

```bash
# Authenticate with YouTube
ytts auth

# Sync liked videos from YouTube
ytts sync

# Process videos (transcribe + analyze)
ytts process

# Export to markdown files
ytts export

# Show status
ytts status
```

## License

MIT
