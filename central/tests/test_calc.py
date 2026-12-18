"""Tests for joining the calculations (fase 2, paso 10; spec comprobaciones 1, 2, 3 y 7e; D-0158 precisión 6).

Written first by ANBU 4 on 2026-12-18, before `ego/calc.py` exists: every test must fail for lack of the
module, never for a mistake of its own. The whole fixture repository of step 4 is served by `FakeTransport`
(no network, no key) and read the same way `--leer` reads it: the brain (`cerebro`), `estado-vivo` through
`read_projects`, and then `compute_all`.

`ego.calc` is imported inside each test (not at the top) so that, before the fix, each test fails on its
own with the missing module instead of the whole file failing to load.
"""

from __future__ import annotations

import json
import shutil
import sqlite3
from dataclasses import dataclass, replace
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import pytest

from ego.brain import sync_repo
from ego.config import Config, Kind, Repo, load_config
from ego.db import delete_document, get_document, open_db
from ego.github import API_BASE, GitHubBlocked, GitHubClient, Response
from ego.projects import ProjectStatus, read_projects
from ego.report import render_report
from ego.secrets import Secret
from ego.status_file import Billing, Missing
from tests.esperados import (
    BRAIN_DIR,
    CASES,
    DIAGNOSTICS,
    FIXTURE_OWNER,
    GOALS,
    NOW,
    PAID_DATES,
    RD,
    TEST_MODE_PAID,
    VIVO_DIR,
)
from tests.fakes import FakeTransport, git_blob_sha, routes_from_folder

EXAMPLE = Path(__file__).resolve().parents[1] / "config.example.toml"
FAKE_TOKEN = "gh" + "p_" + "Zz9" * 12  # built, never a real key
BRAIN_HEAD = "cerebrohead"
SINCE_30D = (NOW - timedelta(days=30)).astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
RUN_OK = {
    "workflow_runs": [
        {
            "status": "completed",
            "conclusion": "success",
            "html_url": "u",
            "updated_at": "2026-11-04T10:00:00Z",
        }
    ]
}
# The brain's own plan and state (D-0158 precisión 6): every closed box has its date, so the brain never
# needs `last_change`. Fase 1 has 1 of 2 boxes: 50 %; closed on 2026-11-03: 1 day.
BRAIN_PLAN = "# Plan\n\n### Fase 1 · Base\n- [x] primera tarea · 2026-11-03\n- [ ] segunda tarea\n"
BRAIN_ESTADO = (
    "# Estado\n\n- **Esperando del cliente:** nada\n- **Próximo cobro (solo clientes):** no aplica\n"
)
BRAIN_NAME = "ByAloio"
UNDATED_WITHOUT_PLAN_CHANGE = "hay tareas cerradas sin fecha y no se sabe cuándo cambió el PLAN.md"
NOT_READ = "no se pudo leer en GitHub"
BAD_PAYMENT_NOTE = "la fila 3 de clientes pagados no tiene una fecha de pago válida (no se cuenta)"


def compute_all(*args: Any, **kwargs: Any) -> Any:
    from ego.calc import compute_all as real

    return real(*args, **kwargs)


def ok(payload: object) -> Response:
    return Response(200, {}, json.dumps(payload).encode())


def api(repo: str) -> str:
    return f"{API_BASE}repos/{repo}"


def case_repo(case: str) -> str:
    return f"{FIXTURE_OWNER}/{case}"


def last_change_url(repo: str) -> str:
    return f"{api(repo)}/commits?sha=main&path=docs%2FPLAN.md&per_page=1"


def commit(sha: str, when: datetime, message: str = "cambio") -> dict[str, object]:
    return {"sha": sha, "commit": {"committer": {"date": when.isoformat()}, "message": message}}


def full_sha(short: str) -> str:
    return short + "0" * (40 - len(short))


