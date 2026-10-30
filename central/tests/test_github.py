import json
import urllib.request
from datetime import UTC, datetime

import pytest

from ego import github
from ego.github import (
    Commit,
    GitHubClient,
    GitHubError,
    Response,
    RunStatus,
    Tree,
    TreeFile,
    urllib_transport,
)
from ego.secrets import Secret
from tests.fakes import ConnectionDownTransport, FakeTransport

API = "https://api.github.com/repos/aloio/cerebro"
FAKE_TOKEN = "gh" + "p_" + "Zz9" * 12


def ok(payload: object, headers: dict[str, str] | None = None) -> Response:
    return Response(200, headers or {}, json.dumps(payload).encode())


def make(routes: dict[str, Response]) -> tuple[GitHubClient, FakeTransport]:
    fake = FakeTransport(routes)
    return GitHubClient(Secret(FAKE_TOKEN), fake), fake


def commit_item(sha: str, message: str = "m") -> dict[str, object]:
    return {"sha": sha, "commit": {"message": message, "committer": {"date": "2026-10-02T10:00:00Z"}}}


def test_head() -> None:
    client, _ = make({f"{API}/commits/main": ok({"sha": "abc123"})})
    assert client.head("aloio/cerebro", "main") == "abc123"


def test_tree_keeps_only_files() -> None:
    payload = {
        "truncated": False,
        "tree": [
            {"path": "a.md", "type": "blob", "sha": "s1", "size": 10},
            {"path": "docs", "type": "tree", "sha": "s2"},
            {"path": "docs/b.md", "type": "blob", "sha": "s3", "size": 20},
        ],
    }
    client, _ = make({f"{API}/git/trees/abc?recursive=1": ok(payload)})
    assert client.tree("aloio/cerebro", "abc") == Tree(
        files={"a.md": TreeFile("s1", 10), "docs/b.md": TreeFile("s3", 20)}, truncated=False
    )


def test_tree_truncated_flag() -> None:
    client, _ = make({f"{API}/git/trees/abc?recursive=1": ok({"truncated": True, "tree": []})})
    assert client.tree("aloio/cerebro", "abc").truncated is True


def test_blob_returns_raw_bytes() -> None:
    client, fake = make({f"{API}/git/blobs/s1": Response(200, {}, b"hola \xc3\xa1")})
    assert client.blob("aloio/cerebro", "s1") == "hola á".encode()
    assert fake.headers[0]["Accept"] == "application/vnd.github.raw+json"


def test_commits_since() -> None:
    since = datetime(2026, 10, 1, 8, 30, tzinfo=UTC)
    url = f"{API}/commits?sha=main&since=2026-10-01T08:30:00Z&per_page=100"
    client, _ = make({url: ok([commit_item("c1", "primero\n\ndetalle")])})
    assert client.commits_since("aloio/cerebro", "main", since) == [
        Commit("c1", datetime(2026, 10, 2, 10, 0, tzinfo=UTC), "primero")
    ]


def test_commits_follow_pages() -> None:
    since = datetime(2026, 10, 1, tzinfo=UTC)
    page1 = f"{API}/commits?sha=main&since=2026-10-01T00:00:00Z&per_page=100"
    page2 = f"{API}/commits?sha=main&since=2026-10-01T00:00:00Z&per_page=100&page=2"
    client, fake = make(
        {
            page1: ok([commit_item("c1")], {"Link": f'<{page2}>; rel="next", <{page2}>; rel="last"'}),
            page2: ok([commit_item("c2")]),
        }
    )
    assert [c.sha for c in client.commits_since("aloio/cerebro", "main", since)] == ["c1", "c2"]
    assert fake.calls == [page1, page2]


def test_commits_refuse_next_page_on_other_host() -> None:
    since = datetime(2026, 10, 1, tzinfo=UTC)
    page1 = f"{API}/commits?sha=main&since=2026-10-01T00:00:00Z&per_page=100"
    client, fake = make({page1: ok([], {"link": '<https://otro.com/x>; rel="next"'})})
    with pytest.raises(GitHubError):
        client.commits_since("aloio/cerebro", "main", since)
    assert fake.calls == [page1]


def test_latest_run() -> None:
    run = {
        "conclusion": "success",
        "html_url": "https://github.com/x/y/runs/1",
        "updated_at": "2026-10-02T10:05:00Z",
    }
    client, _ = make({f"{API}/actions/runs?branch=main&per_page=1": ok({"workflow_runs": [run]})})
    assert client.latest_run("aloio/cerebro", "main") == RunStatus(
        "success", "https://github.com/x/y/runs/1", datetime(2026, 10, 2, 10, 5, tzinfo=UTC)
    )


