"""Thread-safe singleton for Whisper model with serialized transcription."""

import threading
from pathlib import Path
from typing import Optional

_whisper_model = None
_init_lock = threading.Lock()
_transcribe_lock = threading.Lock()


def get_whisper_model(model_name: str, device: str):
    """Get or create the global Whisper model instance (thread-safe).

    Uses double-checked locking to ensure only one model is created
    even when called from multiple threads simultaneously.

    Args:
        model_name: Whisper model size (tiny, base, small, medium, large).
        device: Device to use (cpu, cuda).

    Returns:
        Shared WhisperModel instance.
    """
    global _whisper_model
    if _whisper_model is None:
        with _init_lock:
            if _whisper_model is None:
                from faster_whisper import WhisperModel

                compute_type = "int8" if device == "cpu" else "float16"
                _whisper_model = WhisperModel(
                    model_name,
                    device=device,
                    compute_type=compute_type,
                )
    return _whisper_model


def transcribe_audio(audio_path: Path, model_name: str, device: str) -> Optional[str]:
    """Transcribe audio file using shared Whisper model (thread-safe).

    Serializes transcription calls to avoid concurrent inference issues
    with ctranslate2 backend.

    Args:
        audio_path: Path to audio file.
        model_name: Whisper model size.
        device: Device to use.

    Returns:
        Transcribed text or None on failure.
    """
    model = get_whisper_model(model_name, device)

    # Serialize transcription calls - ctranslate2 may not be thread-safe
    with _transcribe_lock:
        segments, info = model.transcribe(
            str(audio_path),
            beam_size=5,
            language="en",
        )
        # Consume generator within lock
        content = " ".join(segment.text.strip() for segment in segments)

    return content
