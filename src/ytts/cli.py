"""CLI interface for YouTube Liked Videos Transcription & Analysis."""

import logging
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.logging import RichHandler
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from ytts.config import get_settings
from ytts.database.models import VideoStatus, get_session, init_db

# Configure logging to show warnings and errors via Rich
logging.basicConfig(
    level=logging.WARNING,
    format="%(message)s",
    handlers=[RichHandler(console=Console(stderr=True), show_path=False, show_time=False)],
)

app = typer.Typer(
    name="ytts",
    help="YouTube Liked Videos Transcription & Analysis System",
    add_completion=False,
)
console = Console()


def get_db_session():
    """Get database session, initializing if needed."""
    settings = get_settings()
    settings.ensure_dirs()
    engine = init_db(str(settings.database_path))
    return get_session(engine)


@app.command()
def auth():
    """Authenticate with YouTube using OAuth 2.0."""
    from ytts.youtube.auth import AuthenticationError, authenticate

    console.print("[bold]Starting YouTube OAuth 2.0 authentication...[/bold]")

    try:
        credentials = authenticate()
        if credentials:
            console.print("[green]Successfully authenticated with YouTube![/green]")
        else:
            console.print("[red]Authentication failed.[/red]")
            raise typer.Exit(1)
    except AuthenticationError as e:
        console.print(f"[red]Authentication failed: {e}[/red]")
        raise typer.Exit(1)
    except ValueError as e:
        console.print(f"[red]Configuration error: {e}[/red]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Unexpected error: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def sync(
    limit: Optional[int] = typer.Option(
        None, "--limit", "-l", help="Maximum number of videos to sync"
    ),
):
    """Sync liked videos from YouTube."""
    from ytts.youtube.client import YouTubeClient

    console.print("[bold]Syncing liked videos from YouTube...[/bold]")

    session = get_db_session()

    try:
        client = YouTubeClient()

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("Fetching liked videos...", total=None)
            new_count, updated_count = client.sync_liked_videos(session, limit=limit)
            progress.update(task, completed=True)

        console.print(f"[green]Sync complete![/green]")
        console.print(f"  New videos: {new_count}")
        console.print(f"  Updated: {updated_count}")

    except ValueError as e:
        console.print(f"[red]Authentication error: {e}[/red]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Sync error: {e}[/red]")
        raise typer.Exit(1)
    finally:
        session.close()


@app.command("import-csv")
def import_csv(
    path: Path = typer.Argument(
        ...,
        help="Path to yt-playlist-export CSV file",
        exists=True,
    ),
    dry_run: bool = typer.Option(
        False,
        "--dry-run",
        "-n",
        help="Parse and show stats without importing",
    ),
    limit: Optional[int] = typer.Option(
        None,
        "--limit",
        "-l",
        help="Maximum number of videos to import",
    ),
):
    """Import liked videos from yt-playlist-export CSV.

    First export your liked videos using yt-playlist-export:
        pip install yt-playlist-export
        yt-playlist-export --browser chrome -f csv -o liked.csv "https://www.youtube.com/playlist?list=LL"

    Then import:
        ytts import-csv liked.csv
    """
    from rich.progress import BarColumn, TaskProgressColumn, TimeElapsedColumn

    from ytts.takeout.importer import TakeoutImporter
    from ytts.takeout.parser import TakeoutParseError, TakeoutParser

    console.print("[bold]Parsing CSV file...[/bold]")

    parser = TakeoutParser()

    try:
        videos = parser.parse_file(path)
    except TakeoutParseError as e:
        console.print(f"[red]Parse error: {e}[/red]")
        raise typer.Exit(1)

    if not videos:
        console.print("[yellow]No videos found in file.[/yellow]")
        raise typer.Exit(0)

    console.print(f"Total videos found: [green]{len(videos)}[/green]")

    if limit and limit < len(videos):
        videos = videos[:limit]
        console.print(f"Limited to: [yellow]{limit} videos[/yellow]")

    session = get_db_session()

    try:
        importer = TakeoutImporter(session)
        preview = importer.get_import_preview(videos)

        console.print("\n[bold]Database Comparison:[/bold]")
        console.print(f"  Already in database: {preview['already_in_database']}")
        console.print(f"  New videos: [green]{preview['new_videos']}[/green]")

        if dry_run:
            console.print("\n[yellow]Dry run complete. Run without --dry-run to import.[/yellow]")
            return

        if preview['new_videos'] == 0:
            console.print("\n[yellow]No new videos to import.[/yellow]")
            return

        console.print("\n[bold]Importing videos...[/bold]")

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            TimeElapsedColumn(),
            console=console,
        ) as progress:
            task = progress.add_task("Importing...", total=len(videos))

            def update_progress(current, total):
                progress.update(task, completed=current)

            stats = importer.import_videos(videos, progress_callback=update_progress)
            progress.update(task, completed=len(videos))

        console.print(f"\n[green]Import complete![/green]")
        console.print(f"  New videos: {stats.new_videos}")
        console.print(f"  Skipped (duplicates): {stats.skipped_duplicates}")

        if stats.errors:
            console.print(f"  [yellow]Errors: {len(stats.errors)}[/yellow]")

    except Exception as e:
        console.print(f"[red]Import error: {e}[/red]")
        raise typer.Exit(1)
    finally:
        session.close()


