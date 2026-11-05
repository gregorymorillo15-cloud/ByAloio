"""Tests for business goals and client payments counting (fase 2, paso 9; D-0157, D-0158).

Written first by ANBU 4 to verify failures before implementation.
Reviewed by ANBU 5 (coverage, pure functions) and ANBU 9 (security & privacy:
no client names or money figures leaked in notes/logs).
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from pathlib import Path

import pytest

from ego.goals import (
    Goal,
    diagnostics_count,
    goal_progress,
    paid_clients,
    paid_notes,
    parse_goals,
)
from ego.status_file import Missing
from tests.esperados import (
    BAD_PAYMENT_DATES,
    BRAIN_DIR,
    DIAGNOSTICS,
    GOALS,
    NOW,
    PAID_DATES,
    TEST_MODE_PAID,
)

FIXTURE_CLAUDE = BRAIN_DIR / "CLAUDE.md"
FIXTURE_CLIENTES = BRAIN_DIR / "clientes" / "README.md"
REAL_CLAUDE = Path(__file__).resolve().parents[2] / "CLAUDE.md"
TODAY = NOW.date()  # 2026-11-04

# Spanish notes and reasons the fix must use word for word (ANBU 4, 2026-11-05). A note never copies a
# cell of the table: it says the row number (ANBU 9 medio 1, D-0184 point 4).
BAD_DATE_NOTE = "la fila {} de clientes pagados no tiene una fecha de pago válida (no se cuenta)"
INCOMPLETE_NOTE = "la fila {} de clientes pagados está incompleta (no se cuenta)"
FUTURE_NOTE = "la fila {} de clientes pagados tiene una fecha de pago en el futuro (no se cuenta)"
NO_DATE_COLUMN = "la tabla de clientes pagados no tiene la columna «Fecha de pago»"
GOAL_PART_NOT_UNDERSTOOD = "la línea de metas en CLAUDE.md tiene una parte que no se entiende"
HEADER = "## Clientes pagados\n\n| Cliente | Proyecto | Fecha de pago | Monto (USD) |\n|---|---|---|---|\n"


def notes_on(readme: str | None, test_mode: bool = False) -> tuple[str, ...]:
    """paid_notes with today's date: a payment dated after today leaves a note (D-0184 point 4).

    The keyword `today` is new in the fix; it is called through a loose type until it exists.
    """
    call: Callable[..., tuple[str, ...]] = paid_notes
    return call(readme, test_mode=test_mode, today=TODAY)


def test_goals_from_claude_md() -> None:
    """The real line from CLAUDE.md gives the three goals with their deadlines.

    It reads the real `CLAUDE.md` of the brain on purpose: if Gregory rewrites the goals line in a way
    Ego no longer understands, this test fails the same day instead of Ego going quiet.
    """
    fixture_text = FIXTURE_CLAUDE.read_text(encoding="utf-8")
    goals = parse_goals(fixture_text)
    assert not isinstance(goals, Missing)
    assert len(goals) == 3
    assert goals == (
        Goal(clients=1, deadline=date(2026, 11, 25)),
        Goal(clients=3, deadline=date(2027, 1, 24)),
        Goal(clients=5, deadline=date(2027, 4, 26)),
    )

    real_text = REAL_CLAUDE.read_text(encoding="utf-8")
    real_goals = parse_goals(real_text)
    assert real_goals == goals


def test_goals_line_changed_is_falta() -> None:
    """If the goals line cannot be understood or is missing, returns Missing (no memorized goals)."""
    assert isinstance(parse_goals(""), Missing)
    assert isinstance(parse_goals("# No goals here"), Missing)
    assert isinstance(parse_goals("- **Meta:** ser la mejor empresa de RD"), Missing)
    assert isinstance(parse_goals("- **Meta:** 1 cliente antes del 99-xyz-2026"), Missing)
    assert isinstance(parse_goals("- **Meta:** 1 cliente antes del 31-abr-2026"), Missing)
    assert isinstance(parse_goals("- **Meta:** 0 clientes antes del 25-nov-2026"), Missing)


def test_goals_with_iso_date() -> None:
    """Goals written with ISO date AAAA-MM-DD are parsed correctly."""
    text = "- **Meta:** 1 cliente antes del 2026-11-25."
    goals = parse_goals(text)
    assert goals == (Goal(clients=1, deadline=date(2026, 11, 25)),)

    # _parse_date edge cases
    from ego.goals import _parse_date

    assert _parse_date("invalid-format") is None
    assert _parse_date("2026-02-30") is None  # invalid ISO date


def test_days_left() -> None:
    """Days left to each goal are computed from today's calendar date."""
    goals = (
        Goal(clients=1, deadline=date(2026, 11, 25)),
        Goal(clients=3, deadline=date(2027, 1, 24)),
        Goal(clients=5, deadline=date(2027, 4, 26)),
    )
    today = NOW.date()  # 2026-11-04
    progress = goal_progress(goals, (), today)
    assert not isinstance(progress, Missing)
    assert [p.days_left for p in progress] == [21, 81, 173]
    for p, expected in zip(progress, GOALS, strict=True):
        assert p.goal.clients == expected.clients
        assert p.goal.deadline == expected.deadline
        assert p.days_left == expected.days_left