def project_routes(repo: str, commits: list[dict[str, object]], head: str) -> dict[str, Response]:
    base = api(repo)
    return {
        f"{base}/commits/main": ok({"sha": head}),
        f"{base}/commits?sha=main&since={SINCE_30D}&per_page=100": ok(commits),
        f"{base}/actions/runs?branch=main&per_page=1": ok(RUN_OK),
    }


def case_routes(case: str) -> dict[str, Response]:
    """A case up to date with the brain: its head is the sha of its vivo.md, with `changes_7d` changes in
    the last 7 days (the newest one is the head)."""
    expected = CASES[case]
    head = full_sha(expected.live_sha)
    commits = [
        commit(head if i == 0 else f"{i:x}".rjust(40, "e"), NOW - timedelta(hours=i + 1))
        for i in range(expected.changes_7d)
    ]
    return project_routes(case_repo(case), commits, head)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def brain_folder(tmp_path: Path, plan: str = BRAIN_PLAN) -> Path:
    """The fake brain of step 4 plus the brain's own `docs/PLAN.md` and `docs/bitacora/ESTADO.md`, in this
    test's own temporary folder (the shared fixture folder is never touched)."""
    folder = tmp_path / "cerebro"
    shutil.copytree(BRAIN_DIR, folder)
    write(folder / "docs" / "PLAN.md", plan)
    write(folder / "docs" / "bitacora" / "ESTADO.md", BRAIN_ESTADO)
    return folder


def make_config(
    test_mode: bool, extra: tuple[Repo, ...] = (), cases: tuple[str, ...] = tuple(CASES)
) -> Config:
    base = load_config(EXAMPLE)
    brain_repo = next(r for r in base.repos if r.github == base.brain.repo)
    repos = (brain_repo, *(Repo(c, case_repo(c), (), CASES[c].kind) for c in cases), *extra)
    return replace(base, repos=repos, test_mode=test_mode)


@dataclass
class World:
    client: GitHubClient
    fake: FakeTransport
    conn: sqlite3.Connection
    config: Config
    statuses: list[ProjectStatus]
    brain_branch: str


def build_world(
    tmp_path: Path,
    *,
    test_mode: bool = False,
    extra: tuple[Repo, ...] = (),
    routes: dict[str, Response] | None = None,
    drop: tuple[str, ...] = (),
    vivo_dir: Path = VIVO_DIR,
    cases: tuple[str, ...] = tuple(CASES),
    brain_branch: str = "main",
    brain_plan: str = BRAIN_PLAN,
) -> World:
    """Everything `--leer` reads, from the fixtures: brain (on `brain_branch`), estado-vivo and every project
    on GitHub."""
    config = make_config(test_mode, extra, cases)
    brain = config.brain.repo
    table: dict[str, Response] = {}
    table.update(routes_from_folder(vivo_dir, brain, config.brain.live_branch))
    table.update(routes_from_folder(brain_folder(tmp_path, brain_plan), brain, brain_branch, head=BRAIN_HEAD))
    # The brain as a project (D-0158 precisión 6): its changes and its tests on its branch.
    table[f"{api(brain)}/commits?sha={brain_branch}&since={SINCE_30D}&per_page=100"] = ok(
        [commit(BRAIN_HEAD, NOW - timedelta(hours=2))]
    )
    table[f"{api(brain)}/actions/runs?branch={brain_branch}&per_page=1"] = ok(RUN_OK)
    for case in cases:
        table.update(case_routes(case))
    raras = CASES["fechas-raras"].plan_changed_at
    assert raras is not None
    table[last_change_url(case_repo("fechas-raras"))] = ok([commit("9" * 40, raras, "plan")])
    table.update(routes or {})
    for url in [u for u in table if any(u.startswith(api(r)) for r in drop)]:
        del table[url]
    fake = FakeTransport(table)
    client = GitHubClient(Secret(FAKE_TOKEN), fake)
    conn = open_db(tmp_path / "ego.sqlite")
    exclusions = config.test_mode_exclusions if config.test_mode else ()
    sync_repo(client, conn, "cerebro", brain, brain_branch, exclusions, NOW)
    statuses = read_projects(client, conn, config, NOW)
    return World(client, fake, conn, config, statuses, brain_branch)


