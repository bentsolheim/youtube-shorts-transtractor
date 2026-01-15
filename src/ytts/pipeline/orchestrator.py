"""Pipeline orchestration for video processing."""

from datetime import datetime
from typing import Optional

from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from sqlalchemy.orm import Session
from tenacity import retry, stop_after_attempt, wait_exponential

from ytts.analysis.analyzer import VideoAnalyzer, save_analysis
from ytts.config import get_settings
from ytts.database.models import Transcript, Video, VideoStatus
from ytts.transcripts.fetcher import TranscriptFetcher


def process_videos(
    session: Session,
    limit: Optional[int] = None,
    video_id: Optional[str] = None,
    skip_analysis: bool = False,
    console: Optional[Console] = None,
) -> dict:
    """Process videos through the full pipeline.

    Pipeline stages:
    1. Fetch transcripts for pending videos
    2. Analyze transcripts with LLM
    3. Mark as completed

    Args:
        session: Database session.
        limit: Maximum number of videos to process.
        video_id: Process specific video only.
        skip_analysis: Skip LLM analysis step.
        console: Rich console for output.

    Returns:
        Dict with processing statistics.
    """
    settings = get_settings()
    stats = {
        "transcripts_fetched": 0,
        "analyzed": 0,
        "failed": 0,
    }

    # Get videos to process
    if video_id:
        videos = session.query(Video).filter_by(video_id=video_id).all()
    else:
        videos = (
            session.query(Video)
            .filter(Video.status.in_([VideoStatus.PENDING.value, VideoStatus.TRANSCRIPT_FETCHED.value]))
            .order_by(Video.liked_at.desc())
            .limit(limit)
            .all()
        )

    if not videos:
        if console:
            console.print("[yellow]No videos to process.[/yellow]")
        return stats

    # Initialize fetcher and analyzer
    fetcher = TranscriptFetcher()
    analyzer = None
    if not skip_analysis and settings.anthropic_api_key:
        try:
            analyzer = VideoAnalyzer()
        except ValueError as e:
            if console:
                console.print(f"[yellow]LLM analysis disabled: {e}[/yellow]")

    progress_kwargs = {"console": console} if console else {}

    # Stage 1: Fetch transcripts
    pending_transcripts = [v for v in videos if v.status == VideoStatus.PENDING.value]

    if pending_transcripts:
        if console:
            console.print(f"\n[bold]Stage 1: Fetching transcripts ({len(pending_transcripts)} videos)...[/bold]")

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            **progress_kwargs,
        ) as progress:
            task = progress.add_task("Fetching transcripts...", total=len(pending_transcripts))

            for video in pending_transcripts:
                progress.update(task, description=f"Fetching: {video.title[:40]}...")

                try:
                    result = fetcher.fetch(video.video_id)

                    if result:
                        # Save transcript
                        transcript = Transcript(
                            video_id=video.video_id,
                            content=result.content,
                            language=result.language,
                            word_count=result.word_count,
                            is_auto_generated=result.is_auto_generated,
                        )
                        session.add(transcript)

                        # Update video status
                        video.status = VideoStatus.TRANSCRIPT_FETCHED.value
                        video.transcript_source = result.source.value
                        video.transcript_fetched_at = datetime.utcnow()
                        video.error_message = None

                        stats["transcripts_fetched"] += 1
                    else:
                        # No transcript available
                        video.retry_count += 1
                        if video.retry_count >= settings.max_retries:
                            video.status = VideoStatus.FAILED.value
                            video.error_message = "No transcript available from any source"
                            stats["failed"] += 1

                    session.commit()

                except Exception as e:
                    video.error_message = str(e)
                    video.retry_count += 1
                    if video.retry_count >= settings.max_retries:
                        video.status = VideoStatus.FAILED.value
                        stats["failed"] += 1
                    session.commit()

                    if console:
                        console.print(f"[red]Error fetching transcript for {video.video_id}: {e}[/red]")

                progress.update(task, advance=1)

    # Stage 2: LLM Analysis
    if not skip_analysis and analyzer:
        # Get videos with transcripts but not analyzed
        to_analyze = (
            session.query(Video)
            .filter(Video.status == VideoStatus.TRANSCRIPT_FETCHED.value)
            .limit(limit)
            .all()
        )

        if to_analyze:
            if console:
                console.print(f"\n[bold]Stage 2: Analyzing videos ({len(to_analyze)})...[/bold]")

            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
                **progress_kwargs,
            ) as progress:
                task = progress.add_task("Analyzing videos...", total=len(to_analyze))

                for video in to_analyze:
                    progress.update(task, description=f"Analyzing: {video.title[:40]}...")

                    try:
                        transcript = session.query(Transcript).filter_by(video_id=video.video_id).first()
                        if not transcript:
                            continue

                        result = analyzer.analyze_single(video, transcript)

                        if result:
                            save_analysis(session, video.video_id, result)
                            video.status = VideoStatus.COMPLETED.value
                            video.analyzed_at = datetime.utcnow()
                            video.error_message = None
                            stats["analyzed"] += 1
                        else:
                            video.error_message = "Failed to parse LLM response"
                            video.retry_count += 1
                            if video.retry_count >= settings.max_retries:
                                video.status = VideoStatus.FAILED.value
                                stats["failed"] += 1

                        session.commit()

                    except Exception as e:
                        video.error_message = str(e)
                        video.retry_count += 1
                        if video.retry_count >= settings.max_retries:
                            video.status = VideoStatus.FAILED.value
                            stats["failed"] += 1
                        session.commit()

                        if console:
                            console.print(f"[red]Error analyzing {video.video_id}: {e}[/red]")

                    progress.update(task, advance=1)

    elif not skip_analysis and not analyzer:
        # Mark as completed without analysis
        for video in videos:
            if video.status == VideoStatus.TRANSCRIPT_FETCHED.value:
                video.status = VideoStatus.COMPLETED.value
                session.commit()

    return stats


