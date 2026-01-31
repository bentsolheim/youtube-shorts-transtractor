"""Pipeline orchestration for video processing with chunked parallel processing."""

import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from typing import Optional

from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from sqlalchemy.orm import Session

from ytts.analysis.analyzer import VideoAnalyzer, save_analysis
from ytts.config import get_settings
from ytts.database.models import ErrorCode, Transcript, TranscriptAvailability, TranscriptSource, Video, VideoStatus
from ytts.transcripts.fetcher import TranscriptFetcher, TranscriptResult, QuotaExceededError


def process_videos(
    session: Session,
    limit: Optional[int] = None,
    chunk_size: int = 5,
    video_id: Optional[str] = None,
    skip_analysis: bool = False,
    sources: Optional[list[TranscriptSource]] = None,
    console: Optional[Console] = None,
) -> dict:
    """Process videos through the full pipeline with chunked parallel processing.

    For each chunk:
    1. Fetch transcripts in parallel (one thread per video)
    2. Batch analyze all transcripts using Claude Batches API (50% cost savings)
    3. Mark videos as completed

    Args:
        session: Database session.
        limit: Maximum total videos to process.
        chunk_size: Videos per chunk (default 5).
        video_id: Process specific video only (bypasses chunking).
        skip_analysis: Skip LLM analysis step.
        sources: Which transcript sources to fetch from. If None, uses all available.
        console: Rich console for output.

    Returns:
        Dict with processing statistics.
    """
    settings = get_settings()
    stats = {
        "transcripts_fetched": 0,
        "analyzed": 0,
        "failed": 0,
        "chunks_processed": 0,
    }

    # Single video mode - bypass chunking
    if video_id:
        return _process_single_video(
            session, video_id, skip_analysis, sources, console, settings
        )

    # Initialize analyzer for batch processing
    analyzer = None
    if not skip_analysis and settings.anthropic_api_key:
        try:
            analyzer = VideoAnalyzer()
        except ValueError as e:
            if console:
                console.print(f"[yellow]LLM analysis disabled: {e}[/yellow]")

    total_processed = 0
    chunk_number = 0

    # First, retry any videos stuck in TRANSCRIPT_FETCHED status (failed analysis)
    reanalysis_stats = _reanalyze_stuck_videos(
        session, analyzer, skip_analysis, console, settings, limit
    )
    stats["analyzed"] += reanalysis_stats["analyzed"]
    stats["failed"] += reanalysis_stats["failed"]
    total_processed += reanalysis_stats["processed"]

    while True:
        chunk_number += 1

        # Calculate how many videos to fetch for this chunk
        remaining = limit - total_processed if limit is not None else None
        current_chunk_size = min(chunk_size, remaining) if remaining is not None else chunk_size

        if current_chunk_size <= 0:
            break

        # Query next chunk of pending videos
        chunk_videos = (
            session.query(Video)
            .filter(Video.status == VideoStatus.PENDING.value)
            .order_by(Video.liked_at.desc())
            .limit(current_chunk_size)
            .all()
        )

        if not chunk_videos:
            break

        if console:
            console.print(f"\n[bold]Chunk {chunk_number}: Processing {len(chunk_videos)} videos...[/bold]")
            for video in chunk_videos:
                console.print(f"[dim]  → {video.title[:60]}[/dim]")

        # Step 1: Fetch transcripts in parallel
        try:
            chunk_results = _fetch_transcripts_parallel(
                session, chunk_videos, sources, console, settings
            )
        except QuotaExceededError as e:
            if console:
                console.print(f"\n[red bold]ElevenLabs quota exceeded - stopping process.[/red bold]")
                console.print(f"[red]{e}[/red]")
            stats["quota_exceeded"] = True
            return stats

        stats["transcripts_fetched"] += chunk_results["transcripts_fetched"]
        stats["failed"] += chunk_results["failed"]

        # Step 2: Batch analyze successful transcripts
        if not skip_analysis and analyzer and chunk_results["successful"]:
            analysis_results = _batch_analyze_chunk(
                session, chunk_results["successful"], analyzer, console, settings
            )
            stats["analyzed"] += analysis_results["analyzed"]
            stats["failed"] += analysis_results["failed"]
        elif skip_analysis:
            # Mark videos as completed without analysis
            for video, _ in chunk_results["successful"]:
                video.status = VideoStatus.COMPLETED.value
            session.commit()

        total_processed += len(chunk_videos)
        stats["chunks_processed"] += 1

    return stats


