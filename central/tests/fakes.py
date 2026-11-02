"""Test doubles: no test ever touches the network."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path

from ego.github import API_BASE, GitHubError, Response


class FakeTransport:
    """Answers from a table of full URLs; unknown URLs get a 404. Records every call."""

    def __init__(self, routes: dict[str, Response]) -> None:
        self.routes = routes
        self.calls: list[str] = []
        self.headers: list[Mapping[str, str]] = []

    def __call__(self, url: str, headers: Mapping[str, str]) -> Response:
        self.calls.append(url)
        self.headers.append(dict(headers))
        response = self.routes.get(url, Response(404, {}, b'{"message": "Not Found"}'))
        if response.status == 200 and headers.get("Accept") == "application/vnd.github.sha":
            # GitHub answers the sha media type with the bare sha; routes may still be written as a commit.
            try:
                data = json.loads(response.body)
            except ValueError:
                return response
            if isinstance(data, dict) and isinstance(data.get("sha"), str):
                return Response(200, response.headers, data["sha"].encode())
        return response


class ConnectionDownTransport:
    """Simulates no internet."""

    def __call__(self, url: str, headers: Mapping[str, str]) -> Response:
        raise GitHubError("sin conexión: no se pudo llegar a GitHub")


def git_blob_sha(data: bytes) -> str:
    """The sha GitHub gives a file with this content (same content, same sha)."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data, usedforsecurity=False).hexdigest()


def routes_from_folder(
    folder: Path, repo: str, branch: str, head: str = "fixturehead"
) -> dict[str, Response]:
    """Answers that serve every file under `folder` as the branch `branch` of `repo` on GitHub.

    Paths are relative to `folder`, with `/`. Windows line endings (CRLF) become LF, as GitHub
    keeps them, so a Windows checkout gives the same text as Linux.
    """
    api = f"{API_BASE}repos/{repo}"
    files = {
        path.relative_to(folder).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
        for path in sorted(folder.rglob("*"))
        if path.is_file()
    }
    tree = [
        {"path": name, "type": "blob", "sha": git_blob_sha(body), "size": len(body)}
        for name, body in files.items()
    ]
    routes = {
        f"{api}/commits/{branch}": Response(200, {}, json.dumps({"sha": head}).encode()),
        f"{api}/git/trees/{head}?recursive=1": Response(
            200, {}, json.dumps({"truncated": False, "tree": tree}).encode()
        ),
    }
    for body in files.values():
        routes[f"{api}/git/blobs/{git_blob_sha(body)}"] = Response(200, {}, body)
    return routes
