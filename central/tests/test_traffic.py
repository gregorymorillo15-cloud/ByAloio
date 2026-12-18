"""Tests for traffic light calculation and storage (fase 2, paso 8; spec §2.2, D-0044, D-0157).

ANBU 4: tests written first before creating ego/traffic.py. Second round on 2026-11-05 (review of the
steps built with Gemini, D-0184 and D-0185): fixed reasons, FALTA never green, approximate date in every
reason that counts days.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from typing import Literal

import pytest

from ego.config import Kind, Thresholds
from ego.db import open_db, save_light
from ego.github import Commit
from ego.metrics import ProjectMetrics, TestsState, compute_metrics
from ego.status_file import Billing, Missing
from ego.traffic import Light, traffic_light
from tests.esperados import CASES, NOW, RD, VIVO_DIR
from tests.test_metrics import (
    NO_CLOSED_TASKS,
    NO_ESTADO,
    NO_PLAN,
    NOT_READ,
    PLAN_CHANGE_IN_FUTURE,
    UNDATED_WITHOUT_PLAN_CHANGE,
    WAIT_IN_FUTURE,
    make_status,
    text_of,
)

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


def light_from_text(
    plan_text: str | None,
    *,
    kind: Kind = "cliente",
    estado_text: str | None = "- **Esperando del cliente:** nada\n",
    plan_changed_at: datetime | None = None,
    commits: int = 0,
    github_sha: str = "abc1234",
) -> Light:
    """The whole path of steps 7 and 8: plan and ESTADO text in, light out (now fixed: NOW)."""
    status = make_status(
        github_sha=github_sha,
        commits_30d=tuple(Commit(f"sha{i}", NOW - timedelta(hours=2), f"m{i}") for i in range(commits)),
    )
    m = compute_metrics(
        plan_text=plan_text,
        estado_text=estado_text,
        status=status,
        kind=kind,
        plan_changed_at=plan_changed_at,
        now=NOW,
        tz=RD,
    )
    return traffic_light(m, kind, has_method=True, thresholds=DEFAULT_THRESHOLDS)


def wait_missing(reason: str) -> str:
    return f"sin dato de la espera del cliente ({reason})"


def changes_missing(reason: str) -> str:
    return f"sin dato de los cambios de la semana ({reason})"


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
    assert light.reasons == ("6 días quieto",)


def test_own_product_gap_is_yellow() -> None:
    """For an own product, 8 days is yellow (between green_days=5 and red_own_days=14)."""
    m = make_metrics(days_since_close=8)
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == ("sin tarea cerrada en 5 días (8 días)",)


def test_red_own_fifteen_days() -> None:
    """For an own product, 15 days is red (more than red_own_days=14)."""
    m = make_metrics(days_since_close=15)
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert light.reasons == ("15 días quieto",)


def test_spinning_agent_yellow() -> None:
    """6 changes in 7 days and 0 closed tasks is yellow."""
    m = make_metrics(days_since_close=2, changes_7d=6, closed_7d=0)
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == ("6 cambios y ninguna tarea cerrada en la semana",)


def test_client_wait_over_72_hours() -> None:
    """73 hours waiting for client is yellow; 72 hours exact is not."""
    m72 = make_metrics(days_since_close=2, wait_hours=72)
    light72 = traffic_light(m72, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light72.color == "verde"

    m73 = make_metrics(days_since_close=2, wait_hours=73)
    light73 = traffic_light(m73, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light73.color == "amarillo"
    assert light73.reasons == ("73 horas esperando al cliente",)


def test_worst_color_wins_with_all_reasons() -> None:
    """The example of D-0157 point 7, word for word and in order:
    «rojo: 6 días quieto; además, 80 horas esperando al cliente» (M12)."""
    m = make_metrics(days_since_close=6, wait_hours=80)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert light.reasons == ("6 días quieto", "80 horas esperando al cliente")
    assert f"{light.color}: " + "; además, ".join(light.reasons) == (
        "rojo: 6 días quieto; además, 80 horas esperando al cliente"
    )


def test_no_closed_tasks_yet() -> None:
    """A plan with no closed tasks gives yellow with specific reason (precisión 4).

    Changed by ANBU 4 on 2026-11-05: it goes through compute_metrics instead of building the FALTA by
    hand, so it holds whatever way the fix marks this case (M2: not by searching a phrase).
    """
    light = light_from_text("### Fase 1\n- [ ] tarea abierta\n", kind="propio")
    assert light.color == "amarillo"
    assert light.reasons == (NO_CLOSED_TASKS,)
    assert light.missing is None


def test_other_falta_mentioning_the_phrase_is_not_yellow() -> None:
    """M2: the color does not come from searching words in the reason. Another FALTA whose text happens
    to hold «todavía no hay tareas cerradas» has no color."""
    reason = "no hay PLAN.md (y por eso todavía no hay tareas cerradas en el plan)"
    m = make_metrics(days_since_close=Missing(reason))
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color is None
    assert light.missing == reason


def test_no_plan_is_falta_without_color() -> None:
    """A missing PLAN.md gives color=None and its reason, without «FALTA: » (M1; esperados.py says so)."""
    m = make_metrics(days_since_close=Missing(NO_PLAN))
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color is None
    assert light.missing == NO_PLAN
    assert light.reasons == ()


def test_no_plan_end_to_end_has_no_double_falta() -> None:
    """M1: from text to light, the missing reason never says «FALTA» (the report adds it once)."""
    light = light_from_text(None)
    assert light.color is None
    assert light.missing == NO_PLAN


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


@pytest.mark.parametrize(
    ("changes", "metrics", "kind", "color", "reasons"),
    [
        # yellow_changes: 3 changes and nothing closed is green by default, yellow with 2
        ({"yellow_changes": 2}, {"changes_7d": 3, "closed_7d": 0}, "propio", "amarillo",
         ("3 cambios y ninguna tarea cerrada en la semana",)),
        # yellow_client_wait_hours: 30 hours is green by default, yellow with 24
        ({"yellow_client_wait_hours": 24}, {"wait_hours": 30}, "cliente", "amarillo",
         ("30 horas esperando al cliente",)),
        # red_own_days: 8 days of an own product is yellow by default, red with 7
        ({"red_own_days": 7}, {"days_since_close": 8}, "propio", "rojo", ("8 días quieto",)),
        # red_client_days: 6 days of a client is red by default, yellow with 10 (the gap of D-0157)
        ({"red_client_days": 10}, {"days_since_close": 6}, "cliente", "amarillo",
         ("sin tarea cerrada en 5 días (6 días)",)),
        # green_days: 4 days is green by default; with 3 it is the gap, and the reason says 3
        ({"green_days": 3, "red_client_days": 10}, {"days_since_close": 4}, "cliente", "amarillo",
         ("sin tarea cerrada en 3 días (4 días)",)),
    ],
)  # fmt: skip
def test_every_threshold_comes_from_config(
    changes: dict[str, int],
    metrics: dict[str, int],
    kind: Kind,
    color: str,
    reasons: tuple[str, ...],
) -> None:
    """M12: each of the five thresholds, not only the days, changes the color when it changes."""
    values = {
        "green_days": 5,
        "yellow_changes": 5,
        "yellow_client_wait_hours": 72,
        "red_client_days": 5,
        "red_own_days": 14,
    }
    m = make_metrics(**metrics)  # type: ignore[arg-type]
    default = traffic_light(m, kind, has_method=True, thresholds=Thresholds(**values))
    custom = traffic_light(m, kind, has_method=True, thresholds=Thresholds(**{**values, **changes}))
    assert default.color != custom.color
    assert custom.color == color
    assert custom.reasons == reasons


def test_approximate_date_says_so() -> None:
    """When close date is approximate, the reason notes it.

    Changed by ANBU 4 on 2026-12-18 (D-0186 point 1): an approximate date is never green; the best color
    is yellow with «fecha aproximada» (it was green).
    """
    m = make_metrics(days_since_close=3, close_is_approximate=True)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == ("fecha aproximada",)
    assert light.missing is None


@pytest.mark.parametrize("kind", ["cliente", "propio"])
@pytest.mark.parametrize("days", [0, 1, 5])
def test_approximate_date_is_never_green(kind: Kind, days: int) -> None:
    """D-0186 point 1 (crítico of ANBU 10): with an approximate close, even today or on the fifth day, the
    color is yellow with «fecha aproximada», for clients and own products."""
    m = make_metrics(days_since_close=days, close_is_approximate=True)
    light = traffic_light(m, kind, has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == ("fecha aproximada",)


def test_exact_date_on_the_fifth_day_is_still_green() -> None:
    """D-0186 point 1 only touches approximate dates: a written date 5 days ago stays green."""
    m = make_metrics(days_since_close=5, close_is_approximate=False)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "verde"
    assert light.reasons == ()


def test_approximate_red_says_so() -> None:
    """A1 (D-0157 point 2): red with approximate days says «fecha aproximada» in its reason."""
    m = make_metrics(days_since_close=6, close_is_approximate=True)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert light.reasons == ("6 días quieto (fecha aproximada)",)


def test_approximate_yellow_says_so() -> None:
    """A1: the yellow gap with approximate days says «fecha aproximada» too."""
    m = make_metrics(days_since_close=8, close_is_approximate=True)
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == ("sin tarea cerrada en 5 días (8 días, fecha aproximada)",)


def test_approximate_red_with_other_reasons_marks_only_the_days() -> None:
    """A1: only the reason that counts days carries the mark; the hours of the wait are exact."""
    m = make_metrics(days_since_close=6, close_is_approximate=True, wait_hours=80)
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert light.reasons == ("6 días quieto (fecha aproximada)", "80 horas esperando al cliente")


def test_undated_boxes_without_plan_change_are_falta_without_color() -> None:
    """A2: done boxes without date and without the date of the plan change: no color, its own reason
    (never the false «todavía no hay tareas cerradas»)."""
    light = light_from_text("### Fase 1\n- [x] tarea vieja sin fecha\n- [ ] abierta\n")
    assert light.color is None
    assert light.reasons == ()
    assert light.missing == UNDATED_WITHOUT_PLAN_CHANGE


def test_wait_falta_is_never_green() -> None:
    """Semáforo falso 1 and M11 (D-0185 point 1): a wait in FALTA gives yellow saying what is missing."""
    m = make_metrics(days_since_close=2, wait_hours=Missing(WAIT_IN_FUTURE))
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == (wait_missing(WAIT_IN_FUTURE),)
    assert light.missing is None


def test_changes_falta_is_never_green() -> None:
    """D-0185 point 1: changes of GitHub not read give yellow saying what is missing."""
    m = make_metrics(days_since_close=2, changes_7d=Missing(NOT_READ))
    light = traffic_light(m, "propio", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == (changes_missing(NOT_READ),)


def test_red_still_wins_over_missing_data() -> None:
    """D-0185 point 1: red still wins, and the missing data is said as one more reason."""
    m = make_metrics(days_since_close=6, wait_hours=Missing(WAIT_IN_FUTURE), changes_7d=Missing(NOT_READ))
    light = traffic_light(m, "cliente", has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "rojo"
    assert light.reasons == (
        "6 días quieto",
        changes_missing(NOT_READ),
        wait_missing(WAIT_IN_FUTURE),
    )


def test_no_estado_end_to_end_is_yellow() -> None:
    """A3 + D-0185 point 1: without ESTADO.md a project with a task closed yesterday is not green."""
    light = light_from_text("### Fase 1\n- [x] tarea · 2026-11-03\n", estado_text=None)
    assert light.color == "amarillo"
    assert light.reasons == (wait_missing(NO_ESTADO),)


def test_future_wait_end_to_end_is_yellow() -> None:
    """Semáforo falso 1, from the text: a wait dated tomorrow is not green."""
    estado = "- **Esperando del cliente:** algo · desde 2026-11-05 10:00\n"
    light = light_from_text("### Fase 1\n- [x] tarea · 2026-11-03\n", estado_text=estado)
    assert light.color == "amarillo"
    assert light.reasons == (wait_missing(WAIT_IN_FUTURE),)


def test_no_closed_tasks_yet_still_says_missing_data() -> None:
    """D-0157 point 7: every reason is said; the yellow of «no closed tasks» also tells what is missing."""
    light = light_from_text("### Fase 1\n- [ ] abierta\n", kind="propio", github_sha="")
    assert light.color == "amarillo"
    assert light.reasons == (NO_CLOSED_TASKS, changes_missing(NOT_READ))


def test_approximate_close_in_week_is_not_a_closed_task() -> None:
    """D-0186 point 1 and (e): an approximate close yesterday is not a closed task of the week. With 6
    changes it says «ninguna tarea cerrada en la semana» and «fecha aproximada»; never green.

    Changed by ANBU 4 on 2026-12-18: it was `test_approximate_close_in_week_is_not_spinning` (M4), which
    expected green because the approximate close counted as one closed task; D-0186 (e) takes that out.
    """
    light = light_from_text(
        "### Fase 1\n- [x] tarea vieja sin fecha\n- [ ] abierta\n",
        plan_changed_at=datetime(2026, 11, 3, 16, 0, tzinfo=RD),
        commits=6,
    )
    assert light.color == "amarillo"
    assert "6 cambios y ninguna tarea cerrada en la semana" in light.reasons
    assert "fecha aproximada" in light.reasons
    assert light.missing is None


def test_end_to_end_undated_plan_with_change_and_many_commits() -> None:
    """M12: plan without dates, its change on GitHub 8 days ago and 5 changes this week. The week has
    no closed task (the approximate close is older), so it spins: yellow with both reasons in order."""
    light = light_from_text(
        "### Fase 1\n- [x] tarea vieja sin fecha\n- [x] otra vieja\n- [ ] abierta\n",
        kind="propio",
        plan_changed_at=datetime(2026, 10, 27, 10, 0, tzinfo=RD),
        commits=5,
    )
    assert light.color == "amarillo"
    assert light.reasons == (
        "5 cambios y ninguna tarea cerrada en la semana",
        "sin tarea cerrada en 5 días (8 días, fecha aproximada)",
    )


def test_end_to_end_dated_and_undated_boxes_no_false_red() -> None:
    """D-0184 point 2 (semáforo falso 2): an old written date (30 days) and a recent plan change do not
    give a false red of 30 days: the latest wins, marked «aproximada».

    Changed by ANBU 4 on 2026-12-18 (D-0186 point 1): yellow with «fecha aproximada», never green.
    """
    light = light_from_text(
        "### Fase 1\n- [x] con fecha · 2026-10-05\n- [x] sin fecha\n- [ ] abierta\n",
        plan_changed_at=datetime(2026, 11, 2, 15, 0, tzinfo=RD),
    )
    assert light.color == "amarillo"
    assert light.reasons == ("fecha aproximada",)


def test_mixed_boxes_without_plan_change_are_falta_without_color() -> None:
    """D-0186 (a) (alto A4 of ANBU 5): boxes with and without date and no date of the plan change give
    FALTA without color, never the written date (it was a false red of 30 days)."""
    light = light_from_text("### Fase 1\n- [x] con fecha · 2026-10-05\n- [x] sin fecha\n- [ ] abierta\n")
    assert light.color is None
    assert light.reasons == ()
    assert light.missing == UNDATED_WITHOUT_PLAN_CHANGE


def _estado(wait_value: str) -> str:
    return f"- **Esperando del cliente:** {wait_value}\n- **Próximo cobro (solo clientes):** no aplica\n"


DONE_YESTERDAY = "### Fase 1\n- [x] tarea · 2026-11-03\n- [ ] abierta\n"


@pytest.mark.parametrize(
    ("label", "estado_text"),
    [
        ("mal escrita", _estado("las fotos del menú desde el lunes")),
        ("fecha mala", _estado("las fotos · desde ayer en la tarde")),
        ("fecha que no existe", _estado("las fotos · desde 2026-02-30 10:00")),
        ("en el futuro", _estado("las fotos · desde 2026-11-05 10:00")),
        ("vacía", _estado("")),
        ("sin ESTADO.md", None),
    ],
)
def test_own_product_wait_problems_are_yellow(label: str, estado_text: str | None) -> None:
    """D-0186 (b): in an own product only a missing «Esperando del cliente» line is ignored; a line badly
    written, dated in the future, or no ESTADO.md at all give yellow with what is missing."""
    light = light_from_text(DONE_YESTERDAY, kind="propio", estado_text=estado_text)
    assert light.color == "amarillo", label
    assert any(reason.startswith("sin dato de la espera del cliente") for reason in light.reasons), label


def test_own_product_without_wait_line_is_still_green() -> None:
    """D-0186 (b): an own product whose ESTADO.md has no «Esperando del cliente» line is not missing a
    datum (the «vacio» case of the table of step 4): with a task closed yesterday it stays green."""
    estado = "# Estado\n\n- **Próximo cobro (solo clientes):** no aplica\n"
    light = light_from_text(DONE_YESTERDAY, kind="propio", estado_text=estado)
    assert light.color == "verde"
    assert light.reasons == ()


def test_no_wait_line_is_a_named_constant() -> None:
    """D-0186 (b): «no está la línea» is a constant of status_file.py, compared by value, never by
    searching words in the reason (as NO_CLOSED_TASKS, M2). Name chosen by ANBU 4: `NO_WAIT_LINE`."""
    from ego import status_file

    constant = getattr(status_file, "NO_WAIT_LINE", None)
    assert isinstance(constant, Missing)
    assert status_file.parse_wait("# Estado sin la línea\n", RD) == constant


# A text only the project wrote: it must never reach the database of Ego (D-0186 point 2, ISO 27701).
PROJECT_TEXT = "Cédula de Doña Ejemplo 000-1111111-2"
FIXED_WAIT_PHRASE = "la línea «Esperando del cliente» no se entiende"


@pytest.mark.parametrize(
    "wait_value",
    [
        f"{PROJECT_TEXT} · desde el lunes temprano",  # bad date form: the reason used to copy the line
        f"{PROJECT_TEXT} · desde 2026-02-30 10:00",  # date that does not exist: it used to copy the date
    ],
)
@pytest.mark.parametrize("kind", ["cliente", "propio"])
def test_saved_light_keeps_only_fixed_wait_phrases(wait_value: str, kind: Kind, tmp_path: Path) -> None:
    """D-0186 point 2 (ANBU 9 medio 2, ANBU 5 M14): the reason of the light, and what is saved in the
    database, carries the fixed phrase of the wait, never a copy of the project's line. The detail goes to
    the notes of the project, shown only in the report of the moment."""
    plan = DONE_YESTERDAY
    estado = _estado(wait_value)
    status = make_status()
    m = compute_metrics(
        plan_text=plan, estado_text=estado, status=status, kind=kind, plan_changed_at=None, now=NOW, tz=RD
    )
    light = traffic_light(m, kind, has_method=True, thresholds=DEFAULT_THRESHOLDS)
    assert light.color == "amarillo"
    assert light.reasons == (wait_missing(FIXED_WAIT_PHRASE),)
    for copied in (PROJECT_TEXT, "2026-02-30", "lunes"):
        assert all(copied not in reason for reason in light.reasons)
    assert any(PROJECT_TEXT in note for note in m.notes), "the detail goes to the notes of the project"

    conn: sqlite3.Connection = open_db(tmp_path / "ego.sqlite")
    save_light(conn, "demo", light, "2026-11-04T19:00:00-04:00")
    conn.commit()
    conn.close()
    stored = (tmp_path / "ego.sqlite").read_bytes()
    for copied in (PROJECT_TEXT, "000-1111111-2", "2026-02-30", "lunes temprano"):
        assert copied.encode("utf-8") not in stored, copied
    conn = open_db(tmp_path / "ego.sqlite")
    (reason,) = conn.execute("SELECT reason FROM traffic_lights").fetchone()
    assert FIXED_WAIT_PHRASE in reason


def test_plan_change_in_future_is_not_green() -> None:
    """Menor: a plan change dated in the future gives no negative days and no green: FALTA, no color."""
    light = light_from_text(
        "### Fase 1\n- [x] tarea vieja sin fecha\n",
        plan_changed_at=datetime(2026, 11, 6, 10, 0, tzinfo=RD),
    )
    assert light.color is None
    assert light.missing == PLAN_CHANGE_IN_FUTURE


def _fixture_light(case: str) -> Light:
    expected = CASES[case]
    base = VIVO_DIR / "proyectos" / case
    plan_path = base / "PLAN.md"
    estado_path = base / "ESTADO.md"
    plan_text = text_of(plan_path) if plan_path.exists() else None
    estado_text = text_of(estado_path) if estado_path.exists() else None
    commits = tuple(Commit(f"sha{i}", NOW - timedelta(days=1), f"msg{i}") for i in range(expected.changes_7d))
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
    return traffic_light(m, expected.kind, has_method=True, thresholds=DEFAULT_THRESHOLDS)


def test_all_fixture_cases_match_traffic_light() -> None:
    """Verifies traffic_light gives the exact color, the expected reasons in their order (esperados.py
    says «in this order», M12) and the exact missing reason."""
    for case, expected in CASES.items():
        light = _fixture_light(case)
        assert light.color == expected.color, (
            f"case {case} color mismatch: got {light.color}, want {expected.color}"
        )
        assert len(light.reasons) == len(expected.reasons), f"case {case}: {light.reasons}"
        for exp_r, got in zip(expected.reasons, light.reasons, strict=True):
            assert exp_r in got, f"case {case} expected reason fragment {exp_r!r} in {got!r}"
        assert light.missing == expected.missing, f"case {case} missing: {light.missing!r}"


@pytest.mark.parametrize("case", ["cliente-quieto", "propio-hueco", "propio-vueltas"])
def test_saved_light_matches_table_of_step_4(case: str, tmp_path: Path) -> None:
    """M12: with several reasons, save_light keeps the text of the table of step 4, word for word."""
    conn: sqlite3.Connection = open_db(tmp_path / "ego.sqlite")
    save_light(conn, case, _fixture_light(case), "2026-11-04T19:00:00-04:00")
    color, reason = conn.execute("SELECT color, reason FROM traffic_lights").fetchone()
    assert f"{color}: {reason}" == CASES[case].table_text
