"""The write lock: Ego only writes inside tablero/ (spec section 6, check 5)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from ego.guard import WriteForbiddenError, write_board_file


def test_writes_inside_board(tmp_path: Path) -> None:
    target = write_board_file(tmp_path, "ego/aprendizajes.md", "hola")
    assert target == (tmp_path / "tablero" / "ego" / "aprendizajes.md").resolve()
    assert target.read_text(encoding="utf-8") == "hola"


@pytest.mark.parametrize(
    "relative",
    ["../CLAUDE.md", "ego/../../CLAUDE.md", "/etc/x", "C:/x", "ego\\..\\..\\x", ""],
)
def test_rejects_escapes(tmp_path: Path, relative: str) -> None:
    with pytest.raises(WriteForbiddenError):
        write_board_file(tmp_path, relative, "x")
    outside = [p for p in tmp_path.rglob("*") if "tablero" not in p.relative_to(tmp_path).parts]
    assert outside == []
    assert not (tmp_path.parent / "CLAUDE.md").exists()


def test_rejects_board_as_file(tmp_path: Path) -> None:
    (tmp_path / "tablero").write_text("soy un archivo", encoding="utf-8")
    with pytest.raises(WriteForbiddenError):
        write_board_file(tmp_path, "x.md", "x")


def test_rejects_symlink_out(tmp_path: Path) -> None:
    root = tmp_path / "root"
    outside = tmp_path / "afuera"
    (root / "tablero").mkdir(parents=True)
    outside.mkdir()
    try:
        (root / "tablero" / "fuga").symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("Este sistema no permite crear enlaces simbólicos (falta el modo desarrollador).")
    with pytest.raises(WriteForbiddenError):
        write_board_file(root, "fuga/x.md", "x")
    assert list(outside.iterdir()) == []


_FORBIDDEN = re.compile(
    r"\.write_text\s*\(|\.write_bytes\s*\(|\.unlink\s*\("
    r"|\bopen\s*\([^)]*['\"][rwax+bt]*[wax][rwax+bt]*['\"]"
)
_ALLOWED = {"guard.py", "db.py"}


def test_only_writer_in_package() -> None:
    package = Path(__file__).resolve().parent.parent / "ego"
    offenders = [
        py.name
        for py in sorted(package.glob("*.py"))
        if py.name not in _ALLOWED and _FORBIDDEN.search(py.read_text(encoding="utf-8"))
    ]
    assert offenders == []


def test_scanner_catches_known_patterns() -> None:
    for sample in [
        "p.write_text('x')",
        "p.write_bytes(b)",
        "p.unlink()",
        "open(p, 'w')",
        'open(p, "a")',
        "open(p,'x')",
    ]:
        assert _FORBIDDEN.search(sample), sample
    assert not _FORBIDDEN.search("open(p, 'r')")
