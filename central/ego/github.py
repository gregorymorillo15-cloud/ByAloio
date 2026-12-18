"""Read-only GitHub client (spec §2.1). It only knows how to GET from https://api.github.com/."""

from __future__ import annotations

import http.client
import json
import re
import urllib.error
import urllib.request
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta, timezone
from typing import Any, cast
from urllib.parse import quote

from ego.secrets import Secret

API_BASE = "https://api.github.com/"
TIMEOUT_SECONDS = 30
MAX_PAGES = 50
DOMINICAN_TIME = timezone(timedelta(hours=-4))
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
SHA_ACCEPT = "application/vnd.github.sha"
SHA_RE = re.compile(r"[A-Za-z0-9]{1,64}")
NEXT_LINK_RE = re.compile(r'<([^>]+)>\s*;\s*rel="next"')
# Every part of a file path asked to GitHub: plain ASCII letters, figures, «.», «_» and «-» (ANBU 9 medio 1).
PATH_PART_RE = re.compile(r"[A-Za-z0-9._-]+", re.ASCII)
# A run «completed» without conclusion: finished, but with no clear result (ANBU 10 bajo).
NO_CONCLUSION = "sin conclusión"
# A rejected path, branch or sha is never repeated: it could carry line breaks or orders (ANBU 9 bajo 1).
INVALID_PATH = "la ruta pedida no es una ruta válida"
# Fixed too: the path asked is never repeated (ANBU 9 bajo 4).
NOT_UTF8 = "el archivo pedido no es texto en UTF-8"


class GitHubError(Exception):
    """Something went wrong talking to GitHub. The message is plain Spanish and never holds the key."""


@dataclass(frozen=True)
class Response:
    status: int
    headers: Mapping[str, str]
    body: bytes


Transport = Callable[[str, Mapping[str, str]], Response]


@dataclass(frozen=True)
class TreeFile:
    sha: str
    size: int


@dataclass(frozen=True)
class Tree:
    files: dict[str, TreeFile]
    truncated: bool


@dataclass(frozen=True)
class Commit:
    sha: str
    date: datetime
    message: str


@dataclass(frozen=True)
class RunStatus:
    conclusion: str | None
    url: str
    finished_at: datetime | None


class SameHostRedirect(urllib.request.HTTPRedirectHandler):
    """Never follow a redirect that leaves api.github.com."""

    def redirect_request(
        self,
        req: urllib.request.Request,
        fp: Any,
        code: int,
        msg: str,
        headers: Any,
        newurl: str,
    ) -> urllib.request.Request | None:
        if not newurl.startswith(API_BASE):
            raise GitHubError("GitHub quiso enviar la lectura a otro sitio y se bloqueó por seguridad")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def urllib_transport(url: str, headers: Mapping[str, str]) -> Response:
    if not url.startswith(API_BASE):
        raise GitHubError("solo se permite hablar con api.github.com")
    request = urllib.request.Request(url, headers=dict(headers), method="GET")  # noqa: S310 - host checked above
    opener = urllib.request.build_opener(SameHostRedirect)
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as reply:
            return Response(reply.status, _lower(reply.headers.items()), reply.read())
    except urllib.error.HTTPError as error:
        try:
            return Response(error.code, _lower(error.headers.items()), error.read())
        except (http.client.HTTPException, TimeoutError, OSError):
            raise GitHubError("sin conexión: se cortó la respuesta de GitHub") from None
    except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError):
        raise GitHubError("sin conexión: no se pudo llegar a GitHub") from None


def _lower(items: Any) -> dict[str, str]:
    return {str(k).lower(): str(v) for k, v in items}


def _parse_date(text: str) -> datetime:
    """A GitHub date with its time zone; a date without zone is an unexpected answer (ANBU 10 bajo)."""
    value = datetime.fromisoformat(text)
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("date without time zone")
    return value


def _is_safe_path(path: str) -> bool:
    """Whether every part of `path` is `[A-Za-z0-9._-]+` and none is «.» nor «..» (ANBU 9 medio 1)."""
    return all(PATH_PART_RE.fullmatch(part) and part not in (".", "..") for part in path.split("/"))