def test_goal_passed() -> None:
    """A passed deadline results in negative days left ('venció hace N días')."""
    goal = Goal(clients=1, deadline=date(2026, 11, 25))
    progress = goal_progress((goal,), (), date(2026, 11, 30))
    assert not isinstance(progress, Missing)
    assert progress[0].days_left == -5


def test_paid_table_counts_rows() -> None:
    """Valid rows in Clientes pagados count toward goals according to payment date."""
    text = FIXTURE_CLIENTES.read_text(encoding="utf-8")
    paid = paid_clients(text, test_mode=False)
    assert not isinstance(paid, Missing)
    assert paid == PAID_DATES  # (2026-10-15, 2026-11-03)

    goals = (
        Goal(clients=1, deadline=date(2026, 11, 25)),
        Goal(clients=3, deadline=date(2027, 1, 24)),
        Goal(clients=5, deadline=date(2027, 4, 26)),
    )
    progress = goal_progress(goals, paid, NOW.date())
    assert not isinstance(progress, Missing)
    assert progress[0].achieved is True  # 2 payments <= 2026-11-25 >= 1 required
    assert progress[1].achieved is False  # 2 payments < 3 required
    assert progress[2].achieved is False  # 2 payments < 5 required


def test_empty_table_is_zero() -> None:
    """An existing table without rows returns an empty tuple (0 count)."""
    table = "## Clientes pagados\n\n| Cliente | Proyecto | Fecha de pago | Monto (USD) |\n|---|---|---|---|\n"
    paid = paid_clients(table, test_mode=False)
    assert not isinstance(paid, Missing)
    assert paid == ()

    goals = (Goal(clients=1, deadline=date(2026, 11, 25)),)
    progress = goal_progress(goals, paid, NOW.date())
    assert not isinstance(progress, Missing)
    assert progress[0].achieved is False


def test_no_table_is_falta() -> None:
    """Without the Clientes pagados table or without README, returns Missing."""
    assert isinstance(paid_clients("Sin clientes registrados todavía.", test_mode=False), Missing)
    assert isinstance(paid_clients(None, test_mode=False), Missing)


def test_test_mode_is_falta() -> None:
    """In test mode, client data is never read (returns Missing)."""
    text = FIXTURE_CLIENTES.read_text(encoding="utf-8")
    res_paid = paid_clients(text, test_mode=True)
    assert isinstance(res_paid, Missing)
    assert res_paid.reason == TEST_MODE_PAID

    res_diag = diagnostics_count(text, test_mode=True)
    assert isinstance(res_diag, Missing)
    assert res_diag.reason == TEST_MODE_PAID

    goals = (Goal(clients=1, deadline=date(2026, 11, 25)),)
    progress = goal_progress(goals, res_paid, NOW.date())
    assert not isinstance(progress, Missing)
    assert progress[0].achieved == res_paid


