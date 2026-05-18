"""YouTube Data API client for fetching liked videos."""

import re
from datetime import datetime
from typing import Optional, Tuple

from googleapiclient.discovery import build
from rich.console import Console
from sqlalchemy.orm import Session

from ytts.database.models import SyncState, Video, VideoStatus
from ytts.youtube.auth import get_credentials


def parse_duration(duration_str: str) -> int:
    """Parse ISO 8601 duration to seconds.

    Examples:
        PT1H30M45S -> 5445 seconds
        PT5M30S -> 330 seconds
        PT45S -> 45 seconds
    """
    if not duration_str:
        return 0

    pattern = re.compile(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?")
    match = pattern.match(duration_str)
    if not match:
        return 0

    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)
    seconds = int(match.group(3) or 0)

    return hours * 3600 + minutes * 60 + seconds


def parse_datetime(dt_str: str) -> Optional[datetime]:
    """Parse ISO 8601 datetime string."""
    if not dt_str:
        return None
    try:
        # Handle various YouTube datetime formats
        dt_str = dt_str.replace("Z", "+00:00")
        return datetime.fromisoformat(dt_str)
    except (ValueError, TypeError):
        return None


class YouTubeClient:
    """Client for interacting with YouTube Data API v3."""

    def __init__(self):
        self.credentials = get_credentials()
        self.youtube = build("youtube", "v3", credentials=self.credentials)

    def sync_liked_videos(
        self,
        session: Session,
        limit: Optional[int] = None,
        console: Optional[Console] = None,
        stop_on_existing: bool = False,
    ) -> Tuple[int, int]:
        """Sync liked videos from YouTube to database.

        Uses playlistItems.list with the "LL" (Liked) playlist to get accurate
        liked_at timestamps. Note: YouTube limits liked videos to ~5,000 most recent.

        Args:
            session: SQLAlchemy database session.
            limit: Maximum number of videos to sync.
            console: Optional Rich console for per-video logging.
            stop_on_existing: If True, stop syncing when encountering a video
                already in the database. Useful for incremental syncs since
                YouTube returns videos in reverse chronological order.

        Returns:
            Tuple of (new_count, updated_count).
        """
        new_count = 0
        updated_count = 0
        processed = 0
        page_token = None

        # Get or create sync state
        sync_state = session.query(SyncState).first()
        if not sync_state:
            sync_state = SyncState()
            session.add(sync_state)

        while True:
            # Fetch page of liked videos using playlistItems API
            # "LL" is the special playlist ID for Liked Videos
            request = self.youtube.playlistItems().list(
                part="snippet,contentDetails",
                playlistId="LL",
                maxResults=50,
                pageToken=page_token,
            )
            response = request.execute()

            items = response.get("items", [])
            if not items:
                break

            # Extract video IDs and liked_at timestamps from playlist items
            video_ids = []
            liked_at_map = {}
            for item in items:
                video_id = item.get("contentDetails", {}).get("videoId")
                if video_id:
                    video_ids.append(video_id)
                    # snippet.publishedAt = when video was added to playlist (liked)
                    liked_at_map[video_id] = parse_datetime(
                        item.get("snippet", {}).get("publishedAt")
                    )

            # Batch fetch video details (title, duration, channel, etc.)
            video_details = self.get_video_details(video_ids)

            for video_id in video_ids:
                details = video_details.get(video_id, {})
                snippet = details.get("snippet", {})
                content_details = details.get("contentDetails", {})
                liked_at = liked_at_map.get(video_id)

                # Check if video exists
                existing = session.query(Video).filter_by(video_id=video_id).first()

                if existing:
                    # Stop if we've reached videos already in the database
                    if stop_on_existing:
                        if console:
                            console.print(
                                f"[dim]Found existing video, stopping sync: {existing.title[:50]}[/dim]"
                            )
                        session.commit()
                        # Update sync state before returning
                        sync_state.last_sync_at = datetime.utcnow()
                        sync_state.total_videos_synced = session.query(Video).count()
                        session.commit()
                        return new_count, updated_count

                    # Update existing video
                    if snippet:
                        existing.title = snippet.get("title", existing.title)
                        existing.channel_id = snippet.get("channelId", existing.channel_id)
                        existing.channel_name = snippet.get("channelTitle", existing.channel_name)
                        existing.description = snippet.get("description", existing.description)
                        existing.thumbnail_url = self._get_best_thumbnail(
                            snippet.get("thumbnails", {})
                        )
                        existing.published_at = parse_datetime(snippet.get("publishedAt"))
                    if content_details:
                        existing.duration_seconds = parse_duration(
                            content_details.get("duration", "")
                        )
                    if liked_at:
                        existing.liked_at = liked_at
                    updated_count += 1
                    if console:
                        console.print(f"[dim]~ {existing.title[:60]}[/dim]")
                else:
                    # Create new video
                    video = Video(
                        video_id=video_id,
                        title=snippet.get("title", "Unknown") if snippet else "Unknown",
                        channel_id=snippet.get("channelId") if snippet else None,
                        channel_name=snippet.get("channelTitle") if snippet else None,
                        description=snippet.get("description") if snippet else None,
                        thumbnail_url=(
                            self._get_best_thumbnail(snippet.get("thumbnails", {}))
                            if snippet
                            else None
                        ),
                        duration_seconds=(
                            parse_duration(content_details.get("duration", ""))
                            if content_details
                            else None
                        ),
                        published_at=(
                            parse_datetime(snippet.get("publishedAt")) if snippet else None
                        ),
                        liked_at=liked_at,
                        status=VideoStatus.PENDING.value,
                    )
                    session.add(video)
                    new_count += 1
                    if console:
                        console.print(f"[dim]+ {video.title[:60]}[/dim]")

                processed += 1
                if limit and processed >= limit:
                    break

            session.commit()

            if limit and processed >= limit:
                break

            # Get next page
            page_token = response.get("nextPageToken")
            if not page_token:
                break

        # Update sync state
        sync_state.last_sync_at = datetime.utcnow()
        sync_state.total_videos_synced = session.query(Video).count()
        session.commit()

        return new_count, updated_count

    def _get_best_thumbnail(self, thumbnails: dict) -> Optional[str]:
        """Get the best quality thumbnail URL available."""
        for quality in ["maxres", "standard", "high", "medium", "default"]:
            if quality in thumbnails:
                return thumbnails[quality].get("url")
        return None

    def get_video_details(self, video_ids: list[str]) -> dict:
        """Get detailed information for specific videos.

        Args:
            video_ids: List of video IDs (max 50).

        Returns:
            Dict mapping video_id to video details.
        """
        if not video_ids:
            return {}

        request = self.youtube.videos().list(
            part="snippet,contentDetails,statistics",
            id=",".join(video_ids[:50]),
        )
        response = request.execute()

        return {item["id"]: item for item in response.get("items", [])}