def _process_single_video(
    session: Session,
    video_id: str,
    skip_analysis: bool,
    sources: Optional[list[TranscriptSource]],
    console: Optional[Console],
    settings,
) -> dict:
    """Process a single video (no chunking, uses single analysis)."""
    stats = {
        "transcripts_fetched": 0,
        "analyzed": 0,
        "failed": 0,
        "chunks_processed": 0,
    }

    video = session.query(Video).filter_by(video_id=video_id).first()
    if not video:
        if console:
            console.print(f"[red]Video {video_id} not found.[/red]")
        return stats

    fetcher = TranscriptFetcher()

    # Fetch transcript
    if video.status == VideoStatus.PENDING.value:
        if console:
            console.print(f"[bold]Fetching transcript for: {video.title[:50]}...[/bold]")

        try:
            results = fetcher.fetch_all(video.video_id, sources=sources)

            # Update YouTube transcript availability if we checked
            if fetcher.youtube_availability:
                video.youtube_transcript_availability = fetcher.youtube_availability.value

            if results:
                for result in results:
                    existing = (
                        session.query(Transcript)
                        .filter_by(video_id=video.video_id, source=result.source.value)
                        .first()
                    )
                    if not existing:
                        transcript = Transcript(
                            video_id=video.video_id,
                            source=result.source.value,
                            content=result.content,
                            language=result.language,
                            word_count=result.word_count,
                            is_auto_generated=result.is_auto_generated,
                            speakers_detected=result.speakers_detected,
                            speaker_segments=json.dumps(result.speaker_segments) if result.speaker_segments else None,
                            audio_events=json.dumps(result.audio_events) if result.audio_events else None,
                        )
                        session.add(transcript)
                        stats["transcripts_fetched"] += 1

                video.status = VideoStatus.TRANSCRIPT_FETCHED.value
                video.transcript_source = results[0].source.value
                video.transcript_fetched_at = datetime.utcnow()
                video.error_code = None
                video.error_message = None
                session.commit()
            else:
                video.error_code = fetcher.error_code.value if fetcher.error_code else ErrorCode.ALL_SOURCES_EXHAUSTED.value
                video.error_message = fetcher.error_message or "No transcript available from any source"
                video.retry_count += 1
                if video.retry_count >= settings.max_retries:
                    video.status = VideoStatus.FAILED.value
                    stats["failed"] += 1
                session.commit()
                return stats

        except Exception as e:
            if console:
                console.print(f"[red]Error fetching transcript: {e}[/red]")
            video.error_code = ErrorCode.UNKNOWN.value
            video.error_message = str(e)
            video.retry_count += 1
            if video.retry_count >= settings.max_retries:
                video.status = VideoStatus.FAILED.value
                stats["failed"] += 1
            session.commit()
            return stats

    # Analyze transcript (single analysis, not batch)
    if not skip_analysis and settings.anthropic_api_key:
        analyzer = VideoAnalyzer()

        transcripts = (
            session.query(Transcript)
            .filter_by(video_id=video.video_id)
            .filter(Transcript.analysis == None)
            .all()
        )

        for transcript in transcripts:
            if console:
                source_label = transcript.source.replace("_", " ").title()
                console.print(f"[bold]Analyzing [{source_label}]...[/bold]")

            try:
                result = analyzer.analyze_single(video, transcript)
                if result:
                    save_analysis(session, transcript.id, result)
                    session.flush()  # Ensure analysis is visible to the count query
                    stats["analyzed"] += 1
                else:
                    video.error_code = ErrorCode.ANALYSIS_PARSE_FAILED.value
                    video.error_message = "Failed to parse LLM response"
                    stats["failed"] += 1
            except Exception as e:
                if console:
                    console.print(f"[red]Analysis error: {e}[/red]")
                video.error_code = ErrorCode.ANALYSIS_FAILED.value
                video.error_message = str(e)
                video.retry_count += 1
                if video.retry_count >= settings.max_retries:
                    video.status = VideoStatus.FAILED.value
                stats["failed"] += 1

        # Mark completed if all transcripts analyzed
        unanalyzed = (
            session.query(Transcript)
            .filter_by(video_id=video.video_id)
            .filter(Transcript.analysis == None)
            .count()
        )
        if unanalyzed == 0:
            video.status = VideoStatus.COMPLETED.value
            video.analyzed_at = datetime.utcnow()
        session.commit()
    elif skip_analysis:
        video.status = VideoStatus.COMPLETED.value
        session.commit()

    return stats