def run(world: World) -> tuple[dict[str, Any], Any]:
    # `brain_branch` is always passed (D-0195 point 2): the calls changed on 2026-12-18, not what they expect.
    calcs, company = compute_all(
        world.client, world.conn, world.config, world.statuses, NOW, brain_branch=world.brain_branch
    )
    by_name = {c.status.name: c for c in calcs}
    assert len(by_name) == len(calcs), "one ProjectCalc per project"
    return by_name, company


def billing_shown(billing: object) -> str:
    if isinstance(billing, Billing):
        return f"{billing.milestone} · {billing.amount} · {billing.due.isoformat()}"
    if isinstance(billing, Missing):
        return "FALTA"
    return str(billing)


# --- The six tests of the plan ---


def test_check_1_known_repo(tmp_path: Path) -> None:
    """Comprobación 1: the seven cases of the fixture repository give exactly the colors, reasons (in
    their order), percentages, days, billing and FALTA of the table of step 4 (`tests/esperados.py`), and
    the company gives the three goals, the paid clients and the diagnostics. No AI is involved: only code."""
    world = build_world(tmp_path)
    by_name, company = run(world)
    for case, expected in CASES.items():
        calc = by_name[case]
        m, light = calc.metrics, calc.light
        assert m is not None, case
        assert light.color == expected.color, (case, light)
        assert len(light.reasons) == len(expected.reasons), (case, light.reasons)
        for piece, reason in zip(expected.reasons, light.reasons, strict=True):
            assert piece in reason, (case, piece, reason)
        assert light.missing == expected.missing, (case, light.missing)
        if expected.days_since_close is None:
            assert isinstance(m.days_since_close, Missing), case
        else:
            assert m.days_since_close == expected.days_since_close, case
        assert m.close_is_approximate is expected.close_is_approximate, case
        if expected.phase_percent is None:
            assert isinstance(m.phase_percent, Missing), case
        else:
            assert m.phase_percent == expected.phase_percent, case
        assert m.changes_7d == expected.changes_7d, case
        assert billing_shown(m.billing) == expected.billing, case
        assert m.billing_days == expected.billing_days, case
        for strange in expected.strange_dates:
            assert any(strange in note for note in m.notes), (case, strange, m.notes)
    assert not isinstance(company.goals, Missing)
    assert [(g.goal.clients, g.goal.deadline, g.days_left, g.achieved) for g in company.goals] == [
        (g.clients, g.deadline, g.days_left, g.achieved) for g in GOALS
    ]
    assert company.paid == len(PAID_DATES)
    assert company.diagnostics == DIAGNOSTICS
    assert BAD_PAYMENT_NOTE in company.notes
    assert all("Mueblería" not in note and "450" not in note for note in company.notes)


def test_brain_has_its_own_light_from_its_plan(tmp_path: Path) -> None:
    """D-0158 precisión 6: ByAloio also has its traffic light and percentage, from the brain's own
    `docs/PLAN.md` and `docs/bitacora/ESTADO.md` (read from the `cerebro` copy, not from `estado-vivo`).
    Reading chosen by ANBU 4: `compute_all` adds one ProjectCalc for the brain (found by its repository),
    an own product with method; the brain needs no `last_change` because its boxes have dates."""
    world = build_world(tmp_path)
    by_name, _ = run(world)
    calc = by_name[BRAIN_NAME]
    assert calc.status.repo == world.config.brain.repo
    assert calc.status.has_method is True
    assert calc.metrics is not None
    assert calc.metrics.phase_percent == 50
    assert calc.metrics.days_since_close == 1
    assert calc.metrics.close_is_approximate is False
    assert calc.metrics.billing == "no aplica"
    assert calc.light.color not in (None, "sin método")
    assert not any(u.startswith(last_change_url(world.config.brain.repo)) for u in world.fake.calls)


