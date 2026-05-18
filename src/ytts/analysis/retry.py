"""Retry utilities for Claude API error handling."""

import logging
from typing import Optional

import anthropic

logger = logging.getLogger(__name__)

# Retry configuration
OVERLOAD_RETRY_DELAY = 30  # seconds for 529 errors
RATE_LIMIT_BACKOFF = [10, 20, 40, 60, 120]  # seconds for 429 errors
MAX_INPUT_TOKENS = 180000  # Conservative limit for claude-3-5-sonnet (200K context)


def is_overloaded_error(error: Exception) -> bool:
    """Check if error is a 529 Overloaded error."""
    if isinstance(error, anthropic.APIStatusError):
        return error.status_code == 529
    return False


def is_rate_limit_error(error: Exception) -> bool:
    """Check if error is a 429 Rate Limit error."""
    if isinstance(error, anthropic.APIStatusError):
        return error.status_code == 429
    return False


def is_context_length_error(error: Exception) -> bool:
    """Check if error is due to context length being exceeded."""
    if isinstance(error, anthropic.APIStatusError):
        if error.status_code == 400:
            error_body = getattr(error, "body", {}) or {}
            error_type = error_body.get("error", {}).get("type", "")
            return "context_length" in error_type or "too_long" in str(error).lower()
    return False


def get_retry_after(error: Exception) -> Optional[int]:
    """Extract Retry-After header from error response if available."""
    if isinstance(error, anthropic.APIStatusError):
        response = getattr(error, "response", None)
        if response is not None:
            retry_after = response.headers.get("retry-after")
            if retry_after:
                try:
                    return int(retry_after)
                except ValueError:
                    pass
    return None


def estimate_tokens(text: str) -> int:
    """Estimate token count for text.

    Uses a conservative estimate of ~4 characters per token for English text.
    This is approximate - actual tokenization varies by content.
    """
    return len(text) // 4


def is_payload_too_large(prompt: str) -> bool:
    """Check if prompt is likely to exceed API token limits."""
    estimated = estimate_tokens(prompt)
    return estimated > MAX_INPUT_TOKENS


def get_backoff_delay(attempt: int, error: Exception) -> Optional[int]:
    """Get the delay for a retry attempt based on error type.

    Args:
        attempt: The retry attempt number (0-indexed)
        error: The error that triggered the retry

    Returns:
        Delay in seconds, or None if max retries exceeded
    """
    # Check for Retry-After header first
    retry_after = get_retry_after(error)
    if retry_after:
        return retry_after

    if is_overloaded_error(error):
        # 529: single retry after 30 seconds
        if attempt == 0:
            return OVERLOAD_RETRY_DELAY
        return None

    if is_rate_limit_error(error):
        # 429: progressive backoff
        if attempt < len(RATE_LIMIT_BACKOFF):
            return RATE_LIMIT_BACKOFF[attempt]
        return None

    # Other errors: no retry
    return None
