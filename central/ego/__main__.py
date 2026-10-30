"""Start Ego: `uv run python -m ego --config config.example.toml`. Says in Spanish why it cannot start."""

from __future__ import annotations

import argparse
import io
import sqlite3
import sys
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import NoReturn

from ego.brain import SyncReport, brain_branch, sync_repo
from ego.config import Config, ConfigError, load_config
from ego.db import DatabaseError, open_db, search
from ego.github import GitHubClient, GitHubError, Transport, urllib_transport
from ego.injection import Finding
from ego.projects import read_projects
from ego.report import render_report
from ego.secrets import SecretMissingError, load_secret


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
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--leer", action="store_true", help="hace una lectura de GitHub y muestra el informe")
    action.add_argument("--buscar", metavar="PALABRAS", help="busca en la memoria de Ego, sin internet")
    return parser


def main(argv: Sequence[str] | None = None, transport: Transport | None = None) -> int:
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
    if args.buscar is not None:
        return _search(config.db_path, args.buscar)
    if args.leer:
        return _read(config, transport or urllib_transport)
    print(f"Ego listo: {len(config.repos)} proyectos, memoria en {config.db_path}.")
    return 0


def _search(db_path: Path, words: str) -> int:
    conn = open_db(db_path)
    try:
        hits = search(conn, words)
    finally:
        conn.close()
    if not hits:
        print("No encontré nada con esas palabras.")
    for hit in hits:
        snippet = " ".join(hit.snippet.split())
        print(f"{hit.path}\n    {snippet}")
    return 0


def _new_findings(conn: sqlite3.Connection, since: datetime) -> list[Finding]:
    rows = conn.execute(
        "SELECT path, line, phrase FROM findings WHERE found_at >= ? ORDER BY source, path, line",
        (since.isoformat(),),
    )
    return [Finding(path, line, phrase) for path, line, phrase in rows]


def _older_findings(conn: sqlite3.Connection, before: datetime) -> int:
    row = conn.execute(
        "SELECT COUNT(*) FROM findings WHERE alerted_at IS NULL AND found_at < ?", (before.isoformat(),)
    ).fetchone()
    return int(row[0])


def _read(config: Config, transport: Transport) -> int:
    try:
        token = load_secret("github_token")
    except SecretMissingError:
        print(
            "Falta la llave de GitHub. En la terminal de tu PC escribe esto, pega la llave "
            "(no se ve al pegarla) y pulsa Enter:\n"
            "    read -rs EGO_GITHUB_TOKEN && export EGO_GITHUB_TOKEN\n"
            "Luego vuelve a ejecutar la lectura.",
            file=sys.stderr,
        )
        return 2
    now = datetime.now(UTC)
    exclusions = config.test_mode_exclusions if config.test_mode else ()
    client = GitHubClient(token, transport)
    conn = open_db(config.db_path)
    try:
        notes: list[str] = []
        try:
            branch = brain_branch(client, config.brain)
            reports: list[SyncReport] = [
                sync_repo(client, conn, "cerebro", config.brain.repo, branch, exclusions, now)
            ]
            projects = read_projects(client, conn, config, now)
        except GitHubError as error:
            print(f"No pude leer el cerebro en GitHub: {error}", file=sys.stderr)
            return 2
        try:
            reports.append(
                sync_repo(client, conn, "historial", config.brain.history_repo, "main", exclusions, now)
            )
        except GitHubError as error:
            notes.append(f"No pude leer aloio-historial: {error}")
        findings = _new_findings(conn, now)
        older = _older_findings(conn, now)
    finally:
        conn.close()
    print(
        render_report(
            reports,
            projects,
            findings,
            brain_branch=branch,
            notes=notes,
            older_findings=older,
            now=now,
            tz=config.tz,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
