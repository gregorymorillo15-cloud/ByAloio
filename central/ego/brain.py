"""Reading the brain and aloio-historial: only what changed, only text, never as orders."""

from __future__ import annotations

import hashlib
import re
import sqlite3
from dataclasses import dataclass
from datetime import datetime

from ego.config import BrainSource
from ego.db import (
    delete_document,
    get_head,
    get_head_tag,
    save_document_with_findings,
    set_head,
    stored_shas,
)
from ego.github import GitHubClient, GitHubError, GitHubNotFound
from ego.injection import find_injections

TEXT_EXTENSIONS = (".md", ".txt", ".toml", ".json", ".csv", ".yml", ".yaml")
MAX_BYTES = 1_000_000  # 1 MB
_VALID_BRANCH = re.compile(r"[A-Za-z0-9._][A-Za-z0-9._/-]*")


@dataclass(frozen=True)
class SyncReport:
    source: str
    sha: str
    changed: bool
    read: int
    removed: int
    skipped: tuple[str, ...]
    findings: int
    truncated: bool


def brain_branch(client: GitHubClient, brain: BrainSource) -> str:
    """Branch of the brain that is current, named in a one-line file; `main` if missing or empty."""
    client.head(brain.repo, brain.live_branch)  # raises if the repository itself cannot be read
    text = client.file_text(brain.repo, brain.live_branch, brain.branch_file)
    lines = (text or "").strip().splitlines()
    name = lines[0].strip() if lines else ""
    if not name:
        return "main"
    if not _VALID_BRANCH.fullmatch(name) or ".." in name or "//" in name:
        raise GitHubError(f"el archivo {brain.branch_file} de {brain.repo} no trae un nombre de rama válido")
    if name != "main":
        try:
            client.head(brain.repo, name)
        except GitHubNotFound:
            raise GitHubError(
                f"la rama «{name}» que indica {brain.branch_file} no existe en GitHub "
                "(puede que ya se haya unido)"
            ) from None
    return name


def is_excluded(path: str, exclusions: tuple[str, ...]) -> bool:
    """A trailing `/` covers a whole folder; otherwise only that exact file."""
    for exclusion in exclusions:
        if exclusion.endswith("/"):
            if path.startswith(exclusion):
                return True
        elif path == exclusion:
            return True
    return False


def sync_repo(
    client: GitHubClient,
    conn: sqlite3.Connection,
    source: str,
    repo: str,
    branch: str,
    exclusions: tuple[str, ...],
    now: datetime,
) -> SyncReport:
    """Bring Ego's copy of a repository up to date.

    The new head is saved only when every download worked; a GitHubError is re-raised
    and the old head stays, so the next run tries again (documents already saved keep
    their fingerprint, so only what still differs is downloaded again).
    Skipped files are not stored, so a skipped file is looked at again on every run
    where the head changed; that is cheap because nothing is downloaded for most of them.
    """
    stamp = now.isoformat()
    sha = client.head(repo, branch)
    tag = _exclusions_tag(exclusions)
    if get_head(conn, repo, branch) == sha and get_head_tag(conn, repo, branch) == tag:
        return SyncReport(source, sha, False, 0, 0, (), 0, False)

    tree = client.tree(repo, sha)
    known = stored_shas(conn, source)
    skipped: list[str] = []
    wanted: set[str] = set()
    read = findings = 0

    for path, entry in tree.files.items():
        if is_excluded(path, exclusions):
            continue
        if not path.lower().endswith(TEXT_EXTENSIONS) or entry.size > MAX_BYTES:
            skipped.append(path)
            continue
        wanted.add(path)
        if known.get(path) == entry.sha:
            continue
        data = client.blob(repo, entry.sha)
        text = _decode(data)
        if text is None:
            wanted.discard(path)
            skipped.append(path)
            continue
        found = find_injections(path, text)
        save_document_with_findings(conn, source, path, entry.sha, text, stamp, found)
        findings += len(found)
        read += 1

    removed = 0
    for path in known:
        # With a cut-off list we only drop what we saw and rejected, never what we did not see.
        unseen = path not in tree.files
        if path in wanted or (tree.truncated and unseen):
            continue
        delete_document(conn, source, path)
        removed += 1

    set_head(conn, repo, branch, sha, stamp, tag)
    return SyncReport(source, sha, True, read, removed, tuple(skipped), findings, tree.truncated)


def _exclusions_tag(exclusions: tuple[str, ...]) -> str:
    """Short digest of what is left out, saved with the head so a change forces a new reading."""
    if not exclusions:
        return ""
    return hashlib.sha256("\n".join(sorted(exclusions)).encode()).hexdigest()[:12]


def _decode(data: bytes) -> str | None:
    if len(data) > MAX_BYTES:
        return None
    try:
        return data.decode("utf-8").removeprefix("\ufeff")
    except UnicodeDecodeError:
        return None