def _fetch_transcripts_parallel(
    session: Session,
    videos: list[Video],
    sources: Optional[list[TranscriptSource]],
    console: Optional[Console],
    settings,
) -> dict:
    """Fetch transcripts for multiple videos in parallel.

    Returns:
        Dict with transcripts_fetched, failed, and successful list of (video, transcript) tuples.
    """
    results = {
        "transcripts_fetched": 0,
        "failed": 0,
        "successful": [],  # List of (video, transcript) tuples for analysis
    }

    if not videos:
        return results

    progress_kwargs = {"console": console} if console else {}

    def fetch_for_video(video: Video) -> tuple[Video, list[TranscriptResult] | None, TranscriptFetcher]:
        """Fetch transcript for a single video. Returns (video, results, fetcher with error info)."""
        fetcher = TranscriptFetcher()
        try:
            transcript_results = fetcher.fetch_all(video.video_id, sources=sources)
            return (video, transcript_results, fetcher)
        except QuotaExceededError:
            # Quota exceeded - propagate to stop the process
            raise
        except Exception as e:
            # Set error info on fetcher if not already set
            if fetcher.error_code is None:
                fetcher.error_code = ErrorCode.UNKNOWN
                fetcher.error_message = str(e)
            return (video, None, fetcher)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        **progress_kwargs,
    ) as progress:
        task = progress.add_task("Fetching transcripts...", total=len(videos))

        # Use ThreadPoolExecutor for parallel fetching
        with ThreadPoolExecutor(max_workers=len(videos)) as executor:
            futures = {executor.submit(fetch_for_video, video): video for video in videos}

            for future in as_completed(futures):
                try:
                    video, transcript_results, fetcher = future.result()
                except QuotaExceededError:
                    # Cancel remaining futures and propagate error
                    for f in futures:
                        f.cancel()
                    raise
                progress.update(task, description=f"Fetched: {video.title[:40]}...")

                # Always update YouTube transcript availability if we checked
                if fetcher.youtube_availability:
                    video.youtube_transcript_availability = fetcher.youtube_availability.value

                if fetcher.error_code and not transcript_results:
                    # Error occurred and no transcripts obtained
                    video.error_code = fetcher.error_code.value
                    video.error_message = fetcher.error_message
                    video.retry_count += 1
                    if video.retry_count >= settings.max_retries:
                        video.status = VideoStatus.FAILED.value
                        results["failed"] += 1
                    if console:
                        console.print(f"[red]Error: {video.video_id}: {fetcher.error_message}[/red]")

                elif transcript_results:
                    # Save all transcripts to database
                    first_transcript = None
                    for result in transcript_results:
                        existing = (
                            session.query(Transcript)
                            .filter_by(video_id=video.video_id, source=result.source.value)
                            .first()
                        )
                        if not existing:
                            transcript = Transcript(
                                video_id=video.video_id,
                                source=result.source.value,
                                content=result.content,
                                language=result.language,
                                word_count=result.word_count,
                                is_auto_generated=result.is_auto_generated,
                                speakers_detected=result.speakers_detected,
                                speaker_segments=json.dumps(result.speaker_segments) if result.speaker_segments else None,
                                audio_events=json.dumps(result.audio_events) if result.audio_events else None,
                            )
                            session.add(transcript)
                            session.flush()  # Get transcript ID
                            results["transcripts_fetched"] += 1
                            if first_transcript is None:
                                first_transcript = transcript
                        elif first_transcript is None:
                            first_transcript = existing

                    # Update video status
                    video.status = VideoStatus.TRANSCRIPT_FETCHED.value
                    video.transcript_source = transcript_results[0].source.value
                    video.transcript_fetched_at = datetime.utcnow()
                    video.error_code = None
                    video.error_message = None

                    # Add to successful list for batch analysis
                    if first_transcript:
                        results["successful"].append((video, first_transcript))

                else:
                    # No transcript available
                    video.error_code = fetcher.error_code.value if fetcher.error_code else ErrorCode.ALL_SOURCES_EXHAUSTED.value
                    video.error_message = fetcher.error_message or "No transcript available from any source"
                    video.retry_count += 1
                    if video.retry_count >= settings.max_retries:
                        video.status = VideoStatus.FAILED.value
                        results["failed"] += 1

                progress.update(task, advance=1)

        session.commit()

    return results


