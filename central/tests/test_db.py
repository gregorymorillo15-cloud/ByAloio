import sqlite3
from pathlib import Path

import pytest

from ego.db import SCHEMA_VERSION, DatabaseError, index_document, open_db, search

TABLES = {
    "readings",
    "traffic_lights",
    "ai_spend",
    "alerts",
    "messages",
    "learnings",
    "answer_paths",
    "search_index",
}
ODD_QUERIES = ['"factura" -urgente', "¿cuánto?", "a AND OR", '""', "", "   ", "NEAR(", "*"]


def test_creates_all_tables(tmp_path: Path) -> None:
    conn = open_db(tmp_path / "ego.sqlite")
    names = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    assert TABLES <= names
    assert conn.execute("PRAGMA user_version").fetchone()[0] == SCHEMA_VERSION == 1


def test_reopen_keeps_data(tmp_path: Path) -> None:
    path = tmp_path / "ego.sqlite"
    conn = open_db(path)
    index_document(conn, "cerebro", "estudio/empresa.md", "La empresa en detalle")
    conn.close()
    assert search(open_db(path), "empresa")[0].path == "estudio/empresa.md"


def test_creates_missing_folder(tmp_path: Path) -> None:
    open_db(tmp_path / "datos" / "nuevo" / "ego.sqlite")
    assert (tmp_path / "datos" / "nuevo" / "ego.sqlite").is_file()


def test_newer_schema_refused_in_spanish(tmp_path: Path) -> None:
    path = tmp_path / "ego.sqlite"
    with sqlite3.connect(path) as conn:
        conn.execute("PRAGMA user_version = 99")
    with pytest.raises(DatabaseError) as caught:
        open_db(path)
    assert "versión más nueva de Ego" in str(caught.value)


def test_search_ignores_accents(tmp_path: Path) -> None:
    conn = open_db(tmp_path / "ego.sqlite")
    index_document(conn, "cerebro", "estudio/servicios-y-precios.md", "El diagnóstico cuesta 50 USD")
    hits = search(conn, "diagnostico")
    assert [hit.path for hit in hits] == ["estudio/servicios-y-precios.md"]
    assert hits[0].source == "cerebro"


def test_reindex_replaces(tmp_path: Path) -> None:
    conn = open_db(tmp_path / "ego.sqlite")
    index_document(conn, "cerebro", "a.md", "texto viejo")
    index_document(conn, "cerebro", "a.md", "texto nuevo")
    assert search(conn, "viejo") == []
    assert len(search(conn, "nuevo")) == 1


@pytest.mark.parametrize("query", ODD_QUERIES)
def test_search_with_punctuation_never_fails(tmp_path: Path, query: str) -> None:
    conn = open_db(tmp_path / "ego.sqlite")
    index_document(conn, "cerebro", "a.md", "la factura urgente, ¿cuánto cuesta?")
    assert isinstance(search(conn, query), list)


def test_bad_color_rejected(tmp_path: Path) -> None:
    conn = open_db(tmp_path / "ego.sqlite")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute(
            "INSERT INTO traffic_lights (project, color, reason, computed_at) "
            "VALUES ('x', 'morado', 'r', 't')"
        )


def test_not_a_database_refused_in_spanish(tmp_path: Path) -> None:
    path = tmp_path / "ego.sqlite"
    path.write_text("esto no es una base de datos" * 100, encoding="utf-8")
    with pytest.raises(DatabaseError) as caught:
        open_db(path)
    assert "no se puede abrir la memoria de Ego" in str(caught.value)


def test_folder_as_database_refused_in_spanish(tmp_path: Path) -> None:
    with pytest.raises(DatabaseError):
        open_db(tmp_path)


def test_parent_is_a_file_refused_in_spanish(tmp_path: Path) -> None:
    (tmp_path / "archivo").write_text("x", encoding="utf-8")
    with pytest.raises(DatabaseError):
        open_db(tmp_path / "archivo" / "ego.sqlite")
