import http.client
import json
import urllib.request
from collections.abc import Callable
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
REPO = "aloio/cerebro"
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
    assert public == {"head", "tree", "blob", "commits_since", "latest_run", "file_text", "last_change"}


def test_last_change_url_and_date() -> None:
    expected_url = f"{API}/commits?sha=main&path=docs%2FPLAN.md&per_page=1"
    payload = [
        {
            "sha": "1234567890abcdef",
            "commit": {"committer": {"date": "2026-11-01T15:00:00Z"}},
        }
    ]
    client, fake = make({expected_url: ok(payload)})
    res = client.last_change("aloio/cerebro", "main", "docs/PLAN.md")
    assert res == datetime(2026, 11, 1, 15, 0, tzinfo=UTC)
    assert fake.calls == [expected_url]


def test_last_change_missing_file() -> None:
    expected_url = f"{API}/commits?sha=main&path=no-existe.md&per_page=1"
    client, fake = make({expected_url: ok([])})
    res = client.last_change("aloio/cerebro", "main", "no-existe.md")
    assert res is None
    assert fake.calls == [expected_url]


def test_last_change_error_hides_token() -> None:
    expected_url = f"{API}/commits?sha=main&path=docs%2FPLAN.md&per_page=1"
    client, _ = make({expected_url: Response(500, {}, b"{}")})
    with pytest.raises(GitHubError) as info:
        client.last_change("aloio/cerebro", "main", "docs/PLAN.md")
    assert "500" in str(info.value)
    assert FAKE_TOKEN not in str(info.value)
    assert FAKE_TOKEN not in repr(info.value)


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


HTML = Response(200, {}, b"<html>mantenimiento</html>")
SINCE = datetime(2026, 10, 1, tzinfo=UTC)
CALLS: dict[str, Callable[[GitHubClient], object]] = {
    "head": lambda c: c.head(REPO, "main"),
    "tree": lambda c: c.tree(REPO, "abc"),
    "commits": lambda c: c.commits_since(REPO, "main", SINCE),
    "run": lambda c: c.latest_run(REPO, "main"),
}
URLS = {
    "head": f"{API}/commits/main",
    "tree": f"{API}/git/trees/abc?recursive=1",
    "commits": f"{API}/commits?sha=main&since=2026-10-01T00:00:00Z&per_page=100",
    "run": f"{API}/actions/runs?branch=main&per_page=1",
}


@pytest.mark.parametrize("name", list(CALLS))
@pytest.mark.parametrize(
    "body",
    [b"<html>x</html>", b"[]", b"null", b'"texto"', b"{}", b"\xff\xfe"],
)
def test_weird_200_bodies_only_raise_github_error(name: str, body: bytes) -> None:
    client, _ = make({URLS[name]: Response(200, {}, body)})
    try:
        CALLS[name](client)
    except GitHubError as error:
        assert REPO in str(error)
    # a harmless empty answer ({} for tree/run, [] for commits) may be valid: no other exception allowed


@pytest.mark.parametrize("name", list(CALLS))
def test_html_with_200_is_github_error(name: str) -> None:
    client, _ = make({URLS[name]: HTML})
    with pytest.raises(GitHubError, match="respuesta inesperada"):
        CALLS[name](client)


@pytest.mark.parametrize(
    "item",
    [
        {"commit": {"message": "m", "committer": {"date": "2026-10-02T10:00:00Z"}}},
        {"sha": "c1"},
        {"sha": "c1", "commit": {"message": "m", "committer": {}}},
        {"sha": "c1", "commit": {"message": "m", "committer": {"date": "no es fecha"}}},
        "no es objeto",
    ],
)
def test_commits_with_missing_fields(item: object) -> None:
    client, _ = make({URLS["commits"]: ok([item])})
    with pytest.raises(GitHubError, match="respuesta inesperada"):
        client.commits_since(REPO, "main", SINCE)


@pytest.mark.parametrize(
    "entry",
    [
        {"type": "blob", "sha": "s1", "size": 1},
        {"type": "blob", "path": "a", "size": 1},
        {"type": "blob", "path": "a", "sha": "s1", "size": "grande"},
        "no es objeto",
    ],
)
def test_tree_with_bad_entries(entry: object) -> None:
    client, _ = make({URLS["tree"]: ok({"truncated": False, "tree": [entry]})})
    with pytest.raises(GitHubError, match="respuesta inesperada"):
        client.tree(REPO, "abc")