def _batch_analyze_chunk(
    session: Session,
    transcripts_with_videos: list[tuple[Video, Transcript]],
    analyzer: VideoAnalyzer,
    console: Optional[Console],
    settings,
) -> dict:
    """Analyze a chunk of transcripts using batch API.

    Returns:
        Dict with analyzed and failed counts.
    """
    stats = {"analyzed": 0, "failed": 0}

    if not transcripts_with_videos:
        return stats

    if console:
        console.print(f"  [bold]Batch analyzing {len(transcripts_with_videos)} transcripts...[/bold]")

    try:
        # Call batch analysis - returns dict[custom_id, (result, error_info)]
        batch_results = analyzer.analyze_batch(transcripts_with_videos)

        for video, transcript in transcripts_with_videos:
            custom_id = f"{video.video_id}_{transcript.source}"
            result_tuple = batch_results.get(custom_id)

            if result_tuple:
                result, error_info = result_tuple
            else:
                result, error_info = None, {"type": "missing", "error": "No result from batch"}

            if result:
                save_analysis(session, transcript.id, result)
                stats["analyzed"] += 1

                # Mark video as completed - we only analyze the best transcript per video
                video.status = VideoStatus.COMPLETED.value
                video.analyzed_at = datetime.utcnow()
                video.error_code = None
                video.error_message = None
            else:
                # Determine error code based on error_info
                error_type = error_info.get("type") if error_info else None

                if error_type == "payload_too_large":
                    video.error_code = ErrorCode.PAYLOAD_TOO_LARGE.value
                    video.error_message = "Transcript exceeds API token limits"
                    # Don't retry payload too large - it's a permanent failure
                    video.status = VideoStatus.FAILED.value
                    if console:
                        console.print(f"[red]Analysis failed for {video.video_id}: Payload too large[/red]")
                elif error_type in ("rate_limit", "overloaded"):
                    video.error_code = ErrorCode.ANALYSIS_FAILED.value
                    video.error_message = error_info.get("error", f"API {error_type} - retry exhausted")
                    video.retry_count += 1
                    if video.retry_count >= settings.max_retries:
                        video.status = VideoStatus.FAILED.value
                    if console:
                        console.print(f"[red]Analysis failed for {video.video_id}: API {error_type}[/red]")
                else:
                    video.error_code = ErrorCode.ANALYSIS_FAILED.value
                    video.error_message = error_info.get("error", "Batch analysis failed") if error_info else "No result from batch"
                    video.retry_count += 1
                    if video.retry_count >= settings.max_retries:
                        video.status = VideoStatus.FAILED.value
                    if console:
                        console.print(f"[red]Analysis failed for {video.video_id}: {video.error_message}[/red]")

                stats["failed"] += 1

        session.commit()

    except Exception as e:
        if console:
            console.print(f"[red]Batch analysis error: {e}[/red]")

        for video, _ in transcripts_with_videos:
            video.error_code = ErrorCode.ANALYSIS_FAILED.value
            video.error_message = str(e)
            video.retry_count += 1
            if video.retry_count >= settings.max_retries:
                video.status = VideoStatus.FAILED.value
            stats["failed"] += 1

        session.commit()

    return stats


def _reanalyze_stuck_videos(
    session: Session,
    analyzer: Optional[VideoAnalyzer],
    skip_analysis: bool,
    console: Optional[Console],
    settings,
    limit: Optional[int] = None,
) -> dict:
    """Re-analyze videos stuck in TRANSCRIPT_FETCHED status (failed previous analysis).

    These are videos that successfully fetched transcripts but failed during
    batch analysis (e.g., due to API timeouts).

    Returns:
        Dict with analyzed, failed, and processed counts.
    """
    stats = {"analyzed": 0, "failed": 0, "processed": 0}

    if skip_analysis or not analyzer:
        return stats

    # Query videos stuck in TRANSCRIPT_FETCHED with retry_count < max_retries
    query = (
        session.query(Video)
        .filter(Video.status == VideoStatus.TRANSCRIPT_FETCHED.value)
        .filter(Video.retry_count < settings.max_retries)
        .order_by(Video.liked_at.desc())
    )

    if limit:
        query = query.limit(limit)

    stuck_videos = query.all()

    if not stuck_videos:
        return stats

    if console:
        console.print(
            f"\n[yellow]Found {len(stuck_videos)} videos with transcripts awaiting analysis (retrying)...[/yellow]"
        )

    # Load transcripts for these videos
    transcripts_with_videos = []
    for video in stuck_videos:
        # Get the first unanalyzed transcript for this video
        transcript = (
            session.query(Transcript)
            .filter_by(video_id=video.video_id)
            .filter(Transcript.analysis == None)
            .first()
        )
        if transcript:
            transcripts_with_videos.append((video, transcript))

    if not transcripts_with_videos:
        return stats

    # Process in chunks matching the batch size
    chunk_size = settings.batch_size
    for i in range(0, len(transcripts_with_videos), chunk_size):
        chunk = transcripts_with_videos[i : i + chunk_size]

        if console:
            console.print(f"  [bold]Re-analyzing batch of {len(chunk)} transcripts...[/bold]")

        chunk_stats = _batch_analyze_chunk(session, chunk, analyzer, console, settings)
        stats["analyzed"] += chunk_stats["analyzed"]
        stats["failed"] += chunk_stats["failed"]

    stats["processed"] = len(stuck_videos)
    return stats
