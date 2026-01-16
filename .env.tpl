# YouTube OAuth 2.0 - injected from 1Password
YOUTUBE_CLIENT_ID={{ op://Private/YouTube Transcriptor (ytts)/YouTube Client ID }}
YOUTUBE_CLIENT_SECRET={{ op://Private/YouTube Transcriptor (ytts)/YouTube Client Secret }}

# Anthropic API - injected from 1Password
ANTHROPIC_API_KEY={{ op://Private/YouTube Transcriptor (ytts)/Anthropic API Key }}

# ElevenLabs API - injected from 1Password
ELEVENLABS_API_KEY={{ op://Private/ElevenLabs API Key/password }}

# Processing settings
WHISPER_MODEL=base
WHISPER_DEVICE=cpu
LLM_MODEL=claude-3-haiku-20240307

# Paths (optional, defaults shown)
DATABASE_PATH=./data/ytts.db
OUTPUT_DIR=./output/markdown
AUDIO_CACHE_DIR=./data/audio_cache
