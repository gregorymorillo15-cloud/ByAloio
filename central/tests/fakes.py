"""Test doubles: no test ever touches the network."""

from __future__ import annotations

import json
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