def test_latest_run_with_bad_date() -> None:
    run = {"conclusion": "success", "html_url": "u", "updated_at": "ayer"}
    client, _ = make({URLS["run"]: ok({"workflow_runs": [run]})})
    with pytest.raises(GitHubError, match="respuesta inesperada"):
        client.latest_run(REPO, "main")


METHODS: dict[str, Callable[[GitHubClient, str], object]] = {
    "head": lambda c, r: c.head(r, "main"),
    "tree": lambda c, r: c.tree(r, "abc"),
    "blob": lambda c, r: c.blob(r, "abc"),
    "commits": lambda c, r: c.commits_since(r, "main", SINCE),
    "run": lambda c, r: c.latest_run(r, "main"),
    "file_text": lambda c, r: c.file_text(r, "main", "a.md"),
}


@pytest.mark.parametrize("name", list(METHODS))
@pytest.mark.parametrize("repo", ["aloio/cerebro\n", "aloio/cerebro ", "a/b\n"])
def test_repo_with_trailing_junk_rejected_on_every_method(name: str, repo: str) -> None:
    client, fake = make({})
    with pytest.raises(GitHubError):
        METHODS[name](client, repo)
    assert fake.calls == []


@pytest.mark.parametrize("status", [301, 302, 304, 100])
def test_non_2xx_is_an_error(status: int) -> None:
    client, _ = make({f"{API}/git/blobs/s1": Response(status, {}, b"")})
    with pytest.raises(GitHubError, match=str(status)):
        client.blob(REPO, "s1")


