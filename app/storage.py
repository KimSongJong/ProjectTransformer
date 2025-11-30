"""SQLite helper for saving and reading sentiment history."""
from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Generator, Iterable, Tuple

from .config import DB_PATH, HISTORY_LIMIT

SCHEMA = """
CREATE TABLE IF NOT EXISTS sentiments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT NOT NULL,
    sentiment TEXT NOT NULL,
    score REAL NOT NULL,
    timestamp TEXT NOT NULL
);
"""


def init_db(path: Path = DB_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as conn:
        conn.execute(SCHEMA)
        conn.commit()


@contextmanager
def get_connection(path: Path = DB_PATH) -> Generator[sqlite3.Connection, None, None]:
    init_db(path)
    conn = sqlite3.connect(path)
    try:
        yield conn
    finally:
        conn.close()


def insert_sentiment(text: str, sentiment: str, score: float, path: Path = DB_PATH) -> None:
    timestamp = datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%S")
    with get_connection(path) as conn:
        conn.execute(
            "INSERT INTO sentiments(text, sentiment, score, timestamp) VALUES (?, ?, ?, ?)",
            (text, sentiment, score, timestamp),
        )
        conn.commit()


def fetch_history(limit: int = HISTORY_LIMIT, path: Path = DB_PATH) -> Iterable[Tuple[str, str, float, str]]:
    with get_connection(path) as conn:
        cursor = conn.execute(
            "SELECT text, sentiment, score, timestamp FROM sentiments ORDER BY timestamp DESC LIMIT ?",
            (limit,),
        )
        return cursor.fetchall()


def clear_all_sentiments(path: Path = DB_PATH) -> None:
    """Delete all sentiment records from the database."""
    with get_connection(path) as conn:
        conn.execute("DELETE FROM sentiments")
        conn.commit()