def process_batch_analysis(
    session: Session,
    limit: int = 100,
    console: Optional[Console] = None,
) -> dict:
    """Process videos using batch analysis for cost efficiency.

    Uses Claude Message Batches API for 50% cost savings.

    Args:
        session: Database session.
        limit: Maximum videos per batch.
        console: Rich console for output.

    Returns:
        Processing statistics.
    """
    settings = get_settings()
    stats = {"analyzed": 0, "failed": 0}

    if not settings.anthropic_api_key:
        if console:
            console.print("[yellow]ANTHROPIC_API_KEY not set, skipping batch analysis.[/yellow]")
        return stats

    analyzer = VideoAnalyzer()

    # Get videos with transcripts but not analyzed
    videos = (
        session.query(Video)
        .filter(Video.status == VideoStatus.TRANSCRIPT_FETCHED.value)
        .limit(limit)
        .all()
    )

    if not videos:
        if console:
            console.print("[yellow]No videos ready for batch analysis.[/yellow]")
        return stats

    # Prepare batch data
    videos_with_transcripts = []
    for video in videos:
        transcript = session.query(Transcript).filter_by(video_id=video.video_id).first()
        if transcript:
            videos_with_transcripts.append((video, transcript))

    if console:
        console.print(f"[bold]Submitting batch of {len(videos_with_transcripts)} videos for analysis...[/bold]")

    try:
        results = analyzer.analyze_batch(videos_with_transcripts)

        for video, transcript in videos_with_transcripts:
            result = results.get(video.video_id)
            if result:
                save_analysis(session, video.video_id, result)
                video.status = VideoStatus.COMPLETED.value
                video.analyzed_at = datetime.utcnow()
                stats["analyzed"] += 1
            else:
                video.status = VideoStatus.FAILED.value
                video.error_message = "Batch analysis failed"
                stats["failed"] += 1

        session.commit()

    except Exception as e:
        if console:
            console.print(f"[red]Batch analysis error: {e}[/red]")
        for video, _ in videos_with_transcripts:
            video.error_message = str(e)
            video.retry_count += 1
        session.commit()

    return stats
