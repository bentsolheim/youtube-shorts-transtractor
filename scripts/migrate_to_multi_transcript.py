#!/usr/bin/env python3
"""Migration script: Add multi-transcript support to database.

This script migrates the database schema to support multiple transcripts per video:
1. Adds 'source' column to transcripts table
2. Populates source from video.transcript_source
3. Creates new analyses table with transcript_id foreign key
4. Migrates existing analysis data

Run from project root:
    python scripts/migrate_to_multi_transcript.py
"""

import sqlite3
import sys
from pathlib import Path


def migrate(db_path: str = "data/ytts.db") -> None:
    """Run the migration."""
    if not Path(db_path).exists():
        print(f"Database not found: {db_path}")
        sys.exit(1)

    print(f"Migrating database: {db_path}")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        # Check if migration already done
        cursor.execute("PRAGMA table_info(transcripts)")
        columns = [col[1] for col in cursor.fetchall()]
        if "source" in columns:
            print("Migration already complete (source column exists)")
            return

        print("Step 1: Adding source column to transcripts...")
        cursor.execute("ALTER TABLE transcripts ADD COLUMN source TEXT")

        print("Step 2: Populating source from video.transcript_source...")
        cursor.execute("""
            UPDATE transcripts
            SET source = (
                SELECT v.transcript_source
                FROM videos v
                WHERE v.video_id = transcripts.video_id
            )
        """)

        # Set default for any nulls
        cursor.execute("""
            UPDATE transcripts
            SET source = 'whisper_local'
            WHERE source IS NULL
        """)

        print("Step 3: Creating index on (video_id, source)...")
        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS uq_transcript_video_source
            ON transcripts(video_id, source)
        """)

        print("Step 4: Backing up analyses table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analyses_backup AS
            SELECT * FROM analyses
        """)

        print("Step 5: Creating new analyses table with transcript_id...")
        cursor.execute("DROP TABLE IF EXISTS analyses_new")
        cursor.execute("""
            CREATE TABLE analyses_new (
                id INTEGER PRIMARY KEY,
                transcript_id INTEGER UNIQUE NOT NULL,
                primary_category TEXT,
                subcategory TEXT,
                summary TEXT,
                takeaways TEXT,
                topics TEXT,
                tags TEXT,
                raw_response TEXT,
                model_used TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (transcript_id) REFERENCES transcripts(id)
            )
        """)

        print("Step 6: Migrating analysis data...")
        cursor.execute("""
            INSERT INTO analyses_new (
                transcript_id, primary_category, subcategory, summary,
                takeaways, topics, tags, raw_response, model_used, created_at
            )
            SELECT
                t.id as transcript_id,
                a.primary_category,
                a.subcategory,
                a.summary,
                a.takeaways,
                a.topics,
                a.tags,
                a.raw_response,
                a.model_used,
                a.created_at
            FROM analyses_backup a
            JOIN transcripts t ON t.video_id = a.video_id
        """)

        print("Step 7: Replacing analyses table...")
        cursor.execute("DROP TABLE analyses")
        cursor.execute("ALTER TABLE analyses_new RENAME TO analyses")

        conn.commit()
        print("\nMigration complete!")

        # Print stats
        cursor.execute("SELECT COUNT(*) FROM transcripts")
        transcript_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM analyses")
        analysis_count = cursor.fetchone()[0]
        print(f"  Transcripts: {transcript_count}")
        print(f"  Analyses: {analysis_count}")

    except Exception as e:
        conn.rollback()
        print(f"Migration failed: {e}")
        sys.exit(1)
    finally:
        conn.close()


if __name__ == "__main__":
    migrate()
