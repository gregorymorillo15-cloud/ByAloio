"""Tests for project metrics calculations (fase 2, paso 7; spec §2.2, D-0157).

ANBU 4: tests written first before creating ego/metrics.py.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from ego.github import Commit, RunStatus
from ego.metrics import TestsState, compute_metrics
from ego.metrics import tests_state as classify_tests
from ego.projects import ProjectStatus, TeamResult
from ego.status_file import Billing, Missing
from tests.esperados import CASES, NOW, RD, VIVO_DIR

# Spanish reasons the fix must use word for word (ANBU 4, 2026-11-05). No «FALTA: » inside a
# reason: the report adds it once (M1).
NO_PLAN = "no hay PLAN.md"
NO_BOXES = "plan sin casillas"
NO_CLOSED_TASKS = "todavía no hay tareas cerradas en el plan"
UNDATED_WITHOUT_PLAN_CHANGE = "hay tareas cerradas sin fecha y no se sabe cuándo cambió el PLAN.md"
PLAN_CHANGE_IN_FUTURE = "la fecha del último cambio del PLAN.md está en el futuro"
NOT_READ = "no se pudo leer en GitHub"
NO_ESTADO = "no hay ESTADO.md"
WAIT_IN_FUTURE = "la fecha de espera está en el futuro"


def text_of(path: Path) -> str:
    return path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")


def make_status(
    *,
    name: str = "demo",
    repo: str = "aloio-pruebas/demo",
    has_method: bool = True,
    branch: str = "main",
    live_sha: str | None = "abc1234",
    github_sha: str = "abc1234",
    stale: bool = False,
    stale_since: datetime | None = None,
    commits_30d: tuple[Commit, ...] = (),
    tests: RunStatus | None = None,
    team: tuple[TeamResult, ...] = (),
    notes: tuple[str, ...] = (),
    tests_seen: bool = True,
) -> ProjectStatus:
    # `tests_seen` is passed always: it has no default value in ProjectStatus (ANBU 5 B2, 2026-12-18).
    return ProjectStatus(
        name=name,
        repo=repo,
        has_method=has_method,
        branch=branch,
        live_sha=live_sha,
        github_sha=github_sha,
        stale=stale,
        stale_since=stale_since,
        commits_30d=commits_30d,
        tests=tests,
        team=team,
        notes=notes,
        tests_seen=tests_seen,
    )


def test_days_by_calendar_in_rd() -> None:
    """Closing on 2026-11-03, now is 2026-11-04 01:00 RD -> 1 day by calendar (D-0157 point 6)."""
    now = datetime(2026, 11, 4, 1, 0, tzinfo=RD)
    plan_text = "### Fase 1\n- [x] tarea · 2026-11-03\n"
    status = make_status()
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.days_since_close == 1
    assert not m.close_is_approximate


def test_utc_midnight_does_not_shift_day() -> None:
    """At 2026-11-05 02:00 UTC it is still 2026-11-04 22:00 in RD (-4h)."""
    now_utc = datetime(2026, 11, 5, 2, 0, tzinfo=UTC)
    plan_text = "### Fase 1\n- [x] tarea · 2026-11-03\n"
    status = make_status()
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now_utc,
        tz=RD,
    )
    assert m.days_since_close == 1


def test_approximate_date_from_plan_change() -> None:
    """Done box without date + plan_changed_at -> approximate days with flag."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    plan_changed_at = datetime(2026, 11, 1, 11, 0, tzinfo=RD)
    plan_text = "### Fase 1\n- [x] tarea vieja sin fecha\n"
    status = make_status()
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=status,
        kind="cliente",
        plan_changed_at=plan_changed_at,
        now=now,
        tz=RD,
    )
    assert m.days_since_close == 3
    assert m.close_is_approximate is True