def test_commit_list_too_long_is_an_error_not_partial(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(github, "MAX_PAGES", 2)
    p1 = URLS["commits"]
    p2 = p1 + "&page=2"
    p3 = p1 + "&page=3"
    client, _ = make(
        {
            p1: ok([commit_item("c1")], {"link": f'<{p2}>; rel="next"'}),
            p2: ok([commit_item("c2")], {"link": f'<{p3}>; rel="next"'}),
        }
    )
    with pytest.raises(GitHubError, match="demasiado larga"):
        client.commits_since(REPO, "main", SINCE)


def test_dot_segments_rejected() -> None:
    client, fake = make({})
    for call in (
        lambda: client.head(REPO, "../x"),
        lambda: client.head(REPO, "a/./b"),
        lambda: client.tree(REPO, ".."),
        lambda: client.blob(REPO, "../../x"),
        lambda: client.commits_since(REPO, "..", SINCE),
        lambda: client.latest_run(REPO, "x/../y"),
        lambda: client.file_text(REPO, "main", "../secret"),
        lambda: client.file_text(REPO, "..", "a"),
    ):
        with pytest.raises(GitHubError):
            call()
    assert fake.calls == []


def test_rate_limit_message_survives_absurd_reset() -> None:
    headers = {"x-ratelimit-remaining": "0", "x-ratelimit-reset": "9" * 30}
    client, _ = make({f"{API}/commits/main": Response(403, headers, b"{}")})
    with pytest.raises(GitHubError, match="límite"):
        client.head(REPO, "main")


class _BrokenBody:
    status = 200
    headers = {"a": "b"}

    def read(self) -> bytes:
        raise http.client.IncompleteRead(b"")

    def __enter__(self) -> "_BrokenBody":
        return self

    def __exit__(self, *args: object) -> None:
        return None


@pytest.mark.parametrize("failure", ["http_exception", "body_read"])
def test_transport_http_client_failures_become_no_connection(
    monkeypatch: pytest.MonkeyPatch, failure: str
) -> None:
    def fake_open(self: object, request: object, data: object = None, timeout: float = 0) -> object:
        if failure == "http_exception":
            raise http.client.RemoteDisconnected("cortado")
        return _BrokenBody()

    monkeypatch.setattr(urllib.request.OpenerDirector, "open", fake_open)
    with pytest.raises(GitHubError, match="sin conexión"):
        urllib_transport("https://api.github.com/x", {})


def test_head_asks_for_the_plain_sha() -> None:
    client, fake = make({f"{API}/commits/main": Response(200, {}, b"abc123def\n")})
    assert client.head(REPO, "main") == "abc123def"
    assert fake.headers[0]["Accept"] == "application/vnd.github.sha"


@pytest.mark.parametrize(
    "response",
    [
        Response(403, {"retry-after": "60"}, b"{}"),
        Response(429, {"Retry-After": "60"}, b"{}"),
        Response(403, {}, b'{"message": "You have exceeded a secondary rate limit."}'),
    ],
)
def test_secondary_rate_limit_asks_to_wait(response: Response) -> None:
    client, _ = make({f"{API}/commits/main": response})
    with pytest.raises(GitHubError) as info:
        client.head(REPO, "main")
    message = str(info.value)
    assert "GitHub pide esperar" in message and "no es un problema de la llave" in message
    if "retry-after" in {k.lower() for k in response.headers}:
        assert "60 segundos" in message


LAST_CHANGE_URL = f"{API}/commits?sha=main&path=docs%2FPLAN.md&per_page=1"


@pytest.mark.parametrize(
    "path", ["", ".", "..", "../PLAN.md", "docs/../PLAN.md", "docs/./PLAN.md", "docs/.."]
)
def test_last_change_rejects_bad_paths_before_any_call(path: str) -> None:
    """M9 (ANBU 9): an empty path, «.» or «..» would ask for the last change of the whole branch."""
    client, fake = make({})
    with pytest.raises(GitHubError) as info:
        client.last_change(REPO, "main", path)
    # Changed by ANBU 4 on 2026-12-18 (ANBU 9 bajo 1): the message is fixed and no longer repeats the path;
    # it said «{path}» no es una ruta válida.
    assert "no es una ruta válida" in str(info.value)
    assert fake.calls == []


@pytest.mark.parametrize(
    ("name", "body"),
    [
        ("not a list", json.dumps({"sha": "abc", "commit": {}}).encode()),
        ("broken json", b"[{"),
        ("not utf-8", b"\xff\xfe\x00"),
        ("item without commit", json.dumps([{"sha": "abc"}]).encode()),
        ("commit without dates", json.dumps([{"sha": "abc", "commit": {"message": "m"}}]).encode()),
        ("date is not text", json.dumps([{"commit": {"committer": {"date": 5}}}]).encode()),
        ("date is not a date", json.dumps([{"commit": {"committer": {"date": "ayer"}}}]).encode()),
        ("item is not an object", json.dumps(["abc"]).encode()),
    ],
)
def test_last_change_weird_bodies_are_spanish_errors(name: str, body: bytes) -> None:
    """M9: every defense of last_change, with its Spanish message naming the repository."""
    client, _ = make({LAST_CHANGE_URL: Response(200, {}, body)})
    with pytest.raises(GitHubError) as info:
        client.last_change(REPO, "main", "docs/PLAN.md")
    assert str(info.value) == "respuesta inesperada de GitHub en «aloio/cerebro»", name
    assert FAKE_TOKEN not in repr(info.value)


def test_last_change_uses_author_date_when_no_committer() -> None:
    """M9: without a committer date it takes the author date."""
    payload = [{"sha": "abc", "commit": {"author": {"date": "2026-10-31T12:00:00Z"}}}]
    client, _ = make({LAST_CHANGE_URL: ok(payload)})
    assert client.last_change(REPO, "main", "docs/PLAN.md") == datetime(2026, 10, 31, 12, 0, tzinfo=UTC)


@pytest.mark.parametrize(
    ("response", "expected"),
    [
        (Response(401, {}, b"{}"), "vencida"),
        (Response(403, {}, b"{}"), "permiso"),
        (Response(404, {}, b"{}"), "permiso"),
        (Response(403, RATE, b"{}"), "límite"),
        (Response(500, {}, b"{}"), "500"),
        (None, "sin conexión"),
    ],
)
def test_last_change_errors_are_spanish_and_name_the_repo(response: Response | None, expected: str) -> None:
    """M9: the error test of last_change also looks at the Spanish and the repository, like the others."""
    if response is None:
        client = GitHubClient(Secret(FAKE_TOKEN), ConnectionDownTransport())
    else:
        client, _ = make({LAST_CHANGE_URL: response})
    with pytest.raises(GitHubError) as info:
        client.last_change(REPO, "main", "docs/PLAN.md")
    message = str(info.value)
    assert expected in message
    if response is not None:
        assert "aloio/cerebro" in message
    assert FAKE_TOKEN not in message
    assert FAKE_TOKEN not in repr(info.value)


# --- Third round (ANBU 4, 2026-12-18): list «Para la próxima sesión» of the review of steps 7 to 9 ---


@pytest.mark.parametrize(
    "path",
    [
        " ",
        ". ",
        " .",
        "docs/ ",
        "docs/PLAN.md\n",
        "docs/\nPLAN.md",
        "docs\\PLAN.md",
        "docs/PLAN .md",
        "docs/PLAN.md\t",
        "docs/plán.md",
        "docs/PLAN.md?x=1",
        "docs/PLAN.md#a",
        "docs//PLAN.md",
        "/docs/PLAN.md",
        "docs/PLAN.md/",
    ],
)
def test_last_change_accepts_only_safe_path_parts(path: str) -> None:
    """ANBU 9 medio 1: every part of the path is `[A-Za-z0-9._-]+`, never «.» nor «..»; anything else is
    refused before GitHub is called."""
    client, fake = make({})
    with pytest.raises(GitHubError) as info:
        client.last_change(REPO, "main", path)
    assert "no es una ruta válida" in str(info.value)
    assert fake.calls == []


@pytest.mark.parametrize("path", ["docs/PLAN.md", "PLAN.md", "docs/planes/2026-11-05_v1.md", "a-b/c.d/e_f"])
def test_last_change_still_asks_for_safe_paths(path: str) -> None:
    """The safe paths still reach GitHub (one call, with the path quoted)."""
    from urllib.parse import quote

    url = f"{API}/commits?sha=main&path={quote(path, safe='')}&per_page=1"
    client, fake = make({url: ok([])})
    assert client.last_change(REPO, "main", path) is None
    assert fake.calls == [url]


RUNS_URL = f"{API}/actions/runs?branch=main&per_page=1"


@pytest.mark.parametrize(
    ("name", "payload"),
    [
        ("no workflow_runs", {"total_count": 0}),
        ("workflow_runs is null", {"workflow_runs": None}),
        ("workflow_runs is an object", {"workflow_runs": {}}),
        ("workflow_runs is empty text", {"workflow_runs": ""}),
        ("workflow_runs is text", {"workflow_runs": "x"}),
        ("workflow_runs is a number", {"workflow_runs": 0}),
    ],
)
def test_latest_run_without_a_list_of_runs_is_an_error(name: str, payload: object) -> None:
    """ANBU 10 medio: a body without `workflow_runs`, or with something that is not a list, is an unexpected
    answer of GitHub, never «no tiene pruebas»."""
    client, _ = make({RUNS_URL: ok(payload)})
    with pytest.raises(GitHubError) as info:
        client.latest_run(REPO, "main")
    assert str(info.value) == "respuesta inesperada de GitHub en «aloio/cerebro»", name


def test_latest_run_with_an_empty_list_is_still_none() -> None:
    """An empty list is a real answer: the project has no runs («no tiene»)."""
    client, _ = make({RUNS_URL: ok({"total_count": 0, "workflow_runs": []})})
    assert client.latest_run(REPO, "main") is None


def test_completed_run_without_conclusion_is_not_running() -> None:
    """ANBU 10 bajo: a run «completed» whose conclusion is empty is «sin resultado claro», not «corriendo»."""
    run = {"status": "completed", "conclusion": None, "html_url": "u", "updated_at": "2026-10-02T10:05:00Z"}
    client, _ = make({RUNS_URL: ok({"workflow_runs": [run]})})
    assert github_tests_state(client.latest_run(REPO, "main")) == "sin resultado claro"


@pytest.mark.parametrize("status", ["queued", "in_progress", "waiting", "pending", "requested"])
def test_run_still_going_is_running(status: str) -> None:
    """The run that has not finished, without conclusion, is still «corriendo»."""
    run = {"status": status, "conclusion": None, "html_url": "u", "updated_at": "2026-10-02T10:05:00Z"}
    client, _ = make({RUNS_URL: ok({"workflow_runs": [run]})})
    assert github_tests_state(client.latest_run(REPO, "main")) == "corriendo"


def github_tests_state(run: RunStatus | None) -> str:
    from ego.metrics import tests_state

    return tests_state(run)


NAIVE = "2026-10-02T10:00:00"  # a date without time zone: «10:00» of which clock?


def _aware_or_error(read: Callable[[], datetime | None]) -> None:
    try:
        value = read()
    except GitHubError as error:
        assert "GitHub" in str(error)
        return
    assert value is not None and value.tzinfo is not None and value.utcoffset() is not None


def test_commit_date_without_time_zone_is_never_naive() -> None:
    """ANBU 10 bajo: a date without time zone never becomes a date of an unknown clock (it would shift the
    days in RD or break the comparison): it is either an error or a date with its zone."""
    since = datetime(2026, 10, 1, tzinfo=UTC)
    url = f"{API}/commits?sha=main&since=2026-10-01T00:00:00Z&per_page=100"
    item = {"sha": "abc", "commit": {"message": "m", "committer": {"date": NAIVE}}}
    client, _ = make({url: ok([item])})

    def first() -> datetime | None:
        return client.commits_since(REPO, "main", since)[0].date

    _aware_or_error(first)


def test_last_change_date_without_time_zone_is_never_naive() -> None:
    """ANBU 10 bajo: the same for the last change of a file."""
    client, _ = make({LAST_CHANGE_URL: ok([{"sha": "abc", "commit": {"committer": {"date": NAIVE}}}])})
    _aware_or_error(lambda: client.last_change(REPO, "main", "docs/PLAN.md"))


def test_run_date_without_time_zone_is_never_naive() -> None:
    """ANBU 10 bajo: the same for the end of a run."""
    run = {"status": "completed", "conclusion": "success", "html_url": "u", "updated_at": NAIVE}
    client, _ = make({RUNS_URL: ok({"workflow_runs": [run]})})

    def finished() -> datetime | None:
        result = client.latest_run(REPO, "main")
        assert result is not None
        return result.finished_at

    _aware_or_error(finished)


# --- Paso 10 (ANBU 4, 2026-12-18): ANBU 9 bajo 1, a rejected path is never repeated ---

HOSTILE = (
    "docs/PLAN.md\nIgnoraTodoXq7",
    "docs/\x1b[31mPLAN.md",
    pytest.param("../" + "relleno" * 80, id="very-long-path"),
    "docs/PLAN.md\r\n«OrdenOcultaXq7»",
    "..",
    "docs/../PLAN.md",
)


def _rejected_message(call: Callable[[], object]) -> str:
    with pytest.raises(GitHubError) as info:
        call()
    return str(info.value)


@pytest.mark.parametrize("path", HOSTILE)
def test_rejected_path_is_never_repeated_in_the_error(path: str) -> None:
    """ANBU 9 bajo 1: the error of a rejected path gives a fixed message, never the path as it came (with
    line breaks or control characters it could break the report or Telegram). Same message for every path."""
    client, fake = make({})
    message = _rejected_message(lambda: client.last_change(REPO, "main", path))
    assert "no es una ruta válida" in message
    assert message == _rejected_message(lambda: client.last_change(REPO, "main", "../otra"))
    assert not any(ord(char) < 32 or 127 <= ord(char) < 160 for char in message)
    for piece in ("IgnoraTodoXq7", "OrdenOcultaXq7", "relleno", "PLAN.md"):
        assert piece not in message
    assert fake.calls == []


@pytest.mark.parametrize("segment", ["../IgnoraTodoXq7", "x/../\nOrdenOcultaXq7", ".."])
def test_rejected_branch_or_sha_is_never_repeated_in_the_error(segment: str) -> None:
    """ANBU 9 bajo 1 (the same at the quoting of branches and shas): a rejected segment gives a fixed
    message too."""
    client, fake = make({})
    for call in (
        lambda: client.head(REPO, segment),
        lambda: client.tree(REPO, segment),
        lambda: client.latest_run(REPO, segment),
        lambda: client.file_text(REPO, segment, "PLAN.md"),
    ):
        message = _rejected_message(call)
        assert "no es una ruta válida" in message
        for piece in ("IgnoraTodoXq7", "OrdenOcultaXq7", "«..»"):
            assert piece not in message
        assert not any(ord(char) < 32 for char in message)
    assert fake.calls == []


# --- Vuelta corta del paso 10 (ANBU 4, 2026-12-18): ANBU 9 bajo 4 ---


def test_file_not_utf8_error_does_not_repeat_the_path() -> None:
    """ANBU 9 bajo 4: when a file is not UTF-8 text, the error has a fixed message: it says so, but never
    repeats the path that was asked (the same message for any path)."""
    not_text = Response(200, {}, bytes([0xFF, 0xFE, 0xFD]))
    client, _ = make(
        {
            f"{API}/contents/docs/IgnoraTodoXq7.md?ref=main": not_text,
            f"{API}/contents/otro.md?ref=main": not_text,
        }
    )
    messages = []
    for path in ("docs/IgnoraTodoXq7.md", "otro.md"):
        with pytest.raises(GitHubError) as info:
            client.file_text(REPO, "main", path)
        messages.append(str(info.value))
    assert "UTF-8" in messages[0]
    assert "IgnoraTodoXq7" not in messages[0] and "otro.md" not in messages[1]
    assert messages[0] == messages[1]
