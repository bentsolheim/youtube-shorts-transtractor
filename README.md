# ytts — YouTube Liked Videos Transcription & Analysis

A CLI tool that syncs your liked YouTube videos, transcribes them, and categorizes content using AI.

## Prerequisites

- Python >= 3.10
- [1Password CLI](https://developer.1password.com/docs/cli/) (`op`)
- A Google Cloud project with **YouTube Data API v3** enabled and OAuth 2.0 credentials

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Setup

Inject secrets from 1Password:

```bash
op inject -i .env.tpl -o .env
op inject -i client_secret.json.tpl -o client_secret.json
```

Authenticate with YouTube:

```bash
ytts auth
```

## Environment Variables

Set via `.env` (generated from `.env.tpl` above).

| Variable | Required | Description |
|---|---|---|
| `YOUTUBE_CLIENT_ID` | Yes | YouTube OAuth 2.0 client ID |
| `YOUTUBE_CLIENT_SECRET` | Yes | YouTube OAuth 2.0 client secret |
| `ANTHROPIC_API_KEY` | Yes | Anthropic API key for content analysis |
| `ELEVENLABS_API_KEY` | Yes | ElevenLabs API key |
| `WHISPER_MODEL` | No | Whisper model size (default: `base`) |
| `WHISPER_DEVICE` | No | Whisper device (default: `cpu`) |
| `LLM_MODEL` | No | Claude model for analysis (default: `claude-3-haiku-20240307`) |
| `DATABASE_PATH` | No | SQLite database path (default: `./data/ytts.db`) |
| `OUTPUT_DIR` | No | Markdown output directory (default: `./output/markdown`) |
| `AUDIO_CACHE_DIR` | No | Audio cache directory (default: `./data/audio_cache`) |

## Usage

```bash
ytts auth         # Authenticate with YouTube OAuth 2.0
ytts sync         # Sync liked videos from YouTube
ytts process      # Fetch transcripts and analyze with Claude
ytts export       # Generate markdown files
ytts update       # Sync + process + export in one step
ytts status       # Show processing statistics
ytts config       # Show current configuration
```

### Import liked videos beyond the API limit

The YouTube API limits liked videos to ~5,000. Use `yt-playlist-export` to get your full history:

```bash
pip install yt-playlist-export
yt-playlist-export --browser chrome -f csv -o data/liked_videos.csv \
  "https://www.youtube.com/playlist?list=LL"

ytts import-csv data/liked_videos.csv --dry-run   # preview
ytts import-csv data/liked_videos.csv              # import
```

## Running without activating the venv

```bash
.venv/bin/ytts update
```

## License

MIT
