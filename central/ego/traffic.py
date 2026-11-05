"""Traffic light calculation (fase 2, paso 8; spec §2.2, D-0044, D-0157, D-0185).

Computes the traffic light color (verde, amarillo, rojo, sin método) and reasons
for a project according to configured thresholds. The worst color wins and all reasons
are gathered, in this order: days still, changes of the week, the gap, the client wait.
A missing datum (changes or wait) is never green: it is one more yellow reason (D-0185 point 1).
Pure functions under 50 lines (ANBU 5).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from ego.config import Kind, Thresholds
from ego.metrics import NO_CLOSED_TASKS, ProjectMetrics
from ego.status_file import Missing

Color = Literal["verde", "amarillo", "rojo", "sin método"]
APPROXIMATE = "fecha aproximada"


@dataclass(frozen=True)
class Light:
    """A traffic light: its color and reasons, or `missing` (no color) when it cannot be computed."""

    color: Color | None
    reasons: tuple[str, ...]
    missing: str | None = None


def _changes_reasons(metrics: ProjectMetrics, thresholds: Thresholds) -> list[str]:
    changes = metrics.changes_7d
    if isinstance(changes, Missing):
        return [f"sin dato de los cambios de la semana ({changes.reason})"]
    if changes >= thresholds.yellow_changes and metrics.closed_7d == 0:
        return [f"{changes} cambios y ninguna tarea cerrada en la semana"]
    return []


def _wait_reasons(metrics: ProjectMetrics, kind: Kind, thresholds: Thresholds) -> list[str]:
    wait = metrics.wait_hours
    if isinstance(wait, Missing):
        # An own product has no client to wait for: its missing wait line is not a missing datum
        # (the «vacio» case of the table of step 4); for a client it is (D-0185 point 1).
        return [f"sin dato de la espera del cliente ({wait.reason})"] if kind == "cliente" else []
    if wait is not None and wait > thresholds.yellow_client_wait_hours:
        return [f"{wait} horas esperando al cliente"]
    return []


def _days_reasons(days: int, approx: bool, kind: Kind, thresholds: Thresholds) -> tuple[list[str], list[str]]:
    """The red reason (days still) and the yellow gap reason; only these carry «fecha aproximada» (A1)."""
    red_limit = thresholds.red_client_days if kind == "cliente" else thresholds.red_own_days
    if days > red_limit:
        return [f"{days} días quieto" + (f" ({APPROXIMATE})" if approx else "")], []
    if days > thresholds.green_days:
        shown = f"{days} días, {APPROXIMATE}" if approx else f"{days} días"
        return [], [f"sin tarea cerrada en {thresholds.green_days} días ({shown})"]
    return [], []


def traffic_light(
    metrics: ProjectMetrics,
    kind: Kind,
    has_method: bool,
    thresholds: Thresholds,
) -> Light:
    """Computes the traffic light for a project based on its metrics and thresholds."""
    if not has_method:
        return Light(color="sin método", reasons=("sin método ALOIO",), missing=None)
    changes = _changes_reasons(metrics, thresholds)
    wait = _wait_reasons(metrics, kind, thresholds)
    days = metrics.days_since_close
    if isinstance(days, Missing):
        if days == NO_CLOSED_TASKS:
            return Light(color="amarillo", reasons=(days.reason, *changes, *wait), missing=None)
        return Light(color=None, reasons=(), missing=days.reason)
    red, gap = _days_reasons(days, metrics.close_is_approximate, kind, thresholds)
    reasons = (*red, *changes, *gap, *wait)
    if red:
        return Light(color="rojo", reasons=reasons, missing=None)
    if reasons:
        return Light(color="amarillo", reasons=reasons, missing=None)
    green_reasons = (APPROXIMATE,) if metrics.close_is_approximate else ()
    return Light(color="verde", reasons=green_reasons, missing=None)
