"""Start Ego: `uv run python -m ego --config config.example.toml`. Says in Spanish why it cannot start."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from ego.config import ConfigError, load_config
from ego.db import DatabaseError, open_db


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ego", description="Ego, el central de ALOIO STUDIOS")
    parser.add_argument("--config", type=Path, required=True, help="archivo de configuración")
    args = parser.parse_args(argv)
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
