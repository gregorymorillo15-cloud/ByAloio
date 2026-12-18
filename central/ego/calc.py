"""Joining the calculations (fase 2, paso 10; spec comprobaciones 1, 2, 3 y 7e; D-0158 precisión 6).

Takes what the reading already left in memory (the `ProjectStatus` of `read_projects`, the copies of
`estado-vivo` and of the brain) and gives each project its numbers and traffic light, and the company its
goals. The brain enters as one more own product, from its own `docs/PLAN.md` and `docs/bitacora/ESTADO.md`
(read from the `cerebro` copy). GitHub is asked only for the last change of a plan that has closed boxes
without a date. A project that fails never stops the others.

Only the light, with its fixed reasons, is saved in the database: notes may copy a project's text and stay
in the report of the moment (D-0186 point 2, ANBU 9 bajo 2).
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass, replace
from datetime import datetime

from ego.config import Config, Kind, Repo
from ego.db import get_document, save_light
from ego.github import GitHubBlocked, GitHubClient, GitHubError
from ego.goals import (
    GoalProgress,
    diagnostics_count,
    diagnostics_notes,
    goal_progress,
    paid_clients,
    paid_notes,
    parse_goals,
)
from ego.metrics import ProjectMetrics, compute_metrics, has_undated_closes
from ego.plan import parse_plan
from ego.projects import ProjectStatus, read_brain_status
from ego.status_file import Missing
from ego.traffic import NO_METHOD, Light, traffic_light

PLAN_PATH = "docs/PLAN.md"
BRAIN_PLAN = "docs/PLAN.md"
BRAIN_ESTADO = "docs/bitacora/ESTADO.md"
BRAIN_GOALS = "CLAUDE.md"
CLIENTS_README = "clientes/README.md"
NO_GOALS_FILE = Missing("no se pudo leer el CLAUDE.md del cerebro")
# Fixed: never the error as it came (it could carry text of GitHub).
NO_PLAN_CHANGE_NOTE = "no se pudo pedir a GitHub la fecha del último cambio del PLAN.md"


@dataclass(frozen=True)
class ProjectCalc:
    """One project: what was read, its numbers (None without the method) and its light."""

    status: ProjectStatus
    metrics: ProjectMetrics | None
    light: Light


@dataclass(frozen=True)
class CompanyCalc:
    """The company: progress of each goal, paid clients and diagnostics, and notes by row number."""

    goals: tuple[GoalProgress, ...] | Missing
    paid: int | Missing
    diagnostics: int | Missing
    notes: tuple[str, ...]


def compute_all(
    client: GitHubClient,
    conn: sqlite3.Connection,
    config: Config,
    statuses: list[ProjectStatus],
    now: datetime,
    *,
    brain_branch: str,
) -> tuple[list[ProjectCalc], CompanyCalc]:
    """Numbers and light of the brain and of every project, each light saved once; and the company."""
    brain = _brain_repo(config)
    brain_status = read_brain_status(client, brain, brain_branch, now)
    plan = get_document(conn, "cerebro", BRAIN_PLAN)
    estado = get_document(conn, "cerebro", BRAIN_ESTADO)
    calcs = [_calc_one(client, config, brain_status, brain.kind, plan, estado, now)]
    for status in statuses:
        folder = status.repo.split("/", 1)[1]
        plan = get_document(conn, "vivo", f"proyectos/{folder}/PLAN.md")
        estado = get_document(conn, "vivo", f"proyectos/{folder}/ESTADO.md")
        calcs.append(_calc_one(client, config, status, _kind(config, status), plan, estado, now))
    for calc in calcs:
        save_light(conn, calc.status.name, calc.light, now.isoformat())
    return calcs, _company(conn, config, now)


def _brain_repo(config: Config) -> Repo:
    """The brain's entry of the configuration; an own product named after its repository if it has none."""
    found = next((r for r in config.repos if r.github == config.brain.repo), None)
    return found or Repo(config.brain.repo.split("/", 1)[1], config.brain.repo, (), "propio")


def _kind(config: Config, status: ProjectStatus) -> Kind:
    """Client or own product, from the configuration (never from the name); unknown is an own product."""
    found = next((r for r in config.repos if r.github == status.repo), None)
    return found.kind if found else "propio"


def _calc_one(
    client: GitHubClient,
    config: Config,
    status: ProjectStatus,
    kind: Kind,
    plan: str | None,
    estado: str | None,
    now: datetime,
) -> ProjectCalc:
    """The numbers and light of one project; without the method, no numbers and «sin método»."""
    if not status.has_method:
        return ProjectCalc(status, None, NO_METHOD)
    changed_at, note = _plan_changed_at(client, status, plan, now, config)
    metrics = compute_metrics(plan, estado, status, kind, changed_at, now, config.tz)
    if note:
        metrics = replace(metrics, notes=(*metrics.notes, note))
    return ProjectCalc(status, metrics, traffic_light(metrics, kind, True, config.thresholds))


def _plan_changed_at(
    client: GitHubClient, status: ProjectStatus, plan: str | None, now: datetime, config: Config
) -> tuple[datetime | None, str | None]:
    """The last change of the project's `docs/PLAN.md`, asked only when a closed box has no date.

    If GitHub fails, the date is unknown (the days stay FALTA, never the written date alone, D-0186 (a))
    and a fixed note says so; a rejected key or the limit reached (`GitHubBlocked`) stops the reading.
    """
    if plan is None or not status.github_sha:
        return None, None
    if not has_undated_closes(parse_plan(plan, now.astimezone(config.tz).date())):
        return None, None
    try:
        return client.last_change(status.repo, status.branch, PLAN_PATH), None
    except GitHubBlocked:
        raise  # a rejected key or the limit reached stops the reading, never hidden (D-0195 point 1)
    except GitHubError:
        return None, NO_PLAN_CHANGE_NOTE


def _company(conn: sqlite3.Connection, config: Config, now: datetime) -> CompanyCalc:
    """Goals from the brain's CLAUDE.md and payments from clientes/README.md (never read in test mode)."""
    today = now.astimezone(config.tz).date()
    claude_md = get_document(conn, "cerebro", BRAIN_GOALS)
    goals = NO_GOALS_FILE if claude_md is None else parse_goals(claude_md)
    test_mode = config.test_mode
    readme = None if test_mode else get_document(conn, "cerebro", CLIENTS_README)
    paid = paid_clients(readme, test_mode)
    return CompanyCalc(
        goals=goal_progress(goals, paid, today),
        paid=paid if isinstance(paid, Missing) else sum(1 for day in paid if day <= today),
        diagnostics=diagnostics_count(readme, test_mode, today=today),
        notes=(
            *paid_notes(readme, test_mode, today=today),
            *diagnostics_notes(readme, test_mode, today=today),
        ),
    )
