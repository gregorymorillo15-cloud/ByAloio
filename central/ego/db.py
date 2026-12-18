"""Ego's memory: one SQLite file with its tables and word search (FTS5, built into SQLite)."""

from __future__ import annotations

import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # Only for the type checker: a real import would be circular (db -> traffic -> metrics -> projects -> db).
    from ego.traffic import Light

from ego.injection import Finding

SCHEMA_VERSION = 2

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
CREATE TABLE IF NOT EXISTS documents (
    source TEXT NOT NULL,
    path TEXT NOT NULL,
    blob_sha TEXT NOT NULL,
    body TEXT NOT NULL,
    external INTEGER NOT NULL DEFAULT 1 CHECK (external = 1),
    read_at TEXT NOT NULL,
    PRIMARY KEY (source, path)
);
CREATE TABLE IF NOT EXISTS heads (
    repo TEXT NOT NULL,
    branch TEXT NOT NULL,
    sha TEXT NOT NULL,
    checked_at TEXT NOT NULL,
    PRIMARY KEY (repo, branch)
);
CREATE TABLE IF NOT EXISTS findings (
    id INTEGER PRIMARY KEY,
    source TEXT NOT NULL,
    path TEXT NOT NULL,
    line INTEGER NOT NULL,
    phrase TEXT NOT NULL,
    found_at TEXT NOT NULL,
    alerted_at TEXT,
    UNIQUE (source, path, line, phrase)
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


def _index(conn: sqlite3.Connection, source: str, path: str, body: str) -> None:
    """Replace a document in the word search; the caller owns the transaction."""
    conn.execute("DELETE FROM search_index WHERE source = ? AND path = ?", (source, path))
    conn.execute("INSERT INTO search_index (source, path, body) VALUES (?, ?, ?)", (source, path, body))


def index_document(conn: sqlite3.Connection, source: str, path: str, body: str) -> None:
    """Add a document to the word search, replacing its previous version."""
    with conn:
        _index(conn, source, path, body)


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


def _save(conn: sqlite3.Connection, source: str, path: str, blob_sha: str, body: str, read_at: str) -> None:
    conn.execute(
        "INSERT OR REPLACE INTO documents (source, path, blob_sha, body, read_at) VALUES (?, ?, ?, ?, ?)",
        (source, path, blob_sha, body, read_at),
    )
    _index(conn, source, path, body)


def save_document(
    conn: sqlite3.Connection, source: str, path: str, blob_sha: str, body: str, read_at: str
) -> None:
    """Store a document read from outside (always marked external) and index it, in one step."""
    with conn:
        _save(conn, source, path, blob_sha, body, read_at)


def save_document_with_findings(
    conn: sqlite3.Connection,
    source: str,
    path: str,
    blob_sha: str,
    body: str,
    read_at: str,
    findings: list[Finding],
) -> None:
    """Store a document, index it and replace its findings in one step: all of it or none.

    A finding is identified by (source, path, phrase) plus its order among the findings with the
    same phrase, not by its line: when lines shift, the finding keeps its first-seen date and its
    alert state; one that is no longer in the document is forgotten.
    """
    with conn:
        _save(conn, source, path, blob_sha, body, read_at)
        old: dict[str, list[tuple[str, str | None]]] = {}
        rows = conn.execute(
            "SELECT phrase, found_at, alerted_at FROM findings WHERE source = ? AND path = ? "
            "ORDER BY line, id",
            (source, path),
        )
        for phrase, found_at, alerted_at in rows.fetchall():
            old.setdefault(phrase, []).append((found_at, alerted_at))
        conn.execute("DELETE FROM findings WHERE source = ? AND path = ?", (source, path))
        for finding in findings:
            kept = old.get(finding.phrase)
            found_at, alerted_at = kept.pop(0) if kept else (read_at, None)
            _add_finding(conn, source, finding, found_at, alerted_at)


def delete_document(conn: sqlite3.Connection, source: str, path: str) -> None:
    """Forget a document, also removing it from the word search."""
    with conn:
        conn.execute("DELETE FROM documents WHERE source = ? AND path = ?", (source, path))
        conn.execute("DELETE FROM search_index WHERE source = ? AND path = ?", (source, path))
        conn.execute("DELETE FROM findings WHERE source = ? AND path = ?", (source, path))


def stored_shas(conn: sqlite3.Connection, source: str) -> dict[str, str]:
    """Map each stored path of a source to the fingerprint of the version we hold."""
    rows = conn.execute("SELECT path, blob_sha FROM documents WHERE source = ?", (source,))
    return {path: sha for path, sha in rows}


def get_document(conn: sqlite3.Connection, source: str, path: str) -> str | None:
    row = conn.execute("SELECT body FROM documents WHERE source = ? AND path = ?", (source, path)).fetchone()
    return None if row is None else str(row[0])


def _stored_head(conn: sqlite3.Connection, repo: str, branch: str) -> str | None:
    row = conn.execute("SELECT sha FROM heads WHERE repo = ? AND branch = ?", (repo, branch)).fetchone()
    return None if row is None else str(row[0])


def get_head(conn: sqlite3.Connection, repo: str, branch: str) -> str | None:
    stored = _stored_head(conn, repo, branch)
    return None if stored is None else stored.split("|", 1)[0]


def get_head_tag(conn: sqlite3.Connection, repo: str, branch: str) -> str:
    """The extra note saved with the head (what was left out of the reading); empty if none."""
    stored = _stored_head(conn, repo, branch)
    return stored.split("|", 1)[1] if stored is not None and "|" in stored else ""


def set_head(
    conn: sqlite3.Connection, repo: str, branch: str, sha: str, checked_at: str, tag: str = ""
) -> None:
    """Remember the head read; `tag` is encoded next to the sha (no schema change needed)."""
    with conn:
        conn.execute(
            "INSERT OR REPLACE INTO heads (repo, branch, sha, checked_at) VALUES (?, ?, ?, ?)",
            (repo, branch, f"{sha}|{tag}" if tag else sha, checked_at),
        )


def _add_finding(
    conn: sqlite3.Connection, source: str, finding: Finding, found_at: str, alerted_at: str | None = None
) -> None:
    conn.execute(
        "INSERT OR IGNORE INTO findings (source, path, line, phrase, found_at, alerted_at) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (source, finding.path, finding.line, finding.phrase, found_at, alerted_at),
    )


def add_finding(conn: sqlite3.Connection, source: str, finding: Finding, found_at: str) -> None:
    """Record a hidden-order finding; the same path, line and phrase is stored only once."""
    with conn:
        _add_finding(conn, source, finding, found_at)


def save_light(
    conn: sqlite3.Connection,
    project: str,
    light: Light,
    computed_at: str,
) -> None:
    """Saves a traffic light into traffic_lights; missing (color is None) is not saved."""
    if light.color is None:
        return
    reason = "; además, ".join(light.reasons) if light.reasons else ""
    with conn:
        conn.execute(
            "INSERT INTO traffic_lights (project, color, reason, computed_at) VALUES (?, ?, ?, ?)",
            (project, light.color, reason, computed_at),
        )
