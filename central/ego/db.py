"""Ego's memory: one SQLite file with its tables and word search (FTS5, built into SQLite)."""

from __future__ import annotations

import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path

SCHEMA_VERSION = 1

SCHEMA = """
CREATE TABLE IF NOT EXISTS readings (
    id INTEGER PRIMARY KEY,
    source TEXT NOT NULL,
    path TEXT NOT NULL,
    commit_sha TEXT,
    read_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS traffic_lights (
    id INTEGER PRIMARY KEY,
    project TEXT NOT NULL,
    color TEXT NOT NULL CHECK (color IN ('verde', 'amarillo', 'rojo', 'sin método')),
    reason TEXT NOT NULL,
    computed_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS ai_spend (
    id INTEGER PRIMARY KEY,
    called_at TEXT NOT NULL,
    model TEXT NOT NULL,
    purpose TEXT NOT NULL,
    input_tokens INTEGER NOT NULL,
    output_tokens INTEGER NOT NULL,
    cost_usd TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY,
    kind TEXT NOT NULL,
    project TEXT,
    message TEXT NOT NULL,
    sent_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    conversation_id TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('gregory', 'ego')),
    text TEXT NOT NULL,
    chat_id INTEGER,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS learnings (
    id INTEGER PRIMARY KEY,
    text TEXT NOT NULL,
    source TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('dicho', 'patron')),
    confirmed INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL,
    deleted_at TEXT
);
CREATE TABLE IF NOT EXISTS answer_paths (
    id INTEGER PRIMARY KEY,
    message_id INTEGER NOT NULL REFERENCES messages (id),
    step INTEGER NOT NULL,
    document TEXT NOT NULL,
    reason TEXT NOT NULL
);
CREATE VIRTUAL TABLE IF NOT EXISTS search_index USING fts5 (
    source UNINDEXED, path UNINDEXED, body, tokenize = "unicode61 remove_diacritics 2"
);
"""


class DatabaseError(Exception):
    """Ego's memory cannot be used. Message in Spanish."""


@dataclass(frozen=True)
class SearchHit:
    source: str
    path: str
    snippet: str


def open_db(path: Path) -> sqlite3.Connection:
    """Open (or create) Ego's memory and make sure its tables exist."""
    conn: sqlite3.Connection | None = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(path)
        version = conn.execute("PRAGMA user_version").fetchone()[0]
        if version > SCHEMA_VERSION:
            raise DatabaseError(
                f"la base {path} es de una versión más nueva de Ego ({version}); "
                f"este Ego conoce hasta la {SCHEMA_VERSION}"
            )
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(SCHEMA)
        conn.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
        conn.commit()
        return conn
    except (sqlite3.Error, OSError, DatabaseError) as error:
        if conn is not None:
            conn.close()
        if isinstance(error, DatabaseError):
            raise
        raise DatabaseError(
            f"no se puede abrir la memoria de Ego en {path}: "
            "no es una base de Ego o la carpeta no se puede usar"
        ) from None


def index_document(conn: sqlite3.Connection, source: str, path: str, body: str) -> None:
    """Add a document to the word search, replacing its previous version."""
    with conn:
        conn.execute("DELETE FROM search_index WHERE source = ? AND path = ?", (source, path))
        conn.execute("INSERT INTO search_index (source, path, body) VALUES (?, ?, ?)", (source, path, body))


def search(conn: sqlite3.Connection, query: str, limit: int = 10) -> list[SearchHit]:
    """Find documents that contain every word of the query. Punctuation is ignored, so it never fails."""
    words = re.findall(r"\w+", query)
    if not words:
        return []
    match = " ".join(f'"{word}"' for word in words)
    rows = conn.execute(
        "SELECT source, path, snippet(search_index, 2, '[', ']', '…', 12) FROM search_index "
        "WHERE search_index MATCH ? ORDER BY rank LIMIT ?",
        (match, limit),
    )
    return [SearchHit(source, path, snippet) for source, path, snippet in rows]
