"""CLI interface for YouTube Liked Videos Transcription & Analysis."""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from ytts.config import get_settings
from ytts.database.models import VideoStatus, get_session, init_db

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
    from ytts.youtube.auth import authenticate

    console.print("[bold]Starting YouTube OAuth 2.0 authentication...[/bold]")

    try:
        credentials = authenticate()
        if credentials:
            console.print("[green]Successfully authenticated with YouTube![/green]")
        else:
            console.print("[red]Authentication failed.[/red]")
            raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Authentication error: {e}[/red]")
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
    client = YouTubeClient()

    try:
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

    except Exception as e:
        console.print(f"[red]Sync error: {e}[/red]")
        raise typer.Exit(1)
    finally:
        session.close()


@app.command()
def process(
    limit: Optional[int] = typer.Option(
        None, "--limit", "-l", help="Maximum number of videos to process"
    ),
    video_id: Optional[str] = typer.Option(
        None, "--video-id", "-v", help="Process a specific video by ID"
    ),
    skip_analysis: bool = typer.Option(
        False, "--skip-analysis", help="Skip LLM analysis step"
    ),
):
    """Process videos: fetch transcripts and analyze content."""
    from ytts.pipeline.orchestrator import process_videos

    console.print("[bold]Processing videos...[/bold]")

    session = get_db_session()

    try:
        stats = process_videos(
            session,
            limit=limit,
            video_id=video_id,
            skip_analysis=skip_analysis,
            console=console,
        )

        console.print(f"\n[green]Processing complete![/green]")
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
