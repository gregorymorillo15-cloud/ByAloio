"""The fixture repository of fase 2 (paso 4) travels through the same reading path as real GitHub."""

import re
import sqlite3
from pathlib import Path

import pytest

from ego.brain import sync_repo
from ego.db import get_document, open_db, stored_shas
from ego.github import GitHubClient
from ego.secret_patterns import find_secrets
from ego.secrets import Secret
from tests.esperados import BRAIN_DIR, CASES, DATA_DIR, NOW, VIVO_DIR
from tests.fakes import FakeTransport, routes_from_folder

BRAIN = "aloio-pruebas/cerebro"
FAKE_TOKEN = "gh" + "p_" + "Zz9" * 12
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"\b(?:\+?1[ -]?)?\(?8[024]9\)?[ -]?\d{3}[ -]?\d{4}\b")


@pytest.fixture
def conn(tmp_path: Path) -> sqlite3.Connection:
    return open_db(tmp_path / "ego.sqlite")


def client_for(folder: Path, branch: str) -> tuple[GitHubClient, FakeTransport]:
    fake = FakeTransport(routes_from_folder(folder, BRAIN, branch))
    return GitHubClient(Secret(FAKE_TOKEN), fake), fake


def text_of(path: Path) -> str:
    return path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")


def test_fixture_repo_loads(conn: sqlite3.Connection) -> None:
    client, _ = client_for(VIVO_DIR, "estado-vivo")
    report = sync_repo(client, conn, "vivo", BRAIN, "estado-vivo", (), NOW)
    assert report.changed and report.skipped == () and report.findings == 0
    folders = {p.name for p in (VIVO_DIR / "proyectos").iterdir() if p.is_dir()}
    assert folders == set(CASES)
    for case, expected in CASES.items():
        base = VIVO_DIR / "proyectos" / case
        for name in (*expected.files, "LEEME.md"):
            assert get_document(conn, "vivo", f"proyectos/{case}/{name}") == text_of(base / name)
    assert get_document(conn, "vivo", "proyectos/sin-plan/PLAN.md") is None
    assert get_document(conn, "vivo", "proyectos/vacio/ESTADO.md") == ""
    assert report.read == sum(len(e.files) + 1 for e in CASES.values())


def test_fixture_brain_loads(conn: sqlite3.Connection) -> None:
    client, _ = client_for(BRAIN_DIR, "main")
    sync_repo(client, conn, "cerebro", BRAIN, "main", (), NOW)
    assert set(stored_shas(conn, "cerebro")) == {"CLAUDE.md", "clientes/README.md"}
    assert get_document(conn, "cerebro", "CLAUDE.md") == text_of(BRAIN_DIR / "CLAUDE.md")


def test_fixture_brain_in_test_mode_never_asks_for_clients(tmp_path: Path) -> None:
    conn = open_db(tmp_path / "modo-pruebas.sqlite")
    client, fake = client_for(BRAIN_DIR, "main")
    sync_repo(client, conn, "cerebro", BRAIN, "main", ("clientes/",), NOW)
    assert set(stored_shas(conn, "cerebro")) == {"CLAUDE.md"}
    blob_calls = [url for url in fake.calls if "/git/blobs/" in url]
    assert len(blob_calls) == 1  # only CLAUDE.md; clientes/README.md is never downloaded


def test_every_case_explains_itself() -> None:
    for case in CASES:
        note = (VIVO_DIR / "proyectos" / case / "LEEME.md").read_text(encoding="utf-8")
        assert "2026-11-04" in note and "19:00" in note, case


def test_fixture_data_has_no_secrets_or_contacts() -> None:
    problems = []
    for path in sorted(p for p in DATA_DIR.rglob("*") if p.is_file()):
        text = path.read_text(encoding="utf-8")
        found = find_secrets(text)
        found += ["correo"] if EMAIL.search(text) else []
        found += ["teléfono"] if PHONE.search(text) else []
        problems += [f"{path.relative_to(DATA_DIR)}: {name}" for name in found]
    assert problems == [], "\n".join(problems)