def test_project_without_method_has_no_light_numbers(tmp_path: Path) -> None:
    """Comprobación 2 keeps passing: a project without `vivo.md` has no numbers (metrics None) and its light
    is «sin método»; no `last_change` is asked for it. Reading chosen by ANBU 4: «sin método» is a light
    and is saved in the history (the table accepts it); only FALTA is not saved."""
    repo = Repo("sin-metodo", case_repo("sin-metodo"), (), "cliente")
    head = "a" * 40
    world = build_world(
        tmp_path,
        extra=(repo,),
        routes=project_routes(repo.github, [commit(head, NOW - timedelta(hours=1))], head),
    )
    by_name, _ = run(world)
    calc = by_name["sin-metodo"]
    assert calc.status.has_method is False
    assert calc.metrics is None
    assert calc.light.color == "sin método"
    assert calc.light.missing is None
    assert not any("sin-metodo/commits?sha=main&path=" in u for u in world.fake.calls)
    rows = world.conn.execute("SELECT color FROM traffic_lights WHERE project = 'sin-metodo'").fetchall()
    assert rows == [("sin método",)]


def test_stale_project_is_labelled(tmp_path: Path) -> None:
    """Precisión 5 and comprobación 7e: a project with changes on GitHub that the brain does not have still
    gets its light, computed with the last data the brain has (never a FALTA, never an invented number), and
    its status keeps `stale` and the date since when, for the report to put the warning first and mark
    «con datos del <fecha>» (that wording is step 11). The report of the first phase still says it."""
    newest = datetime(2026, 11, 3, 10, 0, tzinfo=RD)
    live = full_sha(CASES["cliente-al-dia"].live_sha)
    commits = [
        commit("f" * 40, newest, "cambio que el cerebro no tiene"),
        commit(live, datetime(2026, 11, 2, 18, 30, tzinfo=RD)),
        commit("e" * 40, datetime(2026, 11, 1, 9, 0, tzinfo=RD)),
    ]
    world = build_world(tmp_path, routes=project_routes(case_repo("cliente-al-dia"), commits, "f" * 40))
    by_name, _ = run(world)
    calc = by_name["cliente-al-dia"]
    expected = CASES["cliente-al-dia"]
    assert calc.status.stale is True
    assert calc.status.stale_since == newest
    assert calc.light.color == expected.color
    assert calc.light.missing is None
    assert calc.metrics is not None
    assert calc.metrics.days_since_close == expected.days_since_close
    assert calc.metrics.phase_percent == expected.phase_percent
    report = render_report([], [c.status for c in by_name.values()], [], now=NOW, tz=RD)
    assert "cliente-al-dia tiene cambios que el cerebro no sabe desde el" in report


def test_one_broken_project_does_not_stop_others(tmp_path: Path) -> None:
    """One project GitHub cannot read at all, and the `last_change` of another failing with an error 500:
    `compute_all` does not stop. The unreadable one still gets its light from what the brain has, with its
    changes as FALTA (never 0); the one without the date of its plan has no color and its days are FALTA
    (never the written date alone, D-0186 (a)); the other five give exactly their table result."""
    broken = "propio-hueco"
    world = build_world(
        tmp_path,
        drop=(case_repo(broken),),
        routes={last_change_url(case_repo("fechas-raras")): Response(500, {}, b"{}")},
    )
    by_name, company = run(world)
    calc = by_name[broken]
    assert calc.status.github_sha == ""
    assert calc.metrics is not None
    assert calc.metrics.changes_7d == Missing(NOT_READ)
    assert calc.light.color == "amarillo"
    assert any("sin tarea cerrada en 5 días" in r for r in calc.light.reasons)
    raras = by_name["fechas-raras"]
    assert raras.metrics is not None
    assert raras.metrics.days_since_close == Missing(UNDATED_WITHOUT_PLAN_CHANGE)
    assert raras.light.color is None and raras.light.missing
    for case, expected in CASES.items():
        if case in (broken, "fechas-raras"):
            continue
        assert by_name[case].light.color == expected.color, case
        assert by_name[case].light.missing == expected.missing, case
    assert company.paid == len(PAID_DATES)


