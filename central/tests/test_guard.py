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


@pytest.mark.parametrize(
    "relative",
    [
        "ego/informe.md:oculto",
        "a:b/x.md",
        "CON",
        "ego/nul.txt",
        "Com1.md",
        "lpt9",
        "ego/AUX/x.md",
        "x.md.",
        "x.md ",
    ],
)
def test_rejects_windows_traps(tmp_path: Path, relative: str) -> None:
    with pytest.raises(WriteForbiddenError):
        write_board_file(tmp_path, relative, "x")
    assert list(tmp_path.rglob("*")) == []


@pytest.mark.parametrize(
    "relative",
    ["ego/COM0", "lpt0.md", "ego/com¹.md", "LPT³", "CONIN$", "ego/conout$.txt"],
)
def test_rejects_more_reserved_names(tmp_path: Path, relative: str) -> None:
    with pytest.raises(WriteForbiddenError):
        write_board_file(tmp_path, relative, "x")
    assert list(tmp_path.rglob("*")) == []


@pytest.mark.parametrize(
    "relative",
    ["ego/a?b.md", "x*.md", "a<b.md", "a>b.md", "a|b.md", 'a"b.md', "a\tb.md", "a\x1fb.md"],
)
def test_rejects_characters_windows_forbids(tmp_path: Path, relative: str) -> None:
    with pytest.raises(WriteForbiddenError):
        write_board_file(tmp_path, relative, "x")
    assert list(tmp_path.rglob("*")) == []


@pytest.mark.parametrize(
    "relative", ["ego/consola.md", "ego/nulo.md", "ego/com10.md", "ego/conin.md", "ego/lpt.md"]
)
def test_allows_similar_safe_names(tmp_path: Path, relative: str) -> None:
    target = write_board_file(tmp_path, relative, "hola")
    assert target.read_text(encoding="utf-8") == "hola"


def test_rejects_board_as_file(tmp_path: Path) -> None:
    (tmp_path / "tablero").write_text("soy un archivo", encoding="utf-8")
    with pytest.raises(WriteForbiddenError):
        write_board_file(tmp_path, "x.md", "x")


def test_rejects_symlinked_board(tmp_path: Path) -> None:
    root = tmp_path / "root"
    outside = tmp_path / "afuera"
    root.mkdir()
    outside.mkdir()
    try:
        (root / "tablero").symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("Este sistema no permite crear enlaces simbólicos (falta el modo desarrollador).")
    with pytest.raises(WriteForbiddenError):
        write_board_file(root, "ego/x.md", "x")
    assert list(outside.iterdir()) == []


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


# Note: a bare `.replace(` is NOT flagged because str.replace is everywhere; only `os.replace(` is.
# `open(` covers both the builtin and Path.open; the mode is searched on the rest of the line so
# nested calls such as open(str(p), "w") are caught.
_FORBIDDEN = re.compile(
    r"\.write_text\s*\(|\.write_bytes\s*\(|\.unlink\s*\(|\.touch\s*\(|\.rmdir\s*\(|\.rename\s*\("
    r"|\bos\.(?:remove|rename|replace|unlink|rmdir|removedirs|makedirs|mkdir)\s*\("
    r"|\bshutil\."
    r"|\bopen\s*\([^\n]*['\"][rbt+]*[wax][rwxabt+]*['\"]"
)
_ALLOWED = {"guard.py", "db.py"}


def test_only_writer_in_package() -> None:
    package = Path(__file__).resolve().parent.parent / "ego"
    offenders = [
        py.relative_to(package).as_posix()
        for py in sorted(package.rglob("*.py"))
        if py.relative_to(package).as_posix() not in _ALLOWED
        and _FORBIDDEN.search(py.read_text(encoding="utf-8"))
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
        'open(str(p), "w")',
        "open(Path(x), 'a')",
        "p.open('w')",
        "p.open(mode='x')",
        "os.remove(p)",
        "os.rename(a, b)",
        "os.replace(a, b)",
        "shutil.copy(a, b)",
        "p.rename(q)",
        "p.touch()",
        "p.rmdir()",
    ]:
        assert _FORBIDDEN.search(sample), sample
    assert not _FORBIDDEN.search("open(p, 'r')")