def test_no_date_anywhere_is_falta() -> None:
    """No closed task at all gives Missing with its reason, without the «FALTA: » prefix (M1)."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    plan_text = "### Fase 1\n- [ ] tarea abierta\n"
    status = make_status()
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.days_since_close == Missing(NO_CLOSED_TASKS)


def test_changes_vs_closed_7d() -> None:
    """Only commits and boxes of the last week count: today and the 6 days before, 7 dates (D-0184 point 3).

    Changed by ANBU 4 on 2026-11-05: it used to count 2026-10-28 (8 dates) as inside the week.
    """
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    # Week window: 2026-10-29 to 2026-11-04, both included (7 dates)
    commits = (
        Commit("sha1", datetime(2026, 11, 3, 10, 0, tzinfo=RD), "c1"),
        Commit("sha2", datetime(2026, 10, 29, 0, 0, tzinfo=RD), "c2"),  # inside (6 days ago)
        Commit("sha3", datetime(2026, 10, 28, 23, 59, tzinfo=RD), "c3"),  # outside (7 days ago)
        Commit("sha4", datetime(2026, 10, 29, 3, 30, tzinfo=UTC), "c4"),  # 2026-10-28 23:30 in RD: outside
        Commit("sha5", datetime(2026, 10, 27, 23, 59, tzinfo=RD), "c5"),  # outside
    )
    plan_text = (
        "### Fase 1\n"
        "- [x] tarea 1 · 2026-11-02\n"
        "- [x] tarea 2 · 2026-10-29\n"  # inside (6 days ago)
        "- [x] tarea 3 · 2026-10-28\n"  # outside (7 days ago)
        "- [x] tarea 4 · 2026-10-20\n"  # outside
    )
    status = make_status(commits_30d=commits)
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.changes_7d == 2
    assert m.closed_7d == 2


def test_unreadable_project_changes_falta() -> None:
    """If project could not be read in GitHub (github_sha is empty), changes_7d is Missing."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    status = make_status(github_sha="")
    m = compute_metrics(
        plan_text=None,
        estado_text=None,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.changes_7d == Missing(NOT_READ)


@pytest.mark.parametrize(
    ("run", "expected"),
    [
        (None, "no tiene"),
        (RunStatus(conclusion=None, url="http://", finished_at=None), "corriendo"),
        (RunStatus(conclusion="success", url="http://", finished_at=None), "pasan"),
        (RunStatus(conclusion="failure", url="http://", finished_at=None), "fallan"),
        (RunStatus(conclusion="timed_out", url="http://", finished_at=None), "fallan"),
        (RunStatus(conclusion="cancelled", url="http://", finished_at=None), "fallan"),
        (RunStatus(conclusion="startup_failure", url="http://", finished_at=None), "fallan"),
        # D-0185 point 3: tests waiting for an approval on GitHub are not a failure
        (RunStatus(conclusion="action_required", url="http://", finished_at=None), "sin resultado claro"),
        (RunStatus(conclusion="neutral", url="http://", finished_at=None), "sin resultado claro"),
        (RunStatus(conclusion="skipped", url="http://", finished_at=None), "sin resultado claro"),
        (RunStatus(conclusion="stale", url="http://", finished_at=None), "sin resultado claro"),
    ],
)
def test_tests_state(run: RunStatus | None, expected: TestsState) -> None:
    assert classify_tests(run) == expected


def test_billing_days_and_overdue() -> None:
    """Due in 9 days -> 9; due yesterday -> -1."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    estado_future = (
        "- **Esperando del cliente:** nada\n"
        "- **Próximo cobro (solo clientes):** segundo 50 % · 300 USD · 2026-11-13\n"
    )
    status = make_status()
    m1 = compute_metrics(
        plan_text=None,
        estado_text=estado_future,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert isinstance(m1.billing, Billing)
    assert m1.billing.milestone == "segundo 50 %"
    assert m1.billing_days == 9

    estado_past = (
        "- **Esperando del cliente:** nada\n"
        "- **Próximo cobro (solo clientes):** hito · 300 USD · 2026-11-03\n"
    )
    m2 = compute_metrics(
        plan_text=None,
        estado_text=estado_past,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert isinstance(m2.billing, Billing)
    assert m2.billing_days == -1


def test_own_product_billing_is_no_aplica() -> None:
    """Own product has billing='no aplica' and billing_days=None regardless of ESTADO text."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    estado_text = "- **Próximo cobro (solo clientes):** no aplica\n"
    status = make_status()
    m = compute_metrics(
        plan_text=None,
        estado_text=estado_text,
        status=status,
        kind="propio",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.billing == "no aplica"
    assert m.billing_days is None


def test_wait_hours_count_in_hours() -> None:
    """Wait since 2026-11-01 11:00 RD with now 2026-11-04 19:00 RD -> 80 hours."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    estado_text = "- **Esperando del cliente:** los clips r1–r5 de la asesora · desde 2026-11-01 11:00\n"
    status = make_status()
    m = compute_metrics(
        plan_text=None,
        estado_text=estado_text,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.wait_hours == 80
    assert m.wait_what == "los clips r1–r5 de la asesora"


def test_wait_future_date_is_falta() -> None:
    """A wait date in the future gives wait_hours as Missing."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    estado_text = "- **Esperando del cliente:** algo · desde 2026-11-05 10:00\n"
    status = make_status()
    m = compute_metrics(
        plan_text=None,
        estado_text=estado_text,
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.wait_hours == Missing(WAIT_IN_FUTURE)


def test_sin_plan_computes_missing_plan() -> None:
    """If plan_text is None, phase_name is None, phase_percent and days_since_close are Missing."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    status = make_status()
    m = compute_metrics(
        plan_text=None,
        estado_text="- **Esperando del cliente:** nada\n",
        status=status,
        kind="cliente",
        plan_changed_at=None,
        now=now,
        tz=RD,
    )
    assert m.days_since_close == Missing(NO_PLAN)
    assert m.phase_percent == Missing(NO_PLAN)
    assert m.phase_name is None


def test_all_fixture_cases_match_expected() -> None:
    """Verifies compute_metrics on every case in tests.esperados against known table values."""
    for case, expected in CASES.items():
        base = VIVO_DIR / "proyectos" / case
        plan_path = base / "PLAN.md"
        estado_path = base / "ESTADO.md"
        plan_text = text_of(plan_path) if plan_path.exists() else None
        estado_text = text_of(estado_path) if estado_path.exists() else None
        commits = tuple(
            Commit(f"sha{i}", NOW - timedelta(days=1), f"msg{i}") for i in range(expected.changes_7d)
        )
        status = make_status(name=case, commits_30d=commits, live_sha=expected.live_sha)
        m = compute_metrics(
            plan_text=plan_text,
            estado_text=estado_text,
            status=status,
            kind=expected.kind,
            plan_changed_at=expected.plan_changed_at,
            now=NOW,
            tz=RD,
        )
        if expected.days_since_close is None:
            assert isinstance(m.days_since_close, Missing), f"case {case} expected Missing days"
        else:
            assert m.days_since_close == expected.days_since_close, f"case {case} days mismatch"
        assert m.close_is_approximate == expected.close_is_approximate, f"case {case} approx mismatch"
        if expected.phase_percent is None:
            assert isinstance(m.phase_percent, Missing), f"case {case} expected Missing percent"
        else:
            assert m.phase_percent == expected.phase_percent, f"case {case} percent mismatch"
        assert m.changes_7d == expected.changes_7d, f"case {case} changes_7d mismatch"
        assert m.billing_days == expected.billing_days, f"case {case} billing_days mismatch"
        if expected.billing == "no aplica":
            assert m.billing == "no aplica", f"case {case} billing mismatch"
        elif expected.billing == "FALTA":
            assert isinstance(m.billing, Missing), f"case {case} expected Missing billing"
        else:
            assert isinstance(m.billing, Billing), f"case {case} expected Billing"
            shown = f"{m.billing.milestone} · {m.billing.amount} · {m.billing.due.isoformat()}"
            assert shown == expected.billing, f"case {case} billing mismatch"
        # M12: every strange date of the case leaves exactly one note, and no case leaves extra notes
        assert len(m.notes) == len(expected.strange_dates), f"case {case} notes: {m.notes}"
        for raw in expected.strange_dates:
            assert sum(f"«{raw}»" in note for note in m.notes) == 1, f"case {case} note for {raw}"


def test_done_boxes_without_any_date_is_its_own_falta() -> None:
    """A2: done boxes without date and no date of the plan change is FALTA with its own reason.

    It is not «todavía no hay tareas cerradas»: there are closed tasks, only their date is unknown.
    """
    plan_text = "### Fase 1\n- [x] tarea vieja sin fecha\n- [ ] tarea abierta\n"
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.days_since_close == Missing(UNDATED_WITHOUT_PLAN_CHANGE)
    assert m.close_is_approximate is False


def test_no_estado_wait_is_falta_not_nothing() -> None:
    """A3: without ESTADO.md the wait is FALTA «no hay ESTADO.md», like the billing; never «nada»."""
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] tarea · 2026-11-03\n",
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.wait_hours == Missing(NO_ESTADO)
    assert m.wait_what is None
    assert m.billing == Missing(NO_ESTADO)


def test_no_estado_wait_is_falta_for_own_product_too() -> None:
    """A3: an own product without ESTADO.md does not know its wait either."""
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] tarea · 2026-11-03\n",
        estado_text=None,
        status=make_status(),
        kind="propio",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.wait_hours == Missing(NO_ESTADO)
    assert m.billing == "no aplica"


@pytest.mark.parametrize(
    ("plan_text", "estado_text", "github_sha", "plan_changed_at"),
    [
        (None, None, "", None),  # no plan, no ESTADO, GitHub not read
        (
            "### Fase 1\nsin casillas\n",
            "- **Esperando del cliente:** algo · desde 2026-11-05 10:00\n",
            "a",
            None,
        ),
        ("### Fase 1\n- [x] sin fecha\n", None, "a", None),
        ("### Fase 1\n- [x] sin fecha\n", None, "a", datetime(2026, 11, 6, 10, 0, tzinfo=RD)),
    ],
)
def test_reasons_never_start_with_falta(
    plan_text: str | None, estado_text: str | None, github_sha: str, plan_changed_at: datetime | None
) -> None:
    """M1: the reasons of metrics.py never carry «FALTA: », or the report would say «FALTA: FALTA: …»."""
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=estado_text,
        status=make_status(github_sha=github_sha),
        kind="cliente",
        plan_changed_at=plan_changed_at,
        now=NOW,
        tz=RD,
    )
    values = (m.days_since_close, m.phase_percent, m.changes_7d, m.wait_hours, m.billing)
    reasons = [value.reason for value in values if isinstance(value, Missing)]
    assert reasons, "each case must give at least one FALTA"
    assert all(not reason.upper().startswith("FALTA") for reason in reasons), reasons


def test_plan_without_boxes_reason() -> None:
    """M1: the percent of a plan without boxes says «plan sin casillas», without the prefix."""
    m = compute_metrics(
        plan_text="### Fase 1\nsolo texto\n",
        estado_text=None,
        status=make_status(),
        kind="propio",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.phase_percent == Missing(NO_BOXES)
    assert m.days_since_close == Missing(NO_CLOSED_TASKS)


def test_unreadable_project_tests_not_seen() -> None:
    """M10 (D-0185 point 2): a project that could not be read has tests «no se pudo ver», not «no tiene»."""
    m = compute_metrics(
        plan_text=None,
        estado_text=None,
        status=make_status(github_sha="", tests=None),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    not_seen: str = "no se pudo ver"
    assert m.tests == not_seen
    # A project that was read and has no runs still says «no tiene»
    read = compute_metrics(
        plan_text=None,
        estado_text=None,
        status=make_status(tests=None),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert read.tests == "no tiene"


@pytest.mark.parametrize(
    ("plan_text", "plan_changed_at", "days"),
    [
        # The written date is old (30 days) and the plan changed later: the plan change wins
        (
            "### Fase 1\n- [x] con fecha · 2026-10-05\n- [x] sin fecha\n- [ ] abierta\n",
            datetime(2026, 11, 2, 15, 0, tzinfo=RD),
            2,
        ),
        # The written date is newer than the plan change: the written date wins, still approximate
        (
            "### Fase 1\n- [x] con fecha · 2026-11-03\n- [x] sin fecha\n- [ ] abierta\n",
            datetime(2026, 10, 20, 9, 0, tzinfo=RD),
            1,
        ),
    ],
)
def test_dated_and_undated_boxes_take_the_latest(
    plan_text: str, plan_changed_at: datetime, days: int
) -> None:
    """D-0184 point 2 (semáforo falso 2): dated and undated boxes take the latest of the last written
    date and the last change of the plan, marked «aproximada»."""
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=plan_changed_at,
        now=NOW,
        tz=RD,
    )
    assert m.days_since_close == days
    assert m.close_is_approximate is True


def test_plan_change_in_future_gives_no_negative_days() -> None:
    """Menor: a plan change dated after now never gives negative days; it is FALTA with its reason."""
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] tarea vieja sin fecha\n",
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=datetime(2026, 11, 6, 10, 0, tzinfo=RD),
        now=NOW,
        tz=RD,
    )
    assert m.days_since_close == Missing(PLAN_CHANGE_IN_FUTURE)


# --- Third round (ANBU 4, 2026-12-18): D-0186 and the list «Para la próxima sesión» of the review ---


def test_approximate_close_does_not_add_a_closed_task_to_the_week() -> None:
    """D-0186 (e): an approximate close yesterday (the plan changed on GitHub) is not a closed task of the
    week; only boxes with their written date count. It used to add one (M4)."""
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] tarea vieja sin fecha\n- [ ] abierta\n",
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=datetime(2026, 11, 3, 16, 0, tzinfo=RD),
        now=NOW,
        tz=RD,
    )
    assert m.days_since_close == 1
    assert m.close_is_approximate is True
    assert m.closed_7d == 0


def test_approximate_close_keeps_the_dated_boxes_of_the_week() -> None:
    """D-0186 (e): the boxes with a written date inside the week still count, approximate or not."""
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] con fecha · 2026-11-02\n- [x] sin fecha\n- [ ] abierta\n",
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=datetime(2026, 11, 3, 16, 0, tzinfo=RD),
        now=NOW,
        tz=RD,
    )
    assert m.close_is_approximate is True
    assert m.closed_7d == 1


@pytest.mark.parametrize(
    "plan_text",
    [
        "### Fase 1\n- [x] con fecha · 2026-10-05\n- [x] sin fecha\n- [ ] abierta\n",
        "### Fase 1\n- [x] con fecha · 2026-11-03\n- [x] sin fecha\n- [ ] abierta\n",
    ],
)
def test_mixed_boxes_without_plan_change_are_their_own_falta(plan_text: str) -> None:
    """D-0186 (a) (alto A4 of ANBU 5): with dated and undated boxes and no date of the plan change, the
    days are FALTA `UNDATED_WITHOUT_PLAN_CHANGE`, never the written date (old or recent)."""
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.days_since_close == Missing(UNDATED_WITHOUT_PLAN_CHANGE)
    assert m.close_is_approximate is False


def test_commit_dated_in_the_future_leaves_a_note() -> None:
    """ANBU 10 medio: a change dated after now (a clock gone wrong) is not counted in the week and leaves
    a note; the note never copies the message of the change."""
    commits = (
        Commit("sha1", NOW - timedelta(hours=3), "cambio de hoy"),
        Commit("sha2", NOW + timedelta(days=2), "Mensaje privado del proyecto"),
    )
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] tarea · 2026-11-03\n",
        estado_text=None,
        status=make_status(commits_30d=commits),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.changes_7d == 1
    assert any("futuro" in note for note in m.notes), m.notes
    assert all("Mensaje privado" not in note for note in m.notes)


def test_commits_of_today_leave_no_future_note() -> None:
    """The edge: a change one minute before now is not in the future and leaves no note."""
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] tarea · 2026-11-03\n",
        estado_text=None,
        status=make_status(commits_30d=(Commit("sha1", NOW - timedelta(minutes=1), "m"),)),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.changes_7d == 1
    assert m.notes == ()


def test_boxes_outside_a_phase_reach_the_notes_of_the_metrics() -> None:
    """ANBU 10 medio: boxes outside a `### Fase` section are not counted, and the metrics say so."""
    m = compute_metrics(
        plan_text="- [x] suelta · 2026-11-03\n\n### Fase 1\n- [x] tarea · 2026-11-02\n- [ ] abierta\n",
        estado_text=None,
        status=make_status(),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.days_since_close == 2  # the loose box of 2026-11-03 does not count
    assert m.phase_percent == 50
    assert any("Fase" in note for note in m.notes), m.notes


# --- Paso 10 (ANBU 4, 2026-12-18): avisos bajos de la tercera ronda ---


@pytest.mark.parametrize("future", [2, 3])
def test_several_commits_dated_in_the_future_say_it_in_plural(future: int) -> None:
    """ANBU 5 B3: with two or more changes dated after now, the note is in plural, gives how many and never
    copies a message."""
    commits = (
        Commit("sha0", NOW - timedelta(hours=3), "cambio de hoy"),
        *(Commit(f"shaf{i}", NOW + timedelta(days=i + 1), f"Mensaje privado {i}") for i in range(future)),
    )
    m = compute_metrics(
        plan_text="### Fase 1\n- [x] tarea · 2026-11-03\n",
        estado_text=None,
        status=make_status(commits_30d=commits),
        kind="cliente",
        plan_changed_at=None,
        now=NOW,
        tz=RD,
    )
    assert m.changes_7d == 1
    expected = f"{future} cambios en GitHub tienen fecha en el futuro y no se cuentan en la semana."
    assert expected in m.notes, m.notes
    assert all("Mensaje privado" not in note for note in m.notes)
