"""State of each project: what estado-vivo says against what GitHub says (spec §2.9, D-0079)."""

from __future__ import annotations

import re
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Literal

from ego.brain import sync_repo
from ego.config import Config, Repo
from ego.db import get_document, save_document_with_findings
from ego.github import Commit, GitHubBlocked, GitHubClient, GitHubError, GitHubNotFound, RunStatus
from ego.injection import find_injections

DEFAULT_BRANCH = "main"
WINDOW_DAYS = 30
FALLBACK_FILES = ("CLAUDE.md", "PROYECTO.md", "PLAN.md")
# Marker stored as blob_sha for files read with file_text (no blob sha is known for them).
FILE_TEXT_MARKER = "file_text"
TEAM_PREFIX = "- **Agentes:**"

_BRANCH_RE = re.compile(r"^- \*\*Rama de trabajo:\*\*[ \t]*(\S+)", re.MULTILINE)
_SHA_RE = re.compile(r"^- \*\*Último cambio:\*\*[ \t]*([0-9a-fA-F]{7,40})(?![0-9a-zA-Z])", re.MULTILINE)
_TEAM_ITEM_RE = re.compile(r"^(.+?):\s*(APROBADO|DEVUELTO)(?:\s*\(\s*(\d+)\s+hallazgos?\s*\))?$")


@dataclass(frozen=True)
class TeamResult:
    agent: str
    result: Literal["APROBADO", "DEVUELTO"]
    findings: int


@dataclass(frozen=True)
class ProjectStatus:
    """What GitHub and estado-vivo say of one project.

    `tests_seen` is False when GitHub failed on the runs or on the whole project: its tests are «no se
    pudo ver», never «no tiene» (D-0185 point 2, ANBU 10 medio). It has no default value (ANBU 5 B2).
    """

    name: str
    repo: str
    has_method: bool
    branch: str
    live_sha: str | None
    github_sha: str
    stale: bool
    stale_since: datetime | None
    commits_30d: tuple[Commit, ...]
    tests: RunStatus | None
    team: tuple[TeamResult, ...]
    notes: tuple[str, ...]
    tests_seen: bool


def parse_team_line(text: str) -> tuple[TeamResult, ...]:
    """Results of the agents from the `- **Agentes:**` line; anything not understood gives ()."""
    return _parse_team(text)[0]


def _parse_team(text: str) -> tuple[tuple[TeamResult, ...], str | None]:
    """The results and, when the line exists but cannot be understood, a Spanish note."""
    line = next((ln.strip() for ln in text.splitlines() if ln.strip().startswith(TEAM_PREFIX)), None)
    if line is None:
        return (), None
    body = line[len(TEAM_PREFIX) :].strip()
    if body.lower() == "ninguno":
        return (), None
    results: list[TeamResult] = []
    for item in body.split(";"):
        match = _TEAM_ITEM_RE.match(item.strip())
        if match is None:
            return (), "No se entendió la línea de «Agentes» del diario; se deja vacía."
        agent, result, count = match.groups()
        results.append(
            TeamResult(agent.strip(), "APROBADO" if result == "APROBADO" else "DEVUELTO", int(count or 0))
        )
    return tuple(results), None


def read_projects(
    client: GitHubClient, conn: sqlite3.Connection, config: Config, now: datetime
) -> list[ProjectStatus]:
    """One status per repository except the brain. Raises GitHubError only if estado-vivo cannot be read."""
    brain = config.brain
    exclusions = config.test_mode_exclusions if config.test_mode else ()
    sync_repo(client, conn, "vivo", brain.repo, brain.live_branch, exclusions, now)
    return [_read_one(client, conn, repo, now) for repo in config.repos if repo.github != brain.repo]


def _read_one(client: GitHubClient, conn: sqlite3.Connection, repo: Repo, now: datetime) -> ProjectStatus:
    folder = repo.github.split("/", 1)[1]
    notes: list[str] = []
    vivo = get_document(conn, "vivo", f"proyectos/{folder}/vivo.md")
    has_method = vivo is not None
    branch = DEFAULT_BRANCH
    live_sha: str | None = None
    if vivo is not None:
        live_sha, found_branch = _parse_vivo(vivo)
        if live_sha is None:
            notes.append(
                f"no se pudo leer el último cambio en vivo.md de «{repo.name}»; no se sabe si está al día."
            )
        if found_branch is None:
            notes.append(f"vivo.md de «{repo.name}» no dice la rama de trabajo; se usa «{DEFAULT_BRANCH}».")
        else:
            branch = found_branch
    team: tuple[TeamResult, ...] = ()
    diary = get_document(conn, "vivo", f"proyectos/{folder}/ultima-sesion.md")
    if diary is not None:
        team, team_note = _parse_team(diary)
        if team_note:
            notes.append(team_note)

    try:
        try:
            github_sha = client.head(repo.github, branch)
        except GitHubNotFound:
            if branch == DEFAULT_BRANCH:
                raise
            client.head(repo.github, DEFAULT_BRANCH)  # the repository itself is readable
            notes.append(
                f"la rama «{branch}» que indica vivo.md de «{repo.name}» no existe en GitHub "
                "(puede que ya se haya unido)"
            )
            return _unreadable(repo, has_method, branch, live_sha, team, notes)
        commits = tuple(client.commits_since(repo.github, branch, now - timedelta(days=WINDOW_DAYS)))
        tests, tests_seen = _latest_run(client, repo, branch, notes)
        if not has_method:
            notes.append(f"«{repo.name}» todavía no usa el método ALOIO: no se calcula semáforo.")
            notes.extend(_read_fallback(client, conn, repo, now))
    except GitHubError as error:
        notes.append(f"No se pudo leer «{repo.name}» en GitHub: {error}")
        return _unreadable(repo, has_method, branch, live_sha, team, notes)

    stale = False
    stale_since: datetime | None = None
    if has_method and live_sha is not None:
        stale = not github_sha.lower().startswith(live_sha.lower())
        if stale:
            stale_since = _stale_since(commits, live_sha)
            if stale_since is None:
                notes.append(
                    f"«{repo.name}» tiene cambios que el cerebro no tiene, pero no se sabe desde cuándo."
                )
    return ProjectStatus(
        repo.name,
        repo.github,
        has_method,
        branch,
        live_sha,
        github_sha,
        stale,
        stale_since,
        commits,
        tests,
        team,
        tuple(notes),
        tests_seen,
    )


