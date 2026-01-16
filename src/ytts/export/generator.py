"""Markdown file generator for processed videos."""

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Optional

from jinja2 import Environment, PackageLoader, select_autoescape
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from sqlalchemy.orm import Session

from ytts.database.models import Analysis, Transcript, Video, VideoStatus


def sanitize_filename(name: str) -> str:
    """Convert string to safe filename."""
    # Replace problematic characters
    name = re.sub(r'[<>:"/\\|?*]', "", name)
    # Replace spaces with underscores
    name = name.replace(" ", "_")
    # Remove leading/trailing dots and spaces
    name = name.strip(". ")
    # Limit length
    return name[:100] if len(name) > 100 else name


def export_videos(
    session: Session,
    output_dir: Path,
    limit: Optional[int] = None,
    force: bool = False,
    console: Optional[Console] = None,
) -> int:
    """Export processed videos to markdown files.

    Args:
        session: Database session.
        output_dir: Directory for markdown files.
        limit: Maximum number of videos to export.
        force: Re-export already exported videos.
        console: Rich console for output.

    Returns:
        Number of files exported.
    """
    # Set up Jinja2 environment
    env = Environment(
        loader=PackageLoader("ytts.export", "templates"),
        autoescape=select_autoescape(),
    )
    env.filters["from_json"] = lambda x: json.loads(x) if x else []
    template = env.get_template("video.md.j2")

    # Query videos to export
    query = session.query(Video).filter(Video.status == VideoStatus.COMPLETED.value)

    if not force:
        query = query.filter(Video.exported_at.is_(None))

    if limit:
        query = query.limit(limit)

    videos = query.all()

    if not videos:
        if console:
            console.print("[yellow]No videos to export.[/yellow]")
        return 0

    output_dir.mkdir(parents=True, exist_ok=True)
    exported_count = 0

    progress_kwargs = {
        "console": console,
    } if console else {}

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        **progress_kwargs,
    ) as progress:
        task = progress.add_task("Exporting videos...", total=len(videos))

        for video in videos:
            try:
                # Get related data - all transcripts for the video
                transcripts = session.query(Transcript).filter_by(video_id=video.video_id).all()

                # Get the best analysis (from the highest priority transcript source)
                analysis = None
                for transcript in transcripts:
                    if transcript.analysis:
                        analysis = transcript.analysis
                        break

                # Parse JSON fields from analysis
                takeaways = []
                topics = []
                tags = []
                if analysis:
                    if analysis.takeaways:
                        try:
                            takeaways = json.loads(analysis.takeaways)
                        except json.JSONDecodeError:
                            takeaways = []
                    if analysis.topics:
                        try:
                            topics = json.loads(analysis.topics)
                        except json.JSONDecodeError:
                            topics = []
                    if analysis.tags:
                        try:
                            tags = json.loads(analysis.tags)
                        except json.JSONDecodeError:
                            tags = []

                # Determine output path
                category = analysis.primary_category if analysis else "uncategorized"
                subcategory = analysis.subcategory if analysis else ""

                # Create category subdirectory
                if subcategory:
                    video_dir = output_dir / sanitize_filename(category) / sanitize_filename(subcategory)
                else:
                    video_dir = output_dir / sanitize_filename(category)
                video_dir.mkdir(parents=True, exist_ok=True)

                # Generate filename from video ID and sanitized title
                safe_title = sanitize_filename(video.title)[:50]
                filename = f"{video.video_id}_{safe_title}.md"
                output_path = video_dir / filename

                # Render template
                content = template.render(
                    video=video,
                    transcripts=transcripts,
                    analysis=analysis,
                    takeaways=takeaways,
                    topics=topics,
                    tags=tags,
                )

                # Write file
                output_path.write_text(content, encoding="utf-8")

                # Update video record
                video.exported_at = datetime.utcnow()
                session.commit()

                exported_count += 1

            except Exception as e:
                if console:
                    console.print(f"[red]Error exporting {video.video_id}: {e}[/red]")

            progress.update(task, advance=1)

    return exported_count


def export_single(
    session: Session,
    video_id: str,
    output_dir: Path,
) -> Optional[Path]:
    """Export a single video to markdown.

    Args:
        session: Database session.
        video_id: YouTube video ID.
        output_dir: Directory for markdown files.

    Returns:
        Path to exported file, or None if failed.
    """
    video = session.query(Video).filter_by(video_id=video_id).first()
    if not video:
        return None

    # Set up Jinja2 environment
    env = Environment(
        loader=PackageLoader("ytts.export", "templates"),
        autoescape=select_autoescape(),
    )
    env.filters["from_json"] = lambda x: json.loads(x) if x else []
    template = env.get_template("video.md.j2")

    # Get related data - all transcripts for the video
    transcripts = session.query(Transcript).filter_by(video_id=video_id).all()

    # Get the best analysis (from the highest priority transcript source)
    analysis = None
    for transcript in transcripts:
        if transcript.analysis:
            analysis = transcript.analysis
            break

    # Parse JSON fields
    takeaways = json.loads(analysis.takeaways) if analysis and analysis.takeaways else []
    topics = json.loads(analysis.topics) if analysis and analysis.topics else []
    tags = json.loads(analysis.tags) if analysis and analysis.tags else []

    # Determine output path
    category = analysis.primary_category if analysis else "uncategorized"
    subcategory = analysis.subcategory if analysis else ""

    if subcategory:
        video_dir = output_dir / sanitize_filename(category) / sanitize_filename(subcategory)
    else:
        video_dir = output_dir / sanitize_filename(category)
    video_dir.mkdir(parents=True, exist_ok=True)

    safe_title = sanitize_filename(video.title)[:50]
    filename = f"{video.video_id}_{safe_title}.md"
    output_path = video_dir / filename

    # Render and write
    content = template.render(
        video=video,
        transcripts=transcripts,
        analysis=analysis,
        takeaways=takeaways,
        topics=topics,
        tags=tags,
    )
    output_path.write_text(content, encoding="utf-8")

    # Update video record
    video.exported_at = datetime.utcnow()
    session.commit()

    return output_path