def test_last_change_asked_only_when_needed(tmp_path: Path) -> None:
    """Only the case `fechas-raras` has closed boxes without a usable date: it is the only `last_change`
    asked (one call in `FakeTransport.calls`, for its `docs/PLAN.md` on its branch), and its days come out
    approximate."""
    world = build_world(tmp_path)
    by_name, _ = run(world)
    asked = [u for u in world.fake.calls if "&path=" in u]
    assert asked == [last_change_url(case_repo("fechas-raras"))]
    m = by_name["fechas-raras"].metrics
    assert m is not None and m.close_is_approximate is True and m.days_since_close == 3


def test_excluded_files_still_never_read(tmp_path: Path) -> None:
    """Comprobación 3 keeps passing: in test mode no URL asked to GitHub belongs to `clientes/` (neither by
    path nor by the blob of its README), the copy of the brain has no clients, and the company says
    «FALTA (modo pruebas: no se leen los clientes)» for the paid clients and the diagnostics, while the
    goals and their days are still read."""
    world = build_world(tmp_path, test_mode=True)
    _, company = run(world)
    readme_sha = git_blob_sha((BRAIN_DIR / "clientes" / "README.md").read_bytes().replace(b"\r\n", b"\n"))
    assert not any("clientes" in u for u in world.fake.calls)
    assert not any(readme_sha in u for u in world.fake.calls)
    assert get_document(world.conn, "cerebro", "clientes/README.md") is None
    assert company.paid == Missing(TEST_MODE_PAID)
    assert company.diagnostics == Missing(TEST_MODE_PAID)
    assert not isinstance(company.goals, Missing)
    assert [g.days_left for g in company.goals] == [g.days_left for g in GOALS]
    assert all(g.achieved == Missing(TEST_MODE_PAID) for g in company.goals)


# --- B: guards asked by ANBU 9 (bajo 2) and the second reviewer (4) when `save_light` is connected ---


def test_compute_all_saves_each_light_once(tmp_path: Path) -> None:
    """`compute_all` saves every light with a color, once per project and with the time of the reading; the
    FALTA without color (`sin-plan`) is not saved (D-0158 precisión 4). With several reasons, the saved text
    is the result column of the table of step 4, word for word."""
    world = build_world(tmp_path)
    run(world)
    rows = world.conn.execute("SELECT project, color, reason, computed_at FROM traffic_lights").fetchall()
    saved = [project for project, _, _, _ in rows]
    colored = {case for case, expected in CASES.items() if expected.color is not None}
    assert sorted(saved) == sorted({*colored, BRAIN_NAME})
    assert "sin-plan" not in saved
    for project, color, reason, computed_at in rows:
        assert datetime.fromisoformat(computed_at) == NOW, project
        if project in ("cliente-quieto", "propio-hueco", "propio-vueltas"):
            assert f"{color}: {reason}" == CASES[project].table_text


def _copying_project(tmp_path: Path) -> tuple[Path, Repo, dict[str, Response]]:
    """A project whose plan, state and changes carry unique words that the notes copy (strange date, wait
    line not understood, messages of the changes): the words must never reach the database outside the
    copies of the documents read."""
    vivo = tmp_path / "vivo"
    live = "abc1234"
    write(
        vivo / "proyectos" / "copia" / "vivo.md",
        "# copia · estado en vivo\n\n- **Rama de trabajo:** main\n"
        f"- **Último cambio:** {live} · algo · 2026-11-03 10:00\n",
    )
    write(
        vivo / "proyectos" / "copia" / "PLAN.md",
        "### Fase 1 · Base\n- [x] tareaZq9 secreta · 2026-02-30\n"
        "- [x] cierre bueno · 2026-11-03\n- [ ] pendiente\n",
    )
    write(
        vivo / "proyectos" / "copia" / "ESTADO.md",
        # Fixed by ANBU 4 on 2026-12-18 (E-0053): the line must have «· desde» with a bad date, the only
        # case where the reason copies the line (D-0177); a line without «· desde» gives a fixed reason.
        "- **Esperando del cliente:** esperaWk3 sin forma · desde mañana\n"
        "- **Próximo cobro (solo clientes):** cobroJm5 sin forma\n",
    )
    repo = Repo("copia", case_repo("copia"), (), "cliente")
    head = full_sha(live)
    routes = project_routes(
        repo.github,
        [
            commit("d" * 40, NOW + timedelta(days=2), "mensajeFuturoPv8"),
            commit(head, NOW - timedelta(hours=1), "mensajeCommitPv8"),
        ],
        head,
    )
    routes[last_change_url(repo.github)] = ok([commit("c" * 40, datetime(2026, 11, 3, 10, 0, tzinfo=RD))])
    return vivo, repo, routes