@app.command()
def update(
    limit: Optional[int] = typer.Option(
        None, "--limit", "-l", help="Maximum number of videos to sync from YouTube"
    ),
    chunk_size: int = typer.Option(
        5, "--chunk-size", "-c", help="Videos per processing chunk"
    ),
    skip_analysis: bool = typer.Option(
        False, "--skip-analysis", help="Skip LLM analysis step"
    ),
):
    """Sync, process, and export in one step.

    1. Syncs only NEW liked videos (stops when encountering already-synced videos)
    2. Processes all pending videos (fetch transcripts + analyze)
    3. Exports completed videos to markdown files

    Use 'ytts sync' instead if you want to update metadata for existing videos.
    """
    from ytts.export.generator import export_videos
    from ytts.pipeline.orchestrator import process_videos
    from ytts.youtube.client import YouTubeClient

    session = get_db_session()

    try:
        # Phase 1: Sync (only new videos)
        console.print("[bold]Phase 1: Syncing new liked videos from YouTube...[/bold]")
        client = YouTubeClient()
        new_count, updated_count = client.sync_liked_videos(
            session, limit=limit, console=console, stop_on_existing=True
        )
        console.print(f"[green]Sync complete![/green] New: {new_count}, Updated: {updated_count}")

        # Phase 2: Process
        console.print("\n[bold]Phase 2: Processing pending videos...[/bold]")
        stats = process_videos(
            session,
            chunk_size=chunk_size,
            skip_analysis=skip_analysis,
            console=console,
        )

        # Phase 3: Export
        console.print("\n[bold]Phase 3: Exporting to markdown...[/bold]")
        settings = get_settings()
        export_count = export_videos(
            session,
            output_dir=settings.output_dir,
            console=console,
        )

        console.print(f"\n[green]Update complete![/green]")
        console.print(f"  Synced: {new_count} new, {updated_count} updated")
        console.print(f"  Processed: {stats.get('transcripts_fetched', 0)} transcripts, {stats.get('analyzed', 0)} analyzed")
        console.print(f"  Exported: {export_count} markdown files")
        if stats.get('failed', 0) > 0:
            console.print(f"  [red]Failed: {stats.get('failed', 0)}[/red]")

    except ValueError as e:
        console.print(f"[red]Authentication error: {e}[/red]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)
    finally:
        session.close()


@app.command()
def process(
    limit: Optional[int] = typer.Option(
        None, "--limit", "-l", help="Maximum number of videos to process"
    ),
    chunk_size: int = typer.Option(
        5, "--chunk-size", "-c", help="Videos per chunk (parallel transcription + batch analysis)"
    ),
    video_id: Optional[str] = typer.Option(
        None, "--video-id", "-v", help="Process a specific video by ID"
    ),
    skip_analysis: bool = typer.Option(
        False, "--skip-analysis", help="Skip LLM analysis step"
    ),
):
    """Process videos: fetch transcripts and analyze content.

    Videos are processed in chunks for better progress visibility:
    1. Fetch transcripts in parallel for chunk
    2. Batch analyze all transcripts (50% cost savings)
    3. Mark videos as completed
    """
    from ytts.pipeline.orchestrator import process_videos

    console.print("[bold]Processing videos...[/bold]")

    session = get_db_session()

    try:
        stats = process_videos(
            session,
            limit=limit,
            chunk_size=chunk_size,
            video_id=video_id,
            skip_analysis=skip_analysis,
            console=console,
        )

        console.print(f"\n[green]Processing complete![/green]")
        console.print(f"  Chunks processed: {stats.get('chunks_processed', 0)}")
        console.print(f"  Transcripts fetched: {stats.get('transcripts_fetched', 0)}")
        console.print(f"  Videos analyzed: {stats.get('analyzed', 0)}")
        console.print(f"  Failed: {stats.get('failed', 0)}")

    except Exception as e:
        console.print(f"[red]Processing error: {e}[/red]")
        raise typer.Exit(1)
    finally:
        session.close()


@app.command()
def status():
    """Show processing statistics."""
    from sqlalchemy import func

    from ytts.database.models import Video

    session = get_db_session()

    try:
        # Count videos by status
        status_counts = (
            session.query(Video.status, func.count(Video.id))
            .group_by(Video.status)
            .all()
        )

        total = session.query(Video).count()

        # Create status table
        table = Table(title="Video Processing Status")
        table.add_column("Status", style="cyan")
        table.add_column("Count", justify="right", style="green")
        table.add_column("Percentage", justify="right")

        for status, count in status_counts:
            pct = f"{(count / total * 100):.1f}%" if total > 0 else "0%"
            table.add_row(status, str(count), pct)

        table.add_row("", "", "", style="dim")
        table.add_row("[bold]Total[/bold]", f"[bold]{total}[/bold]", "100%")

        console.print(table)

        # Show recent activity
        recent = (
            session.query(Video)
            .filter(Video.status == VideoStatus.COMPLETED.value)
            .order_by(Video.updated_at.desc())
            .limit(5)
            .all()
        )

        if recent:
            console.print("\n[bold]Recently Completed:[/bold]")
            for video in recent:
                console.print(f"  - {video.title[:60]}...")

    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)
    finally:
        session.close()


