"""Importer for yt-playlist-export CSV files."""

import logging
from dataclasses import dataclass, field
from typing import Optional

from sqlalchemy.orm import Session

from ytts.database.models import Video, VideoStatus
from ytts.takeout.parser import TakeoutVideo

logger = logging.getLogger(__name__)


@dataclass
class ImportStats:
    """Statistics from an import operation."""

    total_parsed: int = 0
    new_videos: int = 0
    skipped_duplicates: int = 0
    errors: list[str] = field(default_factory=list)


class TakeoutImporter:
    """Imports videos from yt-playlist-export CSV into the database."""

    def __init__(self, session: Session):
        """Initialize the importer.

        Args:
            session: SQLAlchemy database session
        """
        self.session = session

    def import_videos(
        self,
        videos: list[TakeoutVideo],
        progress_callback: Optional[callable] = None,
    ) -> ImportStats:
        """Import videos into the database.

        Args:
            videos: List of TakeoutVideo objects to import
            progress_callback: Optional callback(current, total) for progress updates

        Returns:
            ImportStats with import statistics
        """
        stats = ImportStats(total_parsed=len(videos))

        for i, takeout_video in enumerate(videos):
            try:
                existing = (
                    self.session.query(Video)
                    .filter_by(video_id=takeout_video.video_id)
                    .first()
                )

                if existing:
                    stats.skipped_duplicates += 1
                else:
                    video = Video(
                        video_id=takeout_video.video_id,
                        title=takeout_video.title or "Unknown",
                        channel_id=takeout_video.channel_id,
                        channel_name=takeout_video.channel_name,
                        duration_seconds=takeout_video.duration_seconds,
                        thumbnail_url=takeout_video.thumbnail_url,
                        status=VideoStatus.PENDING.value,
                    )
                    self.session.add(video)
                    stats.new_videos += 1

            except Exception as e:
                logger.warning(f"Error processing video {takeout_video.video_id}: {e}")
                stats.errors.append(f"{takeout_video.video_id}: {e}")

            if progress_callback and i % 100 == 0:
                progress_callback(i + 1, len(videos))

        self.session.commit()
        return stats

    def get_import_preview(self, videos: list[TakeoutVideo]) -> dict:
        """Get a preview of what would be imported without making changes.

        Args:
            videos: List of TakeoutVideo objects

        Returns:
            Dict with preview statistics
        """
        existing_ids = set(
            row[0] for row in self.session.query(Video.video_id).all()
        )

        new_count = sum(1 for v in videos if v.video_id not in existing_ids)
        duplicate_count = len(videos) - new_count

        return {
            "total_in_file": len(videos),
            "new_videos": new_count,
            "already_in_database": duplicate_count,
        }