class GitHubClient:
    def __init__(self, token: Secret, transport: Transport = urllib_transport) -> None:
        self._token = token
        self._transport = transport

    # -- public, read-only -------------------------------------------------

    def head(self, repo: str, branch: str) -> str:
        body = self._get(repo, f"commits/{_q(branch)}", raw=False, accept=SHA_ACCEPT).body
        try:
            sha = body.decode("ascii").strip()
        except UnicodeDecodeError:
            raise _unexpected(repo) from None
        if not SHA_RE.fullmatch(sha):
            raise _unexpected(repo)
        return sha

    def tree(self, repo: str, sha: str) -> Tree:
        data = self._json(repo, f"git/trees/{_q(sha)}?recursive=1")
        try:
            files: dict[str, TreeFile] = {}
            for item in data.get("tree", []):
                if item.get("type") != "blob":
                    continue
                path, blob_sha = item["path"], item["sha"]
                if not isinstance(path, str) or not isinstance(blob_sha, str):
                    raise ValueError
                files[path] = TreeFile(blob_sha, int(item.get("size", 0)))
            return Tree(files=files, truncated=bool(data.get("truncated", False)))
        except (KeyError, TypeError, ValueError, AttributeError):
            raise _unexpected(repo) from None

    def blob(self, repo: str, sha: str) -> bytes:
        return self._get(repo, f"git/blobs/{_q(sha)}", raw=True).body

    def commits_since(self, repo: str, branch: str, since: datetime) -> list[Commit]:
        if since.tzinfo is None:
            since = since.replace(tzinfo=UTC)
        stamp = since.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        url: str | None = self._url(
            repo, f"commits?sha={_q(branch)}&since={quote(stamp, safe=':-')}&per_page=100"
        )
        commits: list[Commit] = []
        pages = 0
        while url is not None:
            if pages >= MAX_PAGES:
                raise GitHubError(f"la lista de cambios de «{repo}» es demasiado larga para leerla completa")
            pages += 1
            response = self._request(repo, url, raw=False)
            try:
                items = json.loads(response.body)
                if not isinstance(items, list):
                    raise ValueError
                for item in items:
                    info = item["commit"]
                    sha = item["sha"]
                    if not isinstance(sha, str):
                        raise ValueError
                    commits.append(
                        Commit(
                            sha=sha,
                            date=_parse_date(info["committer"]["date"]),
                            message=str(info["message"]).split("\n", 1)[0],
                        )
                    )
            except (KeyError, TypeError, ValueError, AttributeError):
                raise _unexpected(repo) from None
            match = NEXT_LINK_RE.search(_ci(response.headers, "link"))
            url = match.group(1) if match else None
            if url is not None and not url.startswith(API_BASE):
                raise GitHubError(f"GitHub devolvió una página fuera de api.github.com para «{repo}»")
        return commits

    def latest_run(self, repo: str, branch: str) -> RunStatus | None:
        data = self._json(repo, f"actions/runs?branch={_q(branch)}&per_page=1")
        try:
            runs = data.get("workflow_runs")
            if not isinstance(runs, list):
                # No list of runs is an unexpected answer, never «no tiene pruebas» (ANBU 10 medio).
                raise ValueError
            if not runs:
                return None
            run = runs[0]
            conclusion = run.get("conclusion")
            if conclusion is None and run.get("status") == "completed":
                conclusion = NO_CONCLUSION
            finished = (
                _parse_date(run["updated_at"]) if conclusion is not None and run.get("updated_at") else None
            )
            return RunStatus(
                None if conclusion is None else str(conclusion), str(run.get("html_url", "")), finished
            )
        except (KeyError, TypeError, ValueError, AttributeError, IndexError):
            raise _unexpected(repo) from None

    def file_text(self, repo: str, branch: str, path: str) -> str | None:
        """Text of a file, or None on a 404.

        A 404 also covers "the repository is not included in the token", so callers
        call head() first: it raises for that case instead of returning None.
        """
        try:
            response = self._get(repo, f"contents/{_q(path)}?ref={_q(branch)}", raw=True)
        except GitHubNotFound:
            return None
        try:
            return response.body.decode("utf-8")
        except UnicodeDecodeError:
            raise GitHubError(NOT_UTF8) from None

    def last_change(self, repo: str, branch: str, path: str) -> datetime | None:
        """Date of the latest commit touching `path` on `branch`, or None if none."""
        if not _is_safe_path(path):
            raise GitHubError(INVALID_PATH)
        url = self._url(repo, f"commits?sha={_q(branch)}&path={quote(path, safe='')}&per_page=1")
        response = self._request(repo, url, raw=False)
        try:
            items = json.loads(response.body)
            if not isinstance(items, list):
                raise ValueError
            if not items:
                return None
            info = items[0]["commit"]
            date_str = info.get("committer", {}).get("date") or info.get("author", {}).get("date")
            if not isinstance(date_str, str):
                raise ValueError
            return _parse_date(date_str)
        except (KeyError, TypeError, ValueError, AttributeError, IndexError):
            raise _unexpected(repo) from None

    # -- internals ---------------------------------------------------------

    def _url(self, repo: str, rest: str) -> str:
        if not REPO_RE.fullmatch(repo) or any(part in (".", "..") for part in repo.split("/")):
            raise GitHubError(f"«{repo}» no es un repositorio válido (debe ser dueño/nombre)")
        return f"{API_BASE}repos/{repo}/{rest}"

    def _json(self, repo: str, rest: str) -> dict[str, Any]:
        try:
            data = json.loads(self._get(repo, rest, raw=False).body)
        except (ValueError, UnicodeDecodeError):
            raise _unexpected(repo) from None
        if not isinstance(data, dict):
            raise _unexpected(repo)
        return cast("dict[str, Any]", data)

    def _get(self, repo: str, rest: str, raw: bool, accept: str | None = None) -> Response:
        return self._request(repo, self._url(repo, rest), raw, accept)

    def _request(self, repo: str, url: str, raw: bool, accept: str | None = None) -> Response:
        headers = {
            "Accept": accept or ("application/vnd.github.raw+json" if raw else "application/vnd.github+json"),
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "ego-aloio",
            "Authorization": f"Bearer {self._token.reveal()}",
        }
        try:
            response = self._transport(url, headers)
        except GitHubError as error:
            raise GitHubError(f"{error} (repositorio «{repo}»)") from None
        if 200 <= response.status < 300:
            return response
        raise self._error_for(repo, response)

    def _error_for(self, repo: str, response: Response) -> GitHubError:
        status = response.status
        headers = {k.lower(): v for k, v in response.headers.items()}
        if status in (403, 429) and headers.get("x-ratelimit-remaining") == "0":
            when = ""
            try:
                reset = datetime.fromtimestamp(int(headers["x-ratelimit-reset"]), DOMINICAN_TIME)
                when = f"; se libera a las {reset:%H:%M} (hora de RD)"
            except (KeyError, ValueError, OverflowError, OSError):
                pass
            return GitHubBlocked(f"se agotó el límite de pedidos a GitHub para «{repo}»{when}")
        if status in (403, 429) and (
            "retry-after" in headers
            or "secondary rate limit" in response.body.decode("utf-8", "replace").lower()
        ):
            try:
                wait = f"{int(headers['retry-after'])} segundos"
            except (KeyError, ValueError):
                wait = "un momento"
            return GitHubBlocked(
                f"GitHub pide esperar {wait} antes de seguir con «{repo}»; no es un problema de la llave"
            )
        if status == 401:
            return GitHubBlocked(f"GitHub rechazó la llave (vencida o mal copiada) al leer «{repo}»")
        if status == 404:
            return GitHubNotFound(
                f"GitHub no encontró «{repo}»: sin permiso o el repositorio no está incluido en la llave"
            )
        if status == 403:
            return GitHubError(
                f"la llave no tiene permiso para leer «{repo}» o el repositorio no está incluido en ella"
            )
        return GitHubError(f"GitHub respondió con el error {status} al leer «{repo}»")


class GitHubNotFound(GitHubError):
    """404: used internally so file_text can answer None for a missing file."""


def _q(segment: str) -> str:
    if any(part in (".", "..") for part in segment.split("/")):
        raise GitHubError(INVALID_PATH)
    return quote(segment, safe="/")


def _unexpected(repo: str) -> GitHubError:
    return GitHubError(f"respuesta inesperada de GitHub en «{repo}»")


def _ci(headers: Mapping[str, str], name: str) -> str:
    for key, value in headers.items():
        if key.lower() == name:
            return value
    return ""


class GitHubBlocked(GitHubError):
    """The key was rejected or GitHub asks to wait: never to be hidden behind a partial result."""
