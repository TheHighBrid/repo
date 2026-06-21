from __future__ import annotations

import sqlite3
from pathlib import Path

from .models import ApplicationRecord

SCHEMA = """
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    company TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE,
    source TEXT NOT NULL,
    cover_letter_path TEXT NOT NULL,
    status TEXT NOT NULL,
    notes TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL
);
"""


def connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute(SCHEMA)
    return conn


def upsert_application(db_path: Path, record: ApplicationRecord) -> None:
    with connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO applications (title, company, url, source, cover_letter_path, status, notes, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(url) DO UPDATE SET
                cover_letter_path=excluded.cover_letter_path,
                status=excluded.status,
                notes=excluded.notes,
                updated_at=excluded.updated_at
            """,
            (record.job.title, record.job.company, record.job.url, record.job.source,
             record.cover_letter_path, record.status, record.notes, record.updated_at),
        )


def list_applications(db_path: Path) -> list[tuple[str, str, str, str]]:
    with connect(db_path) as conn:
        return list(conn.execute("SELECT company, title, status, url FROM applications ORDER BY updated_at DESC"))