def test_bad_payment_date_not_counted() -> None:
    """A row with an impossible date is omitted and leaves a note without leaking client data."""
    text = FIXTURE_CLIENTES.read_text(encoding="utf-8")
    paid = paid_clients(text, test_mode=False)
    assert not isinstance(paid, Missing)
    for bad in BAD_PAYMENT_DATES:
        assert all(p.strftime("%Y-%m-%d") != bad for p in paid)

    # Changed by ANBU 4 on 2026-11-05: the note no longer copies the cell «2026-02-30»; it says the row
    # (ANBU 9 medio 1, D-0184 point 4). The bad date is the third row of the fixture table.
    notes = notes_on(text)
    assert notes == (BAD_DATE_NOTE.format(3),)

    # ANBU 9 security/privacy check: no client names or money figures in notes
    assert "Mueblería" not in notes[0]
    assert "Caoba" not in notes[0]
    assert "450" not in notes[0]

    # In test mode or None, paid_notes returns empty tuple
    assert notes_on(text, test_mode=True) == ()
    assert notes_on(None) == ()
    assert notes_on("Sin tabla") == ()

    # Incomplete row: fewer cells than the header. Changed by ANBU 4 on 2026-11-05: the table keeps
    # its «Fecha de pago» header (M7: a table without it is FALTA, see test_table_without_date_column).
    incomplete_table = HEADER + "| Solo dos | columnas |\n"
    assert paid_clients(incomplete_table, test_mode=False) == ()
    assert notes_on(incomplete_table) == (INCOMPLETE_NOTE.format(1),)

    # Table without separator is Missing
    no_sep = "## Clientes pagados\n\n| Cliente | Proyecto | Fecha | Monto |\n| A | B | 2026-11-01 | 100 |\n"
    assert isinstance(paid_clients(no_sep, test_mode=False), Missing)


def test_diagnostics_apart() -> None:
    """Diagnostics count is tracked separately and does not increase paid clients."""
    text = FIXTURE_CLIENTES.read_text(encoding="utf-8")
    count = diagnostics_count(text, test_mode=False)
    assert count == DIAGNOSTICS
    assert count == 3

    # Diagnostics table empty gives 0
    empty_diag = "## Diagnósticos pagados\n\n| Cliente | Fecha de pago | Monto (USD) |\n|---|---|---|\n"
    assert diagnostics_count(empty_diag, test_mode=False) == 0

    # Missing table or None gives Missing
    assert isinstance(diagnostics_count("Sin datos", test_mode=False), Missing)
    assert isinstance(diagnostics_count(None, test_mode=False), Missing)


def test_goal_progress_edge_cases() -> None:
    """Edge cases for goal progress: Missing goals, datetime today, paid with late date."""
    assert isinstance(goal_progress(Missing("sin metas"), (), NOW.date()), Missing)

    g = Goal(clients=2, deadline=date(2026, 11, 25))
    # One payment on time, one payment late
    progress = goal_progress((g,), (date(2026, 11, 20), date(2026, 11, 26)), NOW.date())
    assert not isinstance(progress, Missing)
    assert progress[0].achieved is False  # Only 1 on time, needs 2


@pytest.mark.parametrize(
    "line",
    [
        "- **Meta:** 1 cliente pagado antes del 25-nov-2026, 3 antes del 24-ene-2027"
        " y 5 clientes para marzo de 2027.",
        "- **Meta:** 1 cliente pagado antes del 25-nov-2026, 3 antes del 24-ene-2027"
        " y 5 antes de abril de 2027.",
        "- **Meta:** 1 cliente pagado antes del 25-nov-2026 y además 10 diagnósticos al mes.",
    ],
)
def test_goals_line_with_a_part_not_understood_is_falta(line: str) -> None:
    """M6: if one part of the goals line is not understood, the whole line is FALTA; a goal is never
    lost in silence."""
    assert parse_goals(line) == Missing(GOAL_PART_NOT_UNDERSTOOD)


def test_goals_line_without_final_period_still_reads() -> None:
    """M6: the check for parts not understood does not reject the line as it is written today."""
    line = (
        "- **Meta:** 1 cliente pagado antes del 25-nov-2026, 3 antes del 24-ene-2027"
        " y 5 antes del 26-abr-2027"
    )
    assert parse_goals(line) == (
        Goal(clients=1, deadline=date(2026, 11, 25)),
        Goal(clients=3, deadline=date(2027, 1, 24)),
        Goal(clients=5, deadline=date(2027, 4, 26)),
    )


def test_goal_counts_clients_not_payments() -> None:
    """D-0184 point 1: a client that paid the advance and the balance counts once, from its first payment."""
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas en línea | 2026-10-15 | 300 |\n"
        + "| Ferretería Tornillo Ejemplo | Inventario | 2026-10-20 | 1,200 |\n"
        + "| Repostería Dulce Ejemplo | Reservas en línea | 2026-11-03 | 300 |\n"
    )
    paid = paid_clients(table, test_mode=False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 15), date(2026, 10, 20)]
    goals = (Goal(clients=2, deadline=date(2026, 11, 25)), Goal(clients=3, deadline=date(2026, 11, 25)))
    progress = goal_progress(goals, paid, TODAY)
    assert not isinstance(progress, Missing)
    assert [p.achieved for p in progress] == [True, False]


