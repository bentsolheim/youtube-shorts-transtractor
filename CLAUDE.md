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
ytts auth      # Authenticate with YouTube OAuth 2.0
ytts sync      # Sync liked videos from YouTube
ytts process   # Fetch transcripts and analyze with Claude
ytts status    # Show processing statistics
ytts export    # Generate markdown files
ytts config    # Show current configuration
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
| `src/ytts/transcripts/fetcher.py` | Hybrid transcript fetching |
| `src/ytts/analysis/analyzer.py` | Claude API categorization |
| `src/ytts/export/generator.py` | Markdown file generation |
| `src/ytts/database/models.py` | SQLAlchemy models |

## Notes

- YouTube limits liked videos to ~5,000 most recent
- Transcripts: Uses youtube-transcript-api first, falls back to local Whisper
- Database: SQLite at `data/ytts.db`
- Output: Markdown files in `output/markdown/{category}/`