@app.command()
def export(
    limit: Optional[int] = typer.Option(
        None, "--limit", "-l", help="Maximum number of videos to export"
    ),
    force: bool = typer.Option(
        False, "--force", "-f", help="Re-export already exported videos"
    ),
):
    """Generate markdown files for processed videos."""
    from ytts.export.generator import export_videos

    console.print("[bold]Exporting videos to markdown...[/bold]")

    session = get_db_session()
    settings = get_settings()

    try:
        count = export_videos(
            session,
            output_dir=settings.output_dir,
            limit=limit,
            force=force,
            console=console,
        )

        console.print(f"\n[green]Export complete![/green]")
        console.print(f"  Files generated: {count}")
        console.print(f"  Output directory: {settings.output_dir}")

    except Exception as e:
        console.print(f"[red]Export error: {e}[/red]")
        raise typer.Exit(1)
    finally:
        session.close()


@app.command("test-download")
def test_download(
    video_id: str = typer.Argument(..., help="YouTube video ID to test"),
):
    """Test audio download for a specific video ID.

    Useful for debugging yt-dlp issues with specific videos.
    """
    from ytts.transcripts.fetcher import TranscriptFetcher

    console.print(f"[bold]Testing audio download for: {video_id}[/bold]")

    settings = get_settings()
    settings.ensure_dirs()

    fetcher = TranscriptFetcher()

    try:
        audio_path = fetcher._download_audio(video_id)
        if audio_path and audio_path.exists():
            size_mb = audio_path.stat().st_size / (1024 * 1024)
            console.print(f"[green]Success![/green]")
            console.print(f"  Path: {audio_path}")
            console.print(f"  Size: {size_mb:.2f} MB")
        else:
            console.print(f"[red]Download failed[/red]")
            if fetcher.error_code:
                console.print(f"  Error code: {fetcher.error_code.value}")
            if fetcher.error_message:
                console.print(f"  Error: {fetcher.error_message}")
            raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def config():
    """Show current configuration."""
    settings = get_settings()

    table = Table(title="Current Configuration")
    table.add_column("Setting", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Database", str(settings.database_path))
    table.add_row("Output Directory", str(settings.output_dir))
    table.add_row("Audio Cache", str(settings.audio_cache_dir))
    table.add_row("Whisper Model", settings.whisper_model)
    table.add_row("Whisper Device", settings.whisper_device)
    table.add_row("LLM Model", settings.llm_model)
    table.add_row(
        "YouTube Auth",
        "[green]Configured[/green]" if settings.youtube_client_id else "[red]Not set[/red]",
    )
    table.add_row(
        "Anthropic API",
        "[green]Configured[/green]" if settings.anthropic_api_key else "[red]Not set[/red]",
    )

    console.print(table)


if __name__ == "__main__":
    app()
