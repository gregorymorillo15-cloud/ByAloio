"""Tests for traffic light calculation and storage (fase 2, paso 8; spec §2.2, D-0044, D-0157).

ANBU 4: tests written first before creating ego/traffic.py.
"""

from __future__ import annotations

from typing import Literal

from ego.config import Thresholds
from ego.metrics import ProjectMetrics, TestsState
from ego.status_file import Billing, Missing
from ego.traffic import traffic_light

DEFAULT_THRESHOLDS = Thresholds(
    green_days=5,
    yellow_changes=5,
    yellow_client_wait_hours=72,
    red_client_days=5,
    red_own_days=14,
)


def make_metrics(
    *,
    days_since_close: int | Missing = 2,
    close_is_approximate: bool = False,
    phase_name: str | None = "Fase 1",
    phase_percent: int | Missing = 50,
    changes_7d: int | Missing = 1,
    closed_7d: int = 1,
    tests: TestsState = "pasan",
    wait_hours: int | None | Missing = None,
    wait_what: str | None = None,
    billing: Billing | Literal["no aplica"] | Missing = "no aplica",
    billing_days: int | None = None,
    notes: tuple[str, ...] = (),
) -> ProjectMetrics:
    return ProjectMetrics(
        days_since_close=days_since_close,
        close_is_approximate=close_is_approximate,
        phase_name=phase_name,
        phase_percent=phase_percent,
        changes_7d=changes_7d,
        closed_7d=closed_7d,
        tests=tests,
        wait_hours=wait_hours,
        wait_what=wait_what,
        billing=billing,
        billing_days=billing_days,
        notes=notes,
    )


def test_green_includes_fifth_day() -> None:
    """5 days without closed task is green (precisión 3)."""
    m = make_metrics(days_since_close=5)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "verde"
    assert light.missing is None


def test_red_client_six_days() -> None:
    """For a client, 6 days without task closed is red (more than red_client_days=5)."""
    m = make_metrics(days_since_close=6)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert any("6 días" in r for r in light.reasons)


def test_own_product_gap_is_yellow() -> None:
    """For an own product, 8 days is yellow (between green_days=5 and red_own_days=14)."""
    m = make_metrics(days_since_close=8)
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert any("sin tarea cerrada en 5 días" in r for r in light.reasons)


def test_red_own_fifteen_days() -> None:
    """For an own product, 15 days is red (more than red_own_days=14)."""
    m = make_metrics(days_since_close=15)
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert any("15 días" in r for r in light.reasons)


def test_spinning_agent_yellow() -> None:
    """6 changes in 7 days and 0 closed tasks is yellow."""
    m = make_metrics(days_since_close=2, changes_7d=6, closed_7d=0)
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert any("6 cambios" in r for r in light.reasons)


def test_client_wait_over_72_hours() -> None:
    """73 hours waiting for client is yellow; 72 hours exact is not."""
    m72 = make_metrics(days_since_close=2, wait_hours=72)
    light72 = traffic_light(m72, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light72.color == "verde"

    m73 = make_metrics(days_since_close=2, wait_hours=73)
    light73 = traffic_light(m73, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light73.color == "amarillo"
    assert any("73 horas esperando al cliente" in r for r in light73.reasons)


def test_worst_color_wins_with_all_reasons() -> None:
    """Red wins over yellow, and reasons list both: '6 días' and '80 horas'."""
    m = make_metrics(days_since_close=6, wait_hours=80)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert any("6 días" in r for r in light.reasons)
    assert any("80 horas esperando al cliente" in r for r in light.reasons)


def test_no_closed_tasks_yet() -> None:
    """A plan with no closed tasks gives yellow with specific reason (precisión 4)."""
    m = make_metrics(days_since_close=Missing("FALTA: todavía no hay tareas cerradas en el plan"))
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == ("todavía no hay tareas cerradas en el plan",)
    assert light.missing is None


def test_no_plan_is_falta_without_color() -> None:
    """A missing PLAN.md gives color=None and missing string."""
    m = make_metrics(days_since_close=Missing("FALTA: no hay PLAN.md"))
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color is None
    assert light.missing == "FALTA: no hay PLAN.md"
    assert light.reasons == ()


def test_without_method() -> None:
    """Without method ALOIO gives color='sin método'."""
    m = make_metrics()
    light = traffic_light(m, "cliente", has_method=False, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "sin método"
    assert light.reasons == ("sin método ALOIO",)
    assert light.missing is None


def test_thresholds_come_from_config() -> None:
    """Different thresholds change the outcome: no hardcoded numbers."""
    custom = Thresholds(
        green_days=2,
        yellow_changes=2,
        yellow_client_wait_hours=24,
        red_client_days=2,
        red_own_days=5,
    )
    # 3 days was green in default, but with green_days=2 and red_client_days=2 it becomes red
    m = make_metrics(days_since_close=3)
    light = traffic_light(m, "cliente", has_method=True, thresholds=custom)
    assert light.color == "rojo"


def test_approximate_date_says_so() -> None:
    """When close date is approximate, the reason notes it."""
    m = make_metrics(days_since_close=3, close_is_approximate=True)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "verde"
    assert any("fecha aproximada" in r for r in light.reasons)


def test_all_fixture_cases_match_traffic_light() -> None:
    """Verifies traffic_light gives the exact color and expected reasons from tests.esperados."""
    from datetime import timedelta

    from ego.github import Commit
    from ego.metrics import compute_metrics
    from tests.esperados import CASES, NOW, RD, VIVO_DIR
    from tests.test_metrics import make_status, text_of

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
        light = traffic_light(m, expected.kind, has_method=True, thresholds=DEFAULT_THRESHOLDS)
        assert light.color == expected.color, (
            f"case {case} color mismatch: got {light.color}, want {expected.color}"
        )
        for exp_r in expected.reasons:
            assert any(exp_r in r for r in light.reasons), (
                f"case {case} expected reason fragment {exp_r!r} in {light.reasons}"
            )
        if expected.color is None:
            assert light.missing is not None
        else:
            assert light.missing is None