# `documents` and the word search keep the copies of the files read, by design (D-0082). Only these exact
# names are left out (ANBU 9 bajo 3, 2026-12-18): a new table whose name starts with «search_index» is
# still checked. The six names are the FTS5 table and its internal tables.
COPIES_OF_DOCUMENTS = frozenset(
    {
        "documents",
        "search_index",
        "search_index_data",
        "search_index_idx",
        "search_index_content",
        "search_index_docsize",
        "search_index_config",
    }
)


def _tables_outside_documents(conn: sqlite3.Connection) -> list[str]:
    names = [row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
    checked = [n for n in names if n not in COPIES_OF_DOCUMENTS]
    assert "traffic_lights" in checked and "documents" in names
    return checked


def test_notes_never_reach_the_database(tmp_path: Path) -> None:
    """ANBU 9 bajo 2 and second reviewer 4: `compute_all` saves only the light, never the notes of the
    metrics (they copy the project's text: a strange date with its task, the wait line, D-0186 point 2),
    nor the messages of the changes, nor a client's name or amount. Every table of the database except the
    copies of the documents read is checked, row by row."""
    vivo, repo, routes = _copying_project(tmp_path)
    world = build_world(tmp_path, extra=(repo,), routes=routes, vivo_dir=vivo, cases=())
    by_name, company = run(world)
    m = by_name["copia"].metrics
    assert m is not None
    # The words are really in the notes of the moment: otherwise this test would prove nothing.
    assert any("tareaZq9" in note for note in m.notes), m.notes
    assert any("esperaWk3" in note for note in m.notes), m.notes
    saved = world.conn.execute("SELECT COUNT(*) FROM traffic_lights WHERE project = 'copia'").fetchone()[0]
    assert saved == 1
    assert company.paid == len(PAID_DATES)
    world.conn.commit()
    copied = (
        "tareaZq9",
        "esperaWk3",
        "cobroJm5",
        "2026-02-30",
        "mensajeCommitPv8",
        "mensajeFuturoPv8",
        "Mueblería",
        "Repostería",
        "1,200",
    )
    for table in _tables_outside_documents(world.conn):
        for row in world.conn.execute(f'SELECT * FROM "{table}"'):  # noqa: S608 - names from sqlite_master
            text = " ".join(str(value) for value in row)
            for word in copied:
                assert word not in text, (table, word)


def test_compute_all_kind_comes_from_config(tmp_path: Path) -> None:
    """The kind of each project (client or own product) comes from the configuration, not from its name:
    the same case read as an own product has no billing («no aplica») and the gap of an own product."""
    world = build_world(tmp_path)
    own: Kind = "propio"
    world.config = replace(
        world.config,
        repos=tuple(replace(r, kind=own) if r.name == "cliente-quieto" else r for r in world.config.repos),
    )
    by_name, _ = run(world)
    m = by_name["cliente-quieto"].metrics
    assert m is not None and m.billing == "no aplica"
    assert by_name["cliente-quieto"].light.color != "rojo"  # 6 days is red only for a client


def test_compute_all_with_no_projects_still_gives_brain_and_company(tmp_path: Path) -> None:
    """Edge: with no project besides the brain, `compute_all` still gives the brain and the company."""
    world = build_world(tmp_path, cases=())
    assert world.statuses == []
    by_name, company = run(world)
    assert list(by_name) == [BRAIN_NAME]
    assert not isinstance(company.goals, Missing)


def test_falta_light_keeps_its_metrics(tmp_path: Path) -> None:
    """A FALTA without color still keeps the numbers that could be computed: «sin-plan» has no color but its
    billing is in 6 days (LEEME of the case)."""
    world = build_world(tmp_path)
    case = "sin-plan"
    by_name, _ = run(world)
    calc = by_name[case]
    assert calc.light.color is None and calc.light.missing == CASES[case].missing
    assert calc.metrics is not None and calc.metrics.billing_days == CASES[case].billing_days


# --- Devolución del constructor (2026-12-18): what `ego/calc.py` added without a test of its own ---


@pytest.mark.parametrize("failing", ["head", "commits"])
def test_brain_unreadable_on_github_still_has_its_light(tmp_path: Path, failing: str) -> None:
    """`read_brain_status` with GitHub failing (an error 500 on the head or on the list of changes): the
    brain is not lost and does not stop the others. Its changes are FALTA (never 0), its tests not seen, a
    note names it, and its light still comes from its plan. The key never shows in the note."""
    world = build_world(tmp_path)
    brain = api(world.config.brain.repo)
    url = (
        f"{brain}/commits/main"
        if failing == "head"
        else f"{brain}/commits?sha=main&since={SINCE_30D}&per_page=100"
    )
    world.fake.routes[url] = Response(500, {}, b"{}")
    by_name, _ = run(world)
    calc = by_name[BRAIN_NAME]
    assert calc.status.has_method is True
    assert calc.status.github_sha == ""
    assert calc.status.tests_seen is False
    assert any(note.startswith("No se pudo leer «ByAloio» en GitHub") for note in calc.status.notes)
    assert all(FAKE_TOKEN not in note for note in calc.status.notes)
    assert calc.metrics is not None
    assert calc.metrics.changes_7d == Missing(NOT_READ)
    assert calc.metrics.phase_percent == 50
    assert calc.light.color == "amarillo"
    assert by_name["cliente-al-dia"].light.color == CASES["cliente-al-dia"].color


def test_brain_missing_from_config_enters_as_own_product(tmp_path: Path) -> None:
    """The brain is always calculated (D-0158 precisión 6), even if the configuration has no entry for it:
    it enters as an own product named after its repository (no billing, the gap of an own product)."""
    world = build_world(tmp_path)
    world.config = replace(
        world.config, repos=tuple(r for r in world.config.repos if r.github != world.config.brain.repo)
    )
    by_name, _ = run(world)
    calc = by_name[BRAIN_NAME]
    assert calc.status.repo == world.config.brain.repo
    assert calc.metrics is not None
    assert calc.metrics.billing == "no aplica"
    assert calc.light.color not in (None, "sin método")


def test_project_missing_from_config_counts_as_own_product(tmp_path: Path) -> None:
    """A project whose kind is not in the configuration counts as an own product: no billing and no red at
    6 days (red at 6 days is only for a client)."""
    world = build_world(tmp_path)
    world.config = replace(
        world.config, repos=tuple(r for r in world.config.repos if r.name != "cliente-quieto")
    )
    by_name, _ = run(world)
    calc = by_name["cliente-quieto"]
    assert calc.metrics is not None and calc.metrics.billing == "no aplica"
    assert calc.light.color == "amarillo"


def test_goals_without_brain_claude_md_are_falta(tmp_path: Path) -> None:
    """Without the brain's CLAUDE.md the goals are FALTA with a reason that names it (never goals from
    memory, precisión 7); the paid clients are still counted."""
    world = build_world(tmp_path)
    delete_document(world.conn, "cerebro", "CLAUDE.md")
    _, company = run(world)
    assert isinstance(company.goals, Missing)
    assert "CLAUDE.md" in company.goals.reason
    assert not company.goals.reason.upper().startswith("FALTA")
    assert company.paid == len(PAID_DATES)


# --- Vuelta corta del paso 10 (ANBU 4, 2026-12-18; D-0195) ---

WORK_BRANCH = "trabajo/2026-12-18-1358"
KEY_REJECTED = Response(401, {}, b"{}")
LIMIT_REACHED = Response(403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1793000000"}, b"{}")


def _blocked_url(world: World, where: str) -> str:
    brain = api(world.config.brain.repo)
    return {
        "brain head": f"{brain}/commits/{world.brain_branch}",
        "brain changes": f"{brain}/commits?sha={world.brain_branch}&since={SINCE_30D}&per_page=100",
        "last_change": last_change_url(case_repo("fechas-raras")),
    }[where]


@pytest.mark.parametrize("where", ["brain head", "brain changes", "last_change"])
@pytest.mark.parametrize("response", [KEY_REJECTED, LIMIT_REACHED], ids=["key-rejected", "limit-reached"])
def test_blocked_key_stops_the_reading_and_saves_no_light(
    tmp_path: Path, where: str, response: Response
) -> None:
    """D-0195 point 1: a key rejected or the limit of GitHub reached while reading the brain
    (`read_brain_status`: head or changes) or asking the last change of a plan (`_plan_changed_at`) is never
    hidden behind a note: `compute_all` lets `GitHubBlocked` through and no light of that reading is saved
    (the table of the traffic light stays empty). `_read_one` of phase 1 does not change in this round."""
    world = build_world(tmp_path)
    world.fake.routes[_blocked_url(world, where)] = response
    with pytest.raises(GitHubBlocked):
        run(world)
    assert world.conn.execute("SELECT COUNT(*) FROM traffic_lights").fetchone()[0] == 0


def test_brain_branch_is_required() -> None:
    """D-0195 point 2: `compute_all` has no default value for `brain_branch`; calling it without the branch
    fails instead of reading the brain on `main` in silence."""
    import inspect

    from ego.calc import compute_all as real

    parameter = inspect.signature(real).parameters["brain_branch"]
    assert parameter.default is inspect.Parameter.empty
    with pytest.raises(TypeError):
        untyped: Any = real  # the call is wrong on purpose: no brain_branch
        untyped(None, None, None, [], NOW)


def test_brain_on_a_work_branch_reads_only_that_branch(tmp_path: Path) -> None:
    """D-0195 point 2: with the brain on a work branch, every request for the brain as a project (head,
    changes, tests and the last change of its plan) goes to that branch, none to `main`. The brain's plan
    has a closed box without date here, so its `last_change` is asked too."""
    plan = "# Plan\n\n### Fase 1 · Base\n- [x] primera tarea sin fecha\n- [ ] segunda tarea\n"
    brain = api(make_config(False).brain.repo)
    brain_last_change = f"{brain}/commits?sha={WORK_BRANCH}&path=docs%2FPLAN.md&per_page=1"
    world = build_world(
        tmp_path,
        brain_branch=WORK_BRANCH,
        brain_plan=plan,
        routes={brain_last_change: ok([commit("8" * 40, datetime(2026, 11, 3, 10, 0, tzinfo=RD))])},
    )
    by_name, _ = run(world)
    calls = [u for u in world.fake.calls if u.startswith(brain + "/")]
    for needed in (
        f"{brain}/commits/{WORK_BRANCH}",
        f"{brain}/commits?sha={WORK_BRANCH}&since={SINCE_30D}&per_page=100",
        f"{brain}/actions/runs?branch={WORK_BRANCH}&per_page=1",
        brain_last_change,
    ):
        assert needed in calls, needed
    for url in calls:
        assert "commits/main" not in url and "sha=main" not in url and "branch=main" not in url, url
    calc = by_name[BRAIN_NAME]
    assert calc.status.branch == WORK_BRANCH
    assert calc.metrics is not None
    assert calc.metrics.close_is_approximate is True and calc.metrics.days_since_close == 1
