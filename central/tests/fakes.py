"""Test doubles: no test ever touches the network."""

from __future__ import annotations

from collections.abc import Mapping

from ego.github import GitHubError, Response


class FakeTransport:
    """Answers from a table of full URLs; unknown URLs get a 404. Records every call."""

    def __init__(self, routes: dict[str, Response]) -> None:
        self.routes = routes
        self.calls: list[str] = []
        self.headers: list[Mapping[str, str]] = []

    def __call__(self, url: str, headers: Mapping[str, str]) -> Response:
        self.calls.append(url)
        self.headers.append(dict(headers))
        return self.routes.get(url, Response(404, {}, b'{"message": "Not Found"}'))


class ConnectionDownTransport:
    """Simulates no internet."""

    def __call__(self, url: str, headers: Mapping[str, str]) -> Response:
        raise GitHubError("sin conexión: no se pudo llegar a GitHub")