def read_brain_status(client: GitHubClient, repo: Repo, branch: str, now: datetime) -> ProjectStatus:
    """The brain as one more own project (D-0158 precisión 6). Its plan and state are read from the copy
    of the brain (`cerebro`), synced in this same reading: it always has the method and is never stale.
    GitHub gives only its changes and its tests; if it cannot be read, those are FALTA, never 0. A rejected
    key or the limit reached (`GitHubBlocked`) is not a note: it stops the reading (D-0195 point 1)."""
    notes: list[str] = []
    try:
        github_sha = client.head(repo.github, branch)
        commits = tuple(client.commits_since(repo.github, branch, now - timedelta(days=WINDOW_DAYS)))
        tests, tests_seen = _latest_run(client, repo, branch, notes)
    except GitHubBlocked:
        raise  # a rejected key or the limit reached stops the reading (D-0195 point 1)
    except GitHubError as error:
        notes.append(f"No se pudo leer «{repo.name}» en GitHub: {error}")
        return _unreadable(repo, True, branch, None, (), notes)
    return ProjectStatus(
        repo.name,
        repo.github,
        True,
        branch,
        None,
        github_sha,
        False,
        None,
        commits,
        tests,
        (),
        tuple(notes),
        tests_seen,
    )


def _latest_run(
    client: GitHubClient, repo: Repo, branch: str, notes: list[str]
) -> tuple[RunStatus | None, bool]:
    """The latest run and whether it was seen.

    `GitHubBlocked` (key rejected, limit reached) is raised again so its own reason is never replaced by
    «no se pudieron ver». Who catches it outside decides: `_read_one` (phase 1) turns it into the note of a
    project that could not be read; `read_brain_status` lets it through and the reading stops.
    """
    try:
        return client.latest_run(repo.github, branch), True
    except GitHubBlocked:
        raise
    except GitHubError:
        notes.append(f"pruebas de GitHub: no se pudieron ver para «{repo.name}».")
        return None, False


def _unreadable(
    repo: Repo,
    has_method: bool,
    branch: str,
    live_sha: str | None,
    team: tuple[TeamResult, ...],
    notes: list[str],
) -> ProjectStatus:
    return ProjectStatus(
        repo.name,
        repo.github,
        has_method,
        branch,
        live_sha,
        "",
        False,
        None,
        (),
        None,
        team,
        tuple(notes),
        False,
    )


def _parse_vivo(text: str) -> tuple[str | None, str | None]:
    sha = _SHA_RE.search(text)
    branch = _BRANCH_RE.search(text)
    return (sha.group(1) if sha else None, branch.group(1) if branch else None)


def _stale_since(commits: tuple[Commit, ...], live_sha: str) -> datetime | None:
    """Date of the oldest commit newer than the live one (the list is newest first)."""
    unseen: list[Commit] = []
    for commit in commits:
        if commit.sha.lower().startswith(live_sha.lower()):
            break
        unseen.append(commit)
    return unseen[-1].date if unseen else None


def _read_fallback(client: GitHubClient, conn: sqlite3.Connection, repo: Repo, now: datetime) -> list[str]:
    """Save the first of CLAUDE.md, PROYECTO.md, PLAN.md that exists, as external data."""
    for path in FALLBACK_FILES:
        try:
            text = client.file_text(repo.github, DEFAULT_BRANCH, path)
        except GitHubError as error:
            return [f"No se pudo leer {path} de «{repo.name}»: {error}"]
        if text is not None:
            found = find_injections(path, text)
            save_document_with_findings(conn, repo.name, path, FILE_TEXT_MARKER, text, now.isoformat(), found)
            return []
    return [f"«{repo.name}» no tiene CLAUDE.md, PROYECTO.md ni PLAN.md que leer."]
