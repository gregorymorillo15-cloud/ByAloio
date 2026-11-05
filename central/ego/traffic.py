"""Traffic light calculation (fase 2, paso 8; spec §2.2, D-0044, D-0157).

Computes the traffic light color (verde, amarillo, rojo, sin método) and reasons
for a project according to configured thresholds. The worst color wins and all reasons
are gathered. Pure functions under 50 lines (ANBU 5).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from ego.config import Kind, Thresholds
from ego.metrics import ProjectMetrics
from ego.status_file import Missing

Color = Literal["verde", "amarillo", "rojo", "sin método"]


@dataclass(frozen=True)
class Light:
    color: Color | None
    reasons: tuple[str, ...]
    missing: str | None = None


def _red_reasons(days: int, kind: Kind, thresholds: Thresholds) -> list[str]:
    reasons: list[str] = []
    limit = thresholds.red_client_days if kind == "cliente" else thresholds.red_own_days
    if days > limit:
        reasons.append(f"{days} días quieto")
    return reasons


def _yellow_reasons(metrics: ProjectMetrics, days: int, kind: Kind, thresholds: Thresholds) -> list[str]:
    reasons: list[str] = []
    if (
        isinstance(metrics.changes_7d, int)
        and metrics.changes_7d >= thresholds.yellow_changes
        and metrics.closed_7d == 0
    ):
        reasons.append(f"{metrics.changes_7d} cambios y ninguna tarea cerrada en la semana")
    if days > thresholds.green_days:
        red_limit = thresholds.red_client_days if kind == "cliente" else thresholds.red_own_days
        if days <= red_limit:
            reasons.append(f"sin tarea cerrada en {thresholds.green_days} días ({days} días)")
    if isinstance(metrics.wait_hours, int) and metrics.wait_hours > thresholds.yellow_client_wait_hours:
        reasons.append(f"{metrics.wait_hours} horas esperando al cliente")
    return reasons


def traffic_light(
    metrics: ProjectMetrics,
    kind: Kind,
    has_method: bool,
    thresholds: Thresholds,
) -> Light:
    """Computes the traffic light for a project based on its metrics and thresholds."""
    if not has_method:
        return Light(color="sin método", reasons=("sin método ALOIO",), missing=None)
    if isinstance(metrics.days_since_close, Missing):
        reason_lower = metrics.days_since_close.reason.lower()
        if "todavía no hay tareas cerradas" in reason_lower:
            return Light(
                color="amarillo",
                reasons=("todavía no hay tareas cerradas en el plan",),
                missing=None,
            )
        return Light(color=None, reasons=(), missing=metrics.days_since_close.reason)

    days = metrics.days_since_close
    red = _red_reasons(days, kind, thresholds)
    yellow = _yellow_reasons(metrics, days, kind, thresholds)

    if red:
        return Light(color="rojo", reasons=tuple(red + yellow), missing=None)
    if yellow:
        return Light(color="amarillo", reasons=tuple(yellow), missing=None)

    green_reasons = ("fecha aproximada",) if metrics.close_is_approximate else ()
    return Light(color="verde", reasons=green_reasons, missing=None)
