"""The write lock: Ego only writes inside tablero/ (spec section 6, check 5)."""

from __future__ import annotations

from pathlib import Path

BOARD_DIR = "tablero"


class WriteForbiddenError(Exception):
    """Raised when a write would land outside tablero/."""

    def __init__(self, requested: str) -> None:
        super().__init__(
            f"Ego solo puede escribir dentro de la carpeta tablero/. No se escribió nada en: {requested!r}."
        )
        self.requested = requested


def write_board_file(root: Path, relative: str, text: str) -> Path:
    """Write ``text`` to ``root/tablero/<relative>``; refuse anything else before touching disk."""
    if not relative or "\\" in relative or "\x00" in relative:
        raise WriteForbiddenError(relative)
    requested = Path(relative)
    if requested.is_absolute() or requested.drive or requested.root:
        raise WriteForbiddenError(relative)
    board = root / BOARD_DIR
    if board.is_symlink() or (board.exists() and not board.is_dir()):
        raise WriteForbiddenError(relative)
    board_resolved = board.resolve()
    target = (board / requested).resolve()
    if not board_resolved.is_relative_to(root.resolve()):
        raise WriteForbiddenError(relative)
    if target == board_resolved or not target.is_relative_to(board_resolved):
        raise WriteForbiddenError(relative)
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError as error:
        raise WriteForbiddenError(relative) from error
    return target
