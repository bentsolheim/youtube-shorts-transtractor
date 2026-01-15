"""Parser for yt-playlist-export CSV files."""

import csv
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class TakeoutVideo:
    """Represents a video parsed from yt-playlist-export."""

    video_id: str
    title: Optional[str] = None
    channel_id: Optional[str] = None
    channel_name: Optional[str] = None
    duration_seconds: Optional[int] = None
    thumbnail_url: Optional[str] = None


class TakeoutParseError(Exception):
    """Error parsing Takeout file."""

    pass


class TakeoutParser:
    """Parser for YouTube liked videos exports.

    Supports yt-playlist-export CSV format with columns:
    id, url, title, duration (seconds), channel id, channel name, etc.
    """

    def parse_file(self, path: Path) -> list[TakeoutVideo]:
        """Parse an export file.

        Args:
            path: Path to the CSV file

        Returns:
            List of TakeoutVideo objects

        Raises:
            TakeoutParseError: If file cannot be parsed
            FileNotFoundError: If file doesn't exist
        """
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        suffix = path.suffix.lower()
        if suffix != ".csv":
            raise TakeoutParseError(
                f"Unsupported file format: {suffix}. Expected .csv"
            )

        return self.parse_csv(path)

    def parse_csv(self, path: Path) -> list[TakeoutVideo]:
        """Parse yt-playlist-export CSV format.

        Expected columns: id, url, title, duration (seconds), channel id, channel name, etc.

        Args:
            path: Path to the CSV file

        Returns:
            List of TakeoutVideo objects
        """
        videos = []
        skipped = 0

        # Try different encodings
        encodings = ["utf-8-sig", "utf-8", "latin-1"]
        content = None

        for encoding in encodings:
            try:
                with open(path, "r", encoding=encoding) as f:
                    content = f.read()
                break
            except UnicodeDecodeError:
                continue

        if content is None:
            raise TakeoutParseError("Could not decode file with any supported encoding")

        lines = content.splitlines()
        if not lines:
            return []

        reader = csv.DictReader(lines)

        for row_num, row in enumerate(reader, start=2):
            try:
                video_id = row.get("id", "").strip()
                if not video_id:
                    skipped += 1
                    continue

                duration = None
                duration_str = row.get("duration (seconds)", "").strip()
                if duration_str:
                    try:
                        duration = int(duration_str)
                    except ValueError:
                        pass

                # Get best thumbnail (prefer larger sizes)
                thumbnail = None
                for size in ["thumbnail l", "thumbnail m", "thumbnail s", "thumbnail xs"]:
                    if row.get(size, "").strip():
                        thumbnail = row[size].strip()
                        break

                videos.append(
                    TakeoutVideo(
                        video_id=video_id,
                        title=row.get("title", "").strip() or None,
                        channel_id=row.get("channel id", "").strip() or None,
                        channel_name=row.get("channel name", "").strip() or None,
                        duration_seconds=duration,
                        thumbnail_url=thumbnail,
                    )
                )
            except Exception as e:
                logger.warning(f"Skipping row {row_num}: {e}")
                skipped += 1

        if skipped > 0:
            logger.info(f"Skipped {skipped} malformed entries")

        return videos
