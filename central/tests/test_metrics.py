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
) -> ProjectStatus:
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
    """No closed tasks at all or closed tasks with no date and no plan_changed_at gives Missing."""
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
    assert isinstance(m.days_since_close, Missing)
    assert "no hay tareas cerradas" in m.days_since_close.reason.lower()


def test_changes_vs_closed_7d() -> None:
    """Out of commits_30d, only those in the last 7 calendar days count in changes_7d."""
    now = datetime(2026, 11, 4, 19, 0, tzinfo=RD)
    # 7 days window: from 2026-10-28 to 2026-11-04
    commits = (
        Commit("sha1", datetime(2026, 11, 3, 10, 0, tzinfo=RD), "c1"),
        Commit("sha2", datetime(2026, 10, 29, 12, 0, tzinfo=RD), "c2"),
        Commit("sha3", datetime(2026, 10, 28, 0, 1, tzinfo=RD), "c3"),  # inside (7 days)
        Commit("sha4", datetime(2026, 10, 27, 23, 59, tzinfo=RD), "c4"),  # outside (8 days)
    )
    plan_text = (
        "### Fase 1\n"
        "- [x] tarea 1 · 2026-11-02\n"
        "- [x] tarea 2 · 2026-10-28\n"
        "- [x] tarea 3 · 2026-10-20\n"  # outside 7 days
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
    assert m.changes_7d == 3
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
    assert isinstance(m.changes_7d, Missing)
    assert "no se pudo leer" in m.changes_7d.reason.lower()


@pytest.mark.parametrize(
    ("run", "expected"),
    [
        (None, "no tiene"),
        (RunStatus(conclusion=None, url="http://", finished_at=None), "corriendo"),
        (RunStatus(conclusion="success", url="http://", finished_at=None), "pasan"),
        (RunStatus(conclusion="failure", url="http://", finished_at=None), "fallan"),
        (RunStatus(conclusion="timed_out", url="http://", finished_at=None), "fallan"),
        (RunStatus(conclusion="action_required", url="http://", finished_at=None), "sin resultado claro"),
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
    assert isinstance(m.wait_hours, Missing)
    assert "futuro" in m.wait_hours.reason.lower()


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
    assert isinstance(m.days_since_close, Missing)
    assert "no hay plan.md" in m.days_since_close.reason.lower()
    assert isinstance(m.phase_percent, Missing)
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
            assert expected.billing.startswith(m.billing.milestone), f"case {case} milestone mismatch"
