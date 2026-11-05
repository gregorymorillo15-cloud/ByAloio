"""Project metrics calculations (fase 2, paso 7; spec §2.2, D-0157).

Computes the numbers of §2.2: days since last closed task (calendar in RD time),
phase percent, changes and closed tasks in 7 days, tests state and days to next billing.
Pure calculations: receives text and fixed now/tz, never contacts internet or OS clock.
Functions are kept under 50 lines (ANBU 5).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timezone
from typing import Literal

from ego.config import Kind
from ego.github import RunStatus
from ego.plan import Plan, current_phase, last_closed, parse_plan, phase_percent
from ego.projects import ProjectStatus
from ego.status_file import Billing, Missing, parse_billing, parse_wait

TestsState = Literal["pasan", "fallan", "corriendo", "sin resultado claro", "no tiene"]
_FAILED_CONCLUSIONS = frozenset({"failure", "timed_out", "cancelled", "startup_failure"})


@dataclass(frozen=True)
class ProjectMetrics:
    days_since_close: int | Missing
    close_is_approximate: bool
    phase_name: str | None
    phase_percent: int | Missing
    changes_7d: int | Missing
    closed_7d: int
    tests: TestsState
    wait_hours: int | None | Missing
    wait_what: str | None
    billing: Billing | Literal["no aplica"] | Missing
    billing_days: int | None
    notes: tuple[str, ...]


def tests_state(run: RunStatus | None) -> TestsState:
    """Classifies the GitHub Actions run status into one of 5 states."""
    if run is None:
        return "no tiene"
    if run.conclusion is None:
        return "corriendo"
    if run.conclusion == "success":
        return "pasan"
    if run.conclusion in _FAILED_CONCLUSIONS:
        return "fallan"
    return "sin resultado claro"


def _plan_metrics(
    plan_text: str | None,
    plan_changed_at: datetime | None,
    today_rd: date,
    tz: timezone,
) -> tuple[int | Missing, bool, str | None, int | Missing, int, tuple[str, ...]]:
    if plan_text is None:
        return (
            Missing("FALTA: no hay PLAN.md"),
            False,
            None,
            Missing("FALTA: no hay PLAN.md"),
            0,
            (),
        )
    parsed = parse_plan(plan_text, today_rd)
    phase = current_phase(parsed)
    phase_name = phase.name if phase else None
    pct = phase_percent(phase) if phase and phase.tasks else None
    phase_pct: int | Missing = Missing("FALTA: plan sin casillas") if pct is None else pct
    closed_date = last_closed(parsed)
    days_close, approx = _calc_closed_days(parsed, closed_date, plan_changed_at, today_rd, tz)
    closed_7d = sum(
        1
        for p in parsed.phases
        for t in p.tasks
        if t.closed_on is not None and 0 <= (today_rd - t.closed_on).days <= 7
    )
    return days_close, approx, phase_name, phase_pct, closed_7d, parsed.notes


def _calc_closed_days(
    parsed: Plan,
    closed_date: date | None,
    plan_changed_at: datetime | None,
    today_rd: date,
    tz: timezone,
) -> tuple[int | Missing, bool]:
    if closed_date is not None:
        return (today_rd - closed_date).days, False
    has_done = any(t.done for p in parsed.phases for t in p.tasks)
    if has_done and plan_changed_at is not None:
        plan_date = plan_changed_at.astimezone(tz).date()
        return (today_rd - plan_date).days, True
    return Missing("FALTA: todavía no hay tareas cerradas en el plan"), False


def _calc_changes_7d(status: ProjectStatus, today_rd: date, tz: timezone) -> int | Missing:
    if not status.github_sha:
        return Missing("FALTA: no se pudo leer en GitHub")
    return sum(1 for c in status.commits_30d if 0 <= (today_rd - c.date.astimezone(tz).date()).days <= 7)


def _calc_wait(
    estado_text: str | None,
    now: datetime,
    tz: timezone,
) -> tuple[int | None | Missing, str | None]:
    if estado_text is None:
        return None, None
    res = parse_wait(estado_text, tz)
    if res is None:
        return None, None
    if isinstance(res, Missing):
        return res, None
    now_tz = now.astimezone(tz)
    since_tz = res.since.astimezone(tz)
    if since_tz > now_tz:
        return Missing("FALTA: la fecha de espera está en el futuro"), res.what
    hours = int((now_tz - since_tz).total_seconds() // 3600)
    return hours, res.what


def _calc_billing(
    estado_text: str | None,
    kind: Kind,
    today_rd: date,
) -> tuple[Billing | Literal["no aplica"] | Missing, int | None]:
    if kind == "propio":
        return "no aplica", None
    if estado_text is None:
        return Missing("FALTA: no hay ESTADO.md"), None
    res = parse_billing(estado_text)
    if isinstance(res, Billing):
        return res, (res.due - today_rd).days
    return res, None


def compute_metrics(
    plan_text: str | None,
    estado_text: str | None,
    status: ProjectStatus,
    kind: Kind,
    plan_changed_at: datetime | None,
    now: datetime,
    tz: timezone,
) -> ProjectMetrics:
    """Computes all §2.2 metrics for a project from text and status."""
    today_rd = now.astimezone(tz).date()
    days_close, approx, phase_name, phase_pct, closed_7d, notes = _plan_metrics(
        plan_text, plan_changed_at, today_rd, tz
    )
    changes_7d = _calc_changes_7d(status, today_rd, tz)
    test_state = tests_state(status.tests)
    wait_hours, wait_what = _calc_wait(estado_text, now, tz)
    billing, billing_days = _calc_billing(estado_text, kind, today_rd)
    return ProjectMetrics(
        days_since_close=days_close,
        close_is_approximate=approx,
        phase_name=phase_name,
        phase_percent=phase_pct,
        changes_7d=changes_7d,
        closed_7d=closed_7d,
        tests=test_state,
        wait_hours=wait_hours,
        wait_what=wait_what,
        billing=billing,
        billing_days=billing_days,
        notes=notes,
    )
