"""The write lock: Ego only writes inside tablero/ (spec section 6, check 5)."""

from __future__ import annotations

from pathlib import Path

BOARD_DIR = "tablero"
# Device names Windows reserves in every folder, with or without an extension.
_RESERVED = frozenset(
    {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}
    | {f"{p}{n}" for p in ("COM", "LPT") for n in "0123456789¹²³"}
)
# Characters Windows refuses in a name: ':' (hidden stream), the rest so Linux refuses them too.
_FORBIDDEN_CHARS = frozenset(':?*<>|"') | {chr(c) for c in range(32)}


def _is_windows_trap(part: str) -> bool:
    """A forbidden character, a trailing dot or space (Windows drops it) or a reserved name."""
    if any(char in _FORBIDDEN_CHARS for char in part) or part.endswith((".", " ")):
        return True
    return part.split(".", 1)[0].rstrip(" ").upper() in _RESERVED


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
    # Checked on the text of each part, so Linux refuses exactly what Windows would mangle.
    if any(_is_windows_trap(part) for part in relative.split("/")):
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
