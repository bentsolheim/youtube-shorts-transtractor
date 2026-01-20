# ytts - YouTube Liked Videos Transcription System

A CLI tool that syncs your liked YouTube videos, transcribes them, and categorizes content using AI.

## Secrets Management (1Password)

Secrets are stored in 1Password and injected via templates.

**1Password Item**: `YouTube Transcriptor (ytts)` in `Private` vault

### Inject Secrets

```bash
op inject -i .env.tpl -o .env
op inject -i client_secret.json.tpl -o client_secret.json
```

Run these commands after cloning or when secrets are updated.

## CLI Commands

```bash
ytts auth       # Authenticate with YouTube OAuth 2.0
ytts sync       # Sync liked videos from YouTube (max ~5,000)
ytts update     # Sync + process in one step
ytts import-csv # Import from yt-playlist-export CSV
ytts process    # Fetch transcripts and analyze with Claude
ytts status     # Show processing statistics
ytts export     # Generate markdown files
ytts config     # Show current configuration
```

### Import Liked Videos (Beyond API Limit)

The YouTube API limits liked videos to ~5,000. Use `yt-playlist-export` to get your full history:

```bash
# Install the export tool
pip install yt-playlist-export

# Export liked videos using browser cookies (must be logged into YouTube in Chrome)
yt-playlist-export --browser chrome -f csv -o data/liked_videos.csv "https://www.youtube.com/playlist?list=LL"

# Preview what will be imported
ytts import-csv data/liked_videos.csv --dry-run

# Import the videos
ytts import-csv data/liked_videos.csv
```

## Development Setup

```bash
# Activate virtual environment
source .venv/bin/activate

# Install in development mode
pip install -e .

# Inject secrets from 1Password
op inject -i .env.tpl -o .env
op inject -i client_secret.json.tpl -o client_secret.json
```

## Key Files

| File | Purpose |
|------|---------|
| `src/ytts/cli.py` | CLI entry point (typer) |
| `src/ytts/youtube/client.py` | YouTube API integration |
| `src/ytts/takeout/` | Google Takeout import (parser + importer) |
| `src/ytts/transcripts/fetcher.py` | Hybrid transcript fetching |
| `src/ytts/analysis/analyzer.py` | Claude API categorization |
| `src/ytts/export/generator.py` | Markdown file generation |
| `src/ytts/database/models.py` | SQLAlchemy models |

## Notes

- YouTube API limits liked videos to ~5,000 most recent (use `import-takeout` for full history)
- Transcripts: Uses youtube-transcript-api first, falls back to local Whisper
- Database: SQLite at `data/ytts.db`
- Output: Markdown files in `output/markdown/{category}/`
