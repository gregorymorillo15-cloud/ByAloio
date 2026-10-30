"""Ego's keys: from the systemd-creds folder on the server (D-0108), or from env vars on the PC."""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path
from typing import NoReturn

SECRET_NAMES: tuple[str, ...] = ("telegram_bot_token", "github_token", "ai_api_key")


class SecretMissingError(Exception):
    """A key Ego needs is not available. The message names the key, never a value."""


class Secret:
    """Holds a key without ever printing it; reveal() is the only way to read it."""

    __slots__ = ("_value",)

    def __init__(self, value: str) -> None:
        self._value = value

    def reveal(self) -> str:
        return self._value

    def __repr__(self) -> str:
        return "Secret(****)"

    __str__ = __repr__

    def __reduce__(self) -> NoReturn:
        raise TypeError("una llave no se guarda ni se copia")

    def __copy__(self) -> NoReturn:
        raise TypeError("una llave no se guarda ni se copia")

    def __deepcopy__(self, memo: object) -> NoReturn:
        raise TypeError("una llave no se guarda ni se copia")


def load_secret(name: str, env: Mapping[str, str] | None = None) -> Secret:
    if name not in SECRET_NAMES:
        raise ValueError(f"Ego no usa una llave llamada «{name}»")
    env = os.environ if env is None else env
    folder = env.get("CREDENTIALS_DIRECTORY")
    if folder and (Path(folder) / name).is_file():
        try:
            value = (Path(folder) / name).read_text(encoding="utf-8").strip()
        except (OSError, UnicodeDecodeError):
            raise SecretMissingError(f"no se puede leer la llave «{name}» en la bóveda") from None
    else:
        value = env.get(f"EGO_{name.upper()}", "").strip()
    if not value:
        raise SecretMissingError(
            f"falta la llave «{name}»: en el servidor sale de la bóveda; en la PC, de EGO_{name.upper()}"
        )
    return Secret(value)