def test_latest_run_none_and_running() -> None:
    url = f"{API}/actions/runs?branch=main&per_page=1"
    client, _ = make({url: ok({"workflow_runs": []})})
    assert client.latest_run("aloio/cerebro", "main") is None
    running = {"conclusion": None, "html_url": "u", "updated_at": "2026-10-02T10:05:00Z"}
    client, _ = make({url: ok({"workflow_runs": [running]})})
    assert client.latest_run("aloio/cerebro", "main") == RunStatus(None, "u", None)


def test_file_text_and_missing() -> None:
    client, _ = make({f"{API}/contents/docs/a%20b%C3%A1.md?ref=main": Response(200, {}, "texto ñ".encode())})
    assert client.file_text("aloio/cerebro", "main", "docs/a bá.md") == "texto ñ"
    assert client.file_text("aloio/cerebro", "main", "nada.md") is None


def test_branch_with_slash_and_spaces_is_quoted() -> None:
    client, fake = make({})
    with pytest.raises(GitHubError):
        client.head("aloio/cerebro", "feat/a b")
    assert fake.calls == [f"{API}/commits/feat/a%20b"]


@pytest.mark.parametrize("repo", ["solo", "a/b/c", "../x", "a/..", "a b/c", ""])
def test_invalid_repo_is_rejected_before_any_call(repo: str) -> None:
    client, fake = make({})
    with pytest.raises(GitHubError):
        client.head(repo, "main")
    assert fake.calls == []


def test_sends_token_only_in_header() -> None:
    client, fake = make({f"{API}/commits/main": ok({"sha": "x"})})
    client.head("aloio/cerebro", "main")
    assert fake.headers[0]["Authorization"] == f"Bearer {FAKE_TOKEN}"
    assert fake.headers[0]["X-GitHub-Api-Version"] == "2022-11-28"
    assert fake.headers[0]["User-Agent"] == "ego-aloio"
    assert "Accept" in fake.headers[0]
    assert all(FAKE_TOKEN not in url for url in fake.calls)


RATE = {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1793000000"}


@pytest.mark.parametrize(
    ("response", "expected"),
    [
        (Response(401, {}, b"{}"), "vencida"),
        (Response(403, {}, b"{}"), "permiso"),
        (Response(404, {}, b"{}"), "permiso"),
        (Response(403, RATE, b"{}"), "límite"),
        (Response(429, RATE, b"{}"), "límite"),
        (Response(500, {}, b"{}"), "500"),
        (None, "sin conexión"),
    ],
)
def test_errors_are_spanish_and_hide_token(response: Response | None, expected: str) -> None:
    if response is None:
        client = GitHubClient(Secret(FAKE_TOKEN), ConnectionDownTransport())
    else:
        client, _ = make({f"{API}/commits/main": response})
    with pytest.raises(GitHubError) as info:
        client.head("aloio/cerebro", "main")
    message = str(info.value)
    assert expected in message
    assert "aloio/cerebro" in message
    assert FAKE_TOKEN not in message
    assert FAKE_TOKEN not in repr(info.value)


def test_rate_limit_message_shows_dominican_time() -> None:
    # 1793000000 = 2026-10-26 07:33:20 UTC, which is 03:33 in RD (UTC-4)
    client, _ = make({f"{API}/commits/main": Response(403, RATE, b"{}")})
    with pytest.raises(GitHubError, match="03:33"):
        client.head("aloio/cerebro", "main")


def test_client_has_no_write_methods() -> None:
    public = {name for name in dir(GitHubClient) if not name.startswith("_")}
    assert public == {"head", "tree", "blob", "commits_since", "latest_run", "file_text"}


def test_transport_only_builds_get_requests(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[urllib.request.Request] = []

    def fake_open(
        self: object, request: urllib.request.Request, data: object = None, timeout: float = 0
    ) -> object:
        seen.append(request)
        raise OSError("stop")

    monkeypatch.setattr(urllib.request.OpenerDirector, "open", fake_open)
    with pytest.raises(GitHubError, match="sin conexión"):
        urllib_transport("https://api.github.com/x", {"Accept": "a"})
    assert [r.get_method() for r in seen] == ["GET"]
    assert seen[0].data is None
    assert github.TIMEOUT_SECONDS == 30


def test_refuses_other_hosts() -> None:
    for url in ("https://otro.com/x", "http://api.github.com/x", "https://api.github.com.evil.com/x"):
        with pytest.raises(GitHubError):
            urllib_transport(url, {})


def test_redirect_to_other_host_fails() -> None:
    handler = github.SameHostRedirect()
    request = urllib.request.Request("https://api.github.com/x")
    with pytest.raises(GitHubError):
        handler.redirect_request(request, None, 302, "Found", {}, "https://otro.com/y")