def test_future_payment_not_counted_and_noted() -> None:
    """M8 (D-0184 point 4): a payment dated after today does not count for a goal and leaves its note,
    without copying the cell. A payment dated today counts."""
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas en línea | 2026-11-20 | 600 |\n"
        + "| Ferretería Tornillo Ejemplo | Inventario | 2026-11-04 | 1,200 |\n"
    )
    paid = paid_clients(table, test_mode=False)
    assert not isinstance(paid, Missing)
    goals = (Goal(clients=1, deadline=date(2026, 11, 25)), Goal(clients=2, deadline=date(2026, 11, 25)))
    progress = goal_progress(goals, paid, TODAY)
    assert not isinstance(progress, Missing)
    assert [p.achieved for p in progress] == [True, False]
    assert notes_on(table) == (FUTURE_NOTE.format(1),)


def test_future_payment_alone_does_not_reach_the_goal() -> None:
    """M8: the only payment, dated in the future, leaves the first goal not reached."""
    progress = goal_progress((Goal(clients=1, deadline=date(2026, 11, 25)),), (date(2026, 11, 20),), TODAY)
    assert not isinstance(progress, Missing)
    assert progress[0].achieved is False


def test_shifted_rows_leave_notes_without_copying_cells() -> None:
    """ANBU 9 medio 1 / ANBU 5 M5: rows written out of place leave notes with their row number; the note
    never copies an amount, an ID number, a name or a date from the table."""
    cedula = "000" + "-0000000-" + "0"  # made-up ID number in the date column
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas en línea | 2026-10-15 | 600 |\n"
        + "| Mueblería Caoba Ejemplo | 2026-11-01 | 450 |\n"  # Proyecto left out: one cell short
        + "| Ferretería Tornillo Ejemplo |  | 1,200 | 2026-11-03 |\n"  # empty Proyecto, cells shifted
        + f"| Colmado Ejemplo | Ventas | {cedula} | 300 |\n"
    )
    assert paid_clients(table, test_mode=False) == (date(2026, 10, 15),)
    notes = notes_on(table)
    assert notes == (INCOMPLETE_NOTE.format(2), BAD_DATE_NOTE.format(3), BAD_DATE_NOTE.format(4))
    joined = " ".join(notes)
    for leaked in ("450", "1,200", cedula, "2026-11-01", "Mueblería", "Ferretería", "Colmado", "«"):
        assert leaked not in joined


def test_payment_date_found_by_header() -> None:
    """M7: the payment date is found by its header «Fecha de pago», not always in the third column."""
    table = (
        "## Clientes pagados\n\n"
        "| Fecha de pago | Cliente | Proyecto | Monto (USD) |\n|---|---|---|---|\n"
        "| 2026-10-15 | Repostería Dulce Ejemplo | Reservas en línea | 600 |\n"
        "| 2026-11-03 | Ferretería Tornillo Ejemplo | Inventario | 1,200 |\n"
    )
    paid = paid_clients(table, test_mode=False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 15), date(2026, 11, 3)]
    assert notes_on(table) == ()


def test_table_without_date_column_is_falta() -> None:
    """M7: a table without the «Fecha de pago» column is FALTA, never a count of 0."""
    table = (
        "## Clientes pagados\n\n"
        "| Cliente | Proyecto | Monto (USD) |\n|---|---|---|\n"
        "| Repostería Dulce Ejemplo | Reservas en línea | 600 |\n"
    )
    assert paid_clients(table, test_mode=False) == Missing(NO_DATE_COLUMN)
    assert notes_on(table) == ()


def test_table_without_client_column_is_falta() -> None:
    """D-0184 point 1: without the «Cliente» column a client cannot be counted once; FALTA, never 0."""
    table = (
        "## Clientes pagados\n\n"
        "| Proyecto | Fecha de pago | Monto (USD) |\n|---|---|---|\n"
        "| Reservas en línea | 2026-10-15 | 600 |\n"
    )
    assert paid_clients(table, test_mode=False) == Missing(
        "la tabla de clientes pagados no tiene la columna «Cliente»"
    )
    assert notes_on(table) == ()


def test_rows_without_client_name_are_not_merged() -> None:
    """Two rows with an empty «Cliente» cell are two payments, never merged into one client."""
    table = HEADER + "|  | Reservas | 2026-10-15 | 600 |\n" + "|  | Inventario | 2026-10-20 | 900 |\n"
    paid = paid_clients(table, test_mode=False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 15), date(2026, 10, 20)]
