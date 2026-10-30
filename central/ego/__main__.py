"""Start Ego: `uv run python -m ego --config config.example.toml`. Says in Spanish why it cannot start."""

from __future__ import annotations

import argparse
import io
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import NoReturn

from ego.config import ConfigError, load_config
from ego.db import DatabaseError, open_db


class _SpanishFormatter(argparse.HelpFormatter):
    def add_usage(
        self, usage: str | None, actions: object, groups: object, prefix: str | None = None
    ) -> None:
        super().add_usage(usage, actions, groups, prefix or "uso: ")  # type: ignore[arg-type]


class _Parser(argparse.ArgumentParser):
    def error(self, message: str) -> NoReturn:
        self.exit(2, "Ego no arranca: falta --config con el archivo de configuración\n")


def _parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="ego",
        description="Ego, el central de ALOIO STUDIOS",
        formatter_class=_SpanishFormatter,
        add_help=False,
    )
    parser._optionals.title = "opciones"
    parser.add_argument("-h", "--help", action="help", help="muestra esta ayuda y termina")
    parser.add_argument("--config", type=Path, required=True, help="archivo de configuración")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    # On Windows a redirected output may be cp1252: never let a path with odd letters break the message.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(errors="backslashreplace")
    args = _parser().parse_args(argv)
    try:
        config = load_config(args.config)
        open_db(config.db_path).close()
    except (ConfigError, DatabaseError) as error:
        print(f"Ego no arranca:\n{error}", file=sys.stderr)
        return 2
    print(f"Ego listo: {len(config.repos)} proyectos, memoria en {config.db_path}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
