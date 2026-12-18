"""Known answers of the fixture repository (fase 2, paso 4; comprobación 1 of the spec).

The values are the table of step 4 of `docs/planes/2026-11-02-fase-2.md`, written down once so
steps 5 to 10 compare against the same constants. Why each case gives its result is explained in
`tests/casos/vivo/proyectos/<case>/LEEME.md`. If a fixture file changes, change it here too.

The folder is `casos`, not `datos`: `central/.gitignore` and `test_no_secrets` skip every `datos/`.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Literal

from ego.config import Kind

DATA_DIR = Path(__file__).resolve().parent / "casos"
VIVO_DIR = DATA_DIR / "vivo"  # same shape as the `estado-vivo` branch of the brain
BRAIN_DIR = DATA_DIR / "cerebro"  # fake `CLAUDE.md` and `clientes/README.md` for the goals

RD = timezone(timedelta(hours=-4))
NOW = datetime(2026, 11, 4, 19, 0, tzinfo=RD)  # fixed "now" of the whole phase: Wednesday, 19:00 RD
FIXTURE_OWNER = "aloio-pruebas"  # GitHub owner used for the fake project repositories (never contacted)


@dataclass(frozen=True)
class Expected:
    """Inputs and known results of one fixture case. `None` in a result means FALTA."""

    kind: Kind
    files: tuple[str, ...]  # files in the folder besides LEEME.md
    live_sha: str  # short sha written in its vivo.md
    # Inputs that live on GitHub, not in estado-vivo:
    changes_7d: int  # commits in the last 7 days
    plan_changed_at: datetime | None  # last change of docs/PLAN.md; only asked when a done box has no date
    # Results (table of step 4):
    color: Literal["verde", "amarillo", "rojo"] | None
    reasons: tuple[str, ...]  # pieces the reasons must say, in this order
    days_since_close: int | None
    close_is_approximate: bool
    phase_percent: int | None
    billing: str  # what is shown: the text as written, "no aplica" or "FALTA"
    billing_days: int | None
    strange_dates: tuple[str, ...]  # dates that must be ignored, each one with its note
    missing: str | None  # FALTA without color
    table_text: str  # the result column of the plan, word for word


WITH_PLAN = ("ESTADO.md", "PLAN.md", "vivo.md")

CASES: dict[str, Expected] = {
    "cliente-al-dia": Expected(
        kind="cliente",
        files=WITH_PLAN,
        live_sha="a1d1a01",
        changes_7d=3,
        plan_changed_at=None,
        color="verde",
        reasons=(),
        days_since_close=2,
        close_is_approximate=False,
        phase_percent=60,
        billing="segundo 50 % · 300 USD · 2026-11-13",
        billing_days=9,
        strange_dates=(),
        missing=None,
        table_text="verde; 2 días; 60 %; cobro en 9 días",
    ),
    "cliente-quieto": Expected(
        kind="cliente",
        files=WITH_PLAN,
        live_sha="b2e2b02",
        changes_7d=1,
        plan_changed_at=None,
        color="rojo",
        reasons=("6 días", "80 horas esperando al cliente"),
        days_since_close=6,
        close_is_approximate=False,
        phase_percent=50,
        billing="entrega final · 450 USD · 2026-11-20",
        billing_days=16,
        strange_dates=(),
        missing=None,
        table_text="rojo: 6 días quieto; además, 80 horas esperando al cliente",
    ),
    "propio-hueco": Expected(
        kind="propio",
        files=WITH_PLAN,
        live_sha="c3f3c03",
        changes_7d=2,
        plan_changed_at=None,
        color="amarillo",
        reasons=("sin tarea cerrada en 5 días",),
        days_since_close=8,
        close_is_approximate=False,
        phase_percent=50,
        billing="no aplica",
        billing_days=None,
        strange_dates=(),
        missing=None,
        table_text="amarillo: sin tarea cerrada en 5 días (8 días)",
    ),
    "propio-vueltas": Expected(
        kind="propio",
        files=WITH_PLAN,
        live_sha="d4a4d04",
        changes_7d=6,
        plan_changed_at=None,
        color="amarillo",
        reasons=("6 cambios", "sin tarea cerrada en 5 días"),
        days_since_close=9,
        close_is_approximate=False,
        phase_percent=40,
        billing="no aplica",
        billing_days=None,
        strange_dates=(),
        missing=None,
        table_text=(
            "amarillo: 6 cambios y ninguna tarea cerrada en la semana; "
            "además, sin tarea cerrada en 5 días (9 días)"
        ),
    ),
    "vacio": Expected(
        kind="propio",
        files=WITH_PLAN,
        live_sha="e5b5e05",
        changes_7d=1,
        plan_changed_at=None,
        color="amarillo",
        reasons=("todavía no hay tareas cerradas en el plan",),
        days_since_close=None,
        close_is_approximate=False,
        phase_percent=None,
        billing="no aplica",
        billing_days=None,
        strange_dates=(),
        missing=None,
        table_text=(
            "amarillo (todavía no hay tareas cerradas); porcentaje FALTA (plan sin casillas); "
            "cobro: no aplica"
        ),
    ),
    "fechas-raras": Expected(
        kind="cliente",
        files=WITH_PLAN,
        live_sha="f6c6f06",
        changes_7d=2,
        plan_changed_at=datetime(2026, 11, 1, 11, 0, tzinfo=RD),
        # Changed by ANBU 4 on 2026-12-18 (D-0186 point 1): an approximate date is never green; the best
        # color is yellow with «fecha aproximada». It was «verde» in the table of step 4.
        color="amarillo",
        reasons=("fecha aproximada",),
        days_since_close=3,
        close_is_approximate=True,
        phase_percent=80,
        billing="FALTA",
        billing_days=None,
        strange_dates=("2026-02-30", "30-10-2026", "2026-12-25"),
        missing=None,
        table_text="cuentan como sin fecha, con su nota; fecha aproximada desde GitHub",
    ),
    "sin-plan": Expected(
        kind="cliente",
        files=("ESTADO.md", "vivo.md"),
        live_sha="a7d7a07",
        changes_7d=1,
        plan_changed_at=None,
        color=None,
        reasons=(),
        days_since_close=None,
        close_is_approximate=False,
        phase_percent=None,
        billing="primer 50 % · 280 USD · 2026-11-10",
        billing_days=6,
        strange_dates=(),
        missing="no hay PLAN.md",
        table_text="sin color: «FALTA: no hay PLAN.md»",
    ),
}


@dataclass(frozen=True)
class ExpectedGoal:
    clients: int
    deadline: date
    days_left: int  # from NOW
    achieved: bool  # with PAID_DATES


GOALS = (
    ExpectedGoal(1, date(2026, 11, 25), 21, True),
    ExpectedGoal(3, date(2027, 1, 24), 81, False),
    ExpectedGoal(5, date(2027, 4, 26), 173, False),
)
PAID_DATES = (date(2026, 10, 15), date(2026, 11, 3))  # valid rows of «Clientes pagados»
BAD_PAYMENT_DATES = ("2026-02-30",)  # not counted, each one with its note
DIAGNOSTICS = 3  # rows of «Diagnósticos pagados»; never added to the paid clients
TEST_MODE_PAID = "FALTA (modo pruebas: no se leen los clientes)"
