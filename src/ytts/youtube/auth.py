"""YouTube OAuth 2.0 authentication."""

import json
import logging
from pathlib import Path
from typing import Optional

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

from ytts.config import get_settings

logger = logging.getLogger(__name__)


class AuthenticationError(Exception):
    """Raised when OAuth authentication fails."""

# YouTube Data API v3 scopes
SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]

# Token file location
TOKEN_FILE = Path("token.json")


def get_client_config() -> dict:
    """Get OAuth client configuration from settings or file."""
    settings = get_settings()

    # First try to load from client_secret.json file
    client_secret_file = Path("client_secret.json")
    if client_secret_file.exists():
        with open(client_secret_file) as f:
            return json.load(f)

    # Fall back to environment variables
    if not settings.youtube_client_id or not settings.youtube_client_secret:
        raise ValueError(
            "YouTube credentials not configured. Either:\n"
            "  1. Place client_secret.json in the project root, or\n"
            "  2. Set YOUTUBE_CLIENT_ID and YOUTUBE_CLIENT_SECRET in .env"
        )

    return {
        "installed": {
            "client_id": settings.youtube_client_id,
            "client_secret": settings.youtube_client_secret,
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "redirect_uris": ["http://localhost"],
        }
    }


def authenticate() -> Optional[Credentials]:
    """Authenticate with YouTube and return credentials.

    Returns:
        Google OAuth credentials, or None if authentication fails.
    """
    credentials = None

    # Check for existing token
    if TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    # Refresh or get new credentials if needed
    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            try:
                # Refresh existing token
                credentials.refresh(Request())
            except RefreshError:
                logger.warning("Refresh token expired or revoked, deleting stale token.json")
                TOKEN_FILE.unlink(missing_ok=True)
                credentials = None

        if not credentials:
            # Get new credentials via OAuth flow
            client_config = get_client_config()
            flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
            try:
                credentials = flow.run_local_server(port=0)
            except OSError as e:
                if "address already in use" in str(e).lower():
                    raise AuthenticationError(
                        "Could not bind to a local port for OAuth callback."
                    ) from e
                raise AuthenticationError(f"OAuth server failed: {e}") from e
            except Exception as e:
                raise AuthenticationError(
                    f"OAuth flow failed: {e}\n"
                    "Check your Google Cloud Console: consent screen, test users, and redirect URIs."
                ) from e

        # Save credentials for future use
        with open(TOKEN_FILE, "w") as token:
            token.write(credentials.to_json())

    return credentials


def get_credentials() -> Credentials:
    """Get existing credentials or raise error.

    Returns:
        Google OAuth credentials.

    Raises:
        ValueError: If not authenticated.
    """
    if not TOKEN_FILE.exists():
        raise ValueError("Not authenticated. Run 'ytts auth' first.")

    credentials = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not credentials.valid:
        if credentials.expired and credentials.refresh_token:
            try:
                credentials.refresh(Request())
            except RefreshError as e:
                raise ValueError(
                    "Authentication expired (refresh token revoked or expired). "
                    "Run 'ytts auth' to re-authenticate."
                ) from e
            with open(TOKEN_FILE, "w") as token:
                token.write(credentials.to_json())
        else:
            raise ValueError("Credentials expired. Run 'ytts auth' to re-authenticate.")

    return credentials
