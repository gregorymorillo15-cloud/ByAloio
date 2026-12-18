"""Project metrics calculations (fase 2, paso 7; spec §2.2, D-0157, D-0184, D-0185).

Computes the numbers of §2.2: days since last closed task (calendar in RD time),
phase percent, changes and closed tasks in the last week, tests state and days to next billing.
Pure calculations: receives text and fixed now/tz, never contacts internet or OS clock.
Functions are kept under 50 lines (ANBU 5).

The reasons of a `Missing` never start with «FALTA»: the report adds that word once (M1).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timezone
from typing import Literal

from ego.config import Kind
from ego.github import RunStatus
from ego.plan import Plan, current_phase, last_closed, parse_plan, phase_percent
from ego.projects import ProjectStatus
from ego.status_file import WAIT_NOT_UNDERSTOOD, Billing, Missing, parse_billing, parse_wait

TestsState = Literal["pasan", "fallan", "corriendo", "sin resultado claro", "no tiene", "no se pudo ver"]
# `action_required` (tests waiting for an approval on GitHub) is not a failure: D-0185 point 3.
_FAILED_CONCLUSIONS = frozenset({"failure", "timed_out", "cancelled", "startup_failure"})
WEEK_DATES = 7  # «última semana»: today and the 6 days before (D-0184 point 3)

NO_PLAN = Missing("no hay PLAN.md")
NO_BOXES = Missing("plan sin casillas")
# The traffic light compares against this exact value, never a phrase inside a reason (M2).
NO_CLOSED_TASKS = Missing("todavía no hay tareas cerradas en el plan")
UNDATED_WITHOUT_PLAN_CHANGE = Missing("hay tareas cerradas sin fecha y no se sabe cuándo cambió el PLAN.md")
PLAN_CHANGE_IN_FUTURE = Missing("la fecha del último cambio del PLAN.md está en el futuro")
NOT_READ = Missing("no se pudo leer en GitHub")
NO_ESTADO = Missing("no hay ESTADO.md")
WAIT_IN_FUTURE = Missing("la fecha de espera está en el futuro")


@dataclass(frozen=True)
class ProjectMetrics:
    """The §2.2 numbers of one project; a `Missing` field says why it could not be computed.

    `close_is_approximate` says the days come from the last change of the plan, not a written date;
    `closed_7d` counts only boxes with their written date (D-0186 (e)); `wait_hours` is `None` when
    the project waits for nothing; `notes` are shown only in the report of the moment (they may copy
    the project's text) and never saved in the database (D-0186 point 2).
    """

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
    """Classifies the GitHub Actions run of a project that was read."""
    if run is None:
        return "no tiene"
    if run.conclusion is None:
        return "corriendo"
    if run.conclusion == "success":
        return "pasan"
    if run.conclusion in _FAILED_CONCLUSIONS:
        return "fallan"
    return "sin resultado claro"


def _in_week(day: date, today_rd: date) -> bool:
    """Whether `day` is today or one of the 6 days before (D-0184 point 3)."""
    return 0 <= (today_rd - day).days < WEEK_DATES


def has_undated_closes(parsed: Plan) -> bool:
    """Whether some done box has no usable date: only then the last change of the plan is needed."""
    return any(t.done and t.closed_on is None for p in parsed.phases for t in p.tasks)


def _closed_days(
    parsed: Plan,
    plan_changed_at: datetime | None,
    today_rd: date,
    tz: timezone,
) -> tuple[int | Missing, bool]:
    """Days since the last close and whether they are approximate (D-0157 point 2, D-0184 point 2).

    With done boxes without date, the latest of the last written date and the last change of the
    plan wins, marked approximate; it is never invented. Without the date of the plan change, those
    days are FALTA, even if some box has its date: the written date alone could be a false red (D-0186 (a)).
    """
    written = last_closed(parsed)
    if not has_undated_closes(parsed):
        return (NO_CLOSED_TASKS, False) if written is None else ((today_rd - written).days, False)
    if plan_changed_at is None:
        return UNDATED_WITHOUT_PLAN_CHANGE, False
    plan_date = plan_changed_at.astimezone(tz).date()
    if plan_date > today_rd:
        return PLAN_CHANGE_IN_FUTURE, False
    latest = plan_date if written is None else max(written, plan_date)
    return (today_rd - latest).days, True


def _plan_metrics(
    plan_text: str | None,
    plan_changed_at: datetime | None,
    today_rd: date,
    tz: timezone,
) -> tuple[int | Missing, bool, str | None, int | Missing, int, tuple[str, ...]]:
    """Days since close, approximate or not, phase name and percent, closed boxes of the week and notes.

    Only boxes with their written date count as closed in the week: an approximate close adds none
    (D-0186 (e)).
    """
    if plan_text is None:
        return NO_PLAN, False, None, NO_PLAN, 0, ()
    parsed = parse_plan(plan_text, today_rd)
    phase = current_phase(parsed)
    pct = phase_percent(phase) if phase and phase.tasks else None
    days_close, approx = _closed_days(parsed, plan_changed_at, today_rd, tz)
    closed_on = [t.closed_on for p in parsed.phases for t in p.tasks if t.closed_on is not None]
    closed_7d = sum(1 for day in closed_on if _in_week(day, today_rd))
    phase_name = phase.name if phase else None
    return days_close, approx, phase_name, NO_BOXES if pct is None else pct, closed_7d, parsed.notes


def _calc_changes_7d(
    status: ProjectStatus, now: datetime, tz: timezone
) -> tuple[int | Missing, tuple[str, ...]]:
    """Changes of the week in RD time, and a note when some change is dated after now (ANBU 10 medio).

    A change in the future is not counted; its note gives only how many, never the message.
    """
    if not status.github_sha:
        return NOT_READ, ()
    today_rd = now.astimezone(tz).date()
    future = sum(1 for c in status.commits_30d if c.date > now)
    count = sum(
        1 for c in status.commits_30d if c.date <= now and _in_week(c.date.astimezone(tz).date(), today_rd)
    )
    if not future:
        return count, ()
    if future == 1:
        return count, ("1 cambio en GitHub tiene fecha en el futuro y no se cuenta en la semana.",)
    return count, (f"{future} cambios en GitHub tienen fecha en el futuro y no se cuentan en la semana.",)


def _calc_wait(
    estado_text: str | None,
    now: datetime,
    tz: timezone,
) -> tuple[int | None | Missing, str | None, tuple[str, ...]]:
    """Hours the project waits for the client, what it waits for, and notes.

    A reason that copies the project's line becomes the fixed `WAIT_NOT_UNDERSTOOD`; the copy goes
    only to the notes of the report of the moment, never to the database (D-0186 point 2).
    """
    if estado_text is None:
        return NO_ESTADO, None, ()
    res = parse_wait(estado_text, tz)
    if isinstance(res, Missing) and res.copied:
        return WAIT_NOT_UNDERSTOOD, None, (f"La línea «Esperando del cliente» no se entiende: {res.reason}.",)
    if res is None or isinstance(res, Missing):
        return res, None, ()
    now_tz = now.astimezone(tz)
    since_tz = res.since.astimezone(tz)
    if since_tz > now_tz:
        return WAIT_IN_FUTURE, res.what, ()
    hours = int((now_tz - since_tz).total_seconds() // 3600)
    return hours, res.what, ()


def _calc_billing(
    estado_text: str | None,
    kind: Kind,
    today_rd: date,
) -> tuple[Billing | Literal["no aplica"] | Missing, int | None]:
    """The next billing of a client project and the days left to it; an own product has none."""
    if kind == "propio":
        return "no aplica", None
    if estado_text is None:
        return NO_ESTADO, None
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
    wait_hours, wait_what, wait_notes = _calc_wait(estado_text, now, tz)
    changes_7d, changes_notes = _calc_changes_7d(status, now, tz)
    billing, billing_days = _calc_billing(estado_text, kind, today_rd)
    return ProjectMetrics(
        days_since_close=days_close,
        close_is_approximate=approx,
        phase_name=phase_name,
        phase_percent=phase_pct,
        changes_7d=changes_7d,
        closed_7d=closed_7d,
        tests=tests_state(status.tests) if status.github_sha and status.tests_seen else "no se pudo ver",
        wait_hours=wait_hours,
        wait_what=wait_what,
        billing=billing,
        billing_days=billing_days,
        notes=(*notes, *wait_notes, *changes_notes),
    )
