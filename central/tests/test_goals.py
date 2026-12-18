"""Tests for business goals and client payments counting (fase 2, paso 9; D-0157, D-0158).

Written first by ANBU 4 to verify failures before implementation.
Reviewed by ANBU 5 (coverage, pure functions) and ANBU 9 (security & privacy:
no client names or money figures leaked in notes/logs).
"""

from __future__ import annotations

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
REAL_GOALS_LINE = (
    "- **Meta:** 1 cliente pagado antes del 25-nov-2026, 3 antes del 24-ene-2027"
    + " y 5 antes del 26-abr-2027.\n"
)
HEADER = "## Clientes pagados\n\n| Cliente | Proyecto | Fecha de pago | Monto (USD) |\n|---|---|---|---|\n"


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

    res_diag = diagnostics_count(text, test_mode=True, today=TODAY)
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
    notes = paid_notes(text, False, today=TODAY)
    assert notes == (BAD_DATE_NOTE.format(3),)

    # ANBU 9 security/privacy check: no client names or money figures in notes
    assert "Mueblería" not in notes[0]
    assert "Caoba" not in notes[0]
    assert "450" not in notes[0]

    # In test mode or None, paid_notes returns empty tuple
    assert paid_notes(text, True, today=TODAY) == ()
    assert paid_notes(None, False, today=TODAY) == ()
    assert paid_notes("Sin tabla", False, today=TODAY) == ()

    # Incomplete row: fewer cells than the header. Changed by ANBU 4 on 2026-11-05: the table keeps
    # its «Fecha de pago» header (M7: a table without it is FALTA, see test_table_without_date_column).
    incomplete_table = HEADER + "| Solo dos | columnas |\n"
    assert paid_clients(incomplete_table, test_mode=False) == ()
    assert paid_notes(incomplete_table, False, today=TODAY) == (INCOMPLETE_NOTE.format(1),)

    # Table without separator is Missing
    no_sep = "## Clientes pagados\n\n| Cliente | Proyecto | Fecha | Monto |\n| A | B | 2026-11-01 | 100 |\n"
    assert isinstance(paid_clients(no_sep, test_mode=False), Missing)


def test_diagnostics_apart() -> None:
    """Diagnostics count is tracked separately and does not increase paid clients."""
    text = FIXTURE_CLIENTES.read_text(encoding="utf-8")
    count = diagnostics_count(text, test_mode=False, today=TODAY)
    assert count == DIAGNOSTICS
    assert count == 3

    # Diagnostics table empty gives 0
    empty_diag = "## Diagnósticos pagados\n\n| Cliente | Fecha de pago | Monto (USD) |\n|---|---|---|\n"
    assert diagnostics_count(empty_diag, test_mode=False, today=TODAY) == 0

    # Missing table or None gives Missing
    assert isinstance(diagnostics_count("Sin datos", test_mode=False, today=TODAY), Missing)
    assert isinstance(diagnostics_count(None, test_mode=False, today=TODAY), Missing)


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
    assert paid_notes(table, False, today=TODAY) == (FUTURE_NOTE.format(1),)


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
    notes = paid_notes(table, False, today=TODAY)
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
    assert paid_notes(table, False, today=TODAY) == ()


def test_table_without_date_column_is_falta() -> None:
    """M7: a table without the «Fecha de pago» column is FALTA, never a count of 0."""
    table = (
        "## Clientes pagados\n\n"
        "| Cliente | Proyecto | Monto (USD) |\n|---|---|---|\n"
        "| Repostería Dulce Ejemplo | Reservas en línea | 600 |\n"
    )
    assert paid_clients(table, test_mode=False) == Missing(NO_DATE_COLUMN)
    assert paid_notes(table, False, today=TODAY) == ()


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
    assert paid_notes(table, False, today=TODAY) == ()


@pytest.mark.parametrize("empty", ["", " ", "**", "__", "** **", "_ _"])
def test_rows_without_client_name_are_not_counted(empty: str) -> None:
    """D-0186 (c): a payment row without the client's name is not counted and leaves a note with its row
    number, never a copy of the row.

    Changed by ANBU 4 on 2026-12-18: it was `test_rows_without_client_name_are_not_merged`, which counted
    each row without a name as its own client (two clients out of nowhere).
    """
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas | 2026-10-10 | 600 |\n"
        + f"| {empty} | Reservas | 2026-10-15 | 600 |\n"
        + f"| {empty} | Inventario | 2026-10-20 | 900 |\n"
    )
    paid = paid_clients(table, False)
    assert paid == (date(2026, 10, 10),)
    notes = paid_notes(table, False, today=TODAY)
    assert len(notes) == 2
    for number, note in zip((2, 3), notes, strict=True):
        assert f"la fila {number} " in note and "(no se cuenta)" in note and "cliente" in note
    joined = " ".join(notes)
    for leaked in ("Reservas", "Inventario", "600", "900", "2026-10-15", "2026-10-20"):
        assert leaked not in joined


@pytest.mark.parametrize(
    "other_writing",
    [
        "**Repostería Dulce Ejemplo**",
        "_Repostería Dulce Ejemplo_",
        "repostería dulce ejemplo",
        "REPOSTERÍA DULCE EJEMPLO",
        "Reposteria Dulce Ejemplo",
        "Repostería  Dulce   Ejemplo",
        "Repostería\u00a0Dulce Ejemplo",
        "Reposteri\u0301a Dulce Ejemplo",  # the accent written apart
        "\uff32epostería Dulce Ejemplo",  # a full-width R (NFKC)
        "*Repostería* __Dulce__ Ejemplo",
    ],
)
def test_same_client_written_differently_counts_once(other_writing: str) -> None:
    """D-0186 (d): the client's name is compared with NFKC, without «*» nor «_», with spaces joined,
    without accents and in small letters, so one client is never counted twice."""
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas | 2026-10-15 | 300 |\n"
        + f"| {other_writing} | Reservas | 2026-11-03 | 300 |\n"
    )
    paid = paid_clients(table, False)
    assert paid == (date(2026, 10, 15),)
    assert paid_notes(table, False, today=TODAY) == ()


def test_different_clients_still_count_apart() -> None:
    """The other side of D-0186 (d): two different names are two clients."""
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas | 2026-10-15 | 300 |\n"
        + "| Repostería Salada Ejemplo | Reservas | 2026-11-03 | 300 |\n"
    )
    paid = paid_clients(table, False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 15), date(2026, 11, 3)]


def test_paid_clients_and_paid_notes_have_the_same_signature() -> None:
    """Point 5 of the list: `paid_clients` and `paid_notes` take `readme` and `test_mode` the same way (no
    default in one and default in the other), so a caller never mixes them up. Reading chosen by ANBU 4:
    the shared parameters are equal in name, kind, default and type; `paid_notes` keeps `today` apart."""
    import inspect

    clients = list(inspect.signature(paid_clients).parameters.values())
    notes = list(inspect.signature(paid_notes).parameters.values())
    shared = [(p.name, p.kind, p.default, p.annotation) for p in clients[:2]]
    assert shared == [(p.name, p.kind, p.default, p.annotation) for p in notes[:2]]
    assert [p.name for p in clients[:2]] == ["readme", "test_mode"]


def test_second_goals_line_is_falta() -> None:
    """ANBU 10 bajo: two «Meta:» lines are FALTA; Ego never chooses one of them in silence."""
    text = REAL_GOALS_LINE + "\n- **Meta:** 2 clientes antes del 31-dic-2026.\n"
    assert isinstance(parse_goals(text), Missing)


def test_one_goals_line_still_reads() -> None:
    """The real line, alone, still gives its three goals (guard against a fix that refuses everything)."""
    text = REAL_GOALS_LINE
    goals = parse_goals(text)
    assert not isinstance(goals, Missing)
    assert len(goals) == 3


@pytest.mark.parametrize(
    "dash_row",
    [
        "| — | — | — | — |",
        "| – | – | – | – |",
        "| - | | - | - |",
        "| --- |  |  | --- |",
        "|  |  |  |  |",
    ],
)
def test_row_of_dashes_in_the_payments_table_is_ignored(dash_row: str) -> None:
    """ANBU 10 bajo: a row only of dashes (or empty), as a table template leaves it, is not a payment and
    leaves no note: it is ignored. Reading chosen by ANBU 4: any dash (-, –, —) or empty cell."""
    table = HEADER + "| Repostería Dulce Ejemplo | Reservas | 2026-10-15 | 600 |\n" + dash_row + "\n"
    assert paid_clients(table, False) == (date(2026, 10, 15),)
    assert paid_notes(table, False, today=TODAY) == ()


DIAG_HEADER = "## Diagnósticos pagados\n\n| Cliente | Fecha de pago | Monto (USD) |\n|---|---|---|\n"


def test_diagnostics_count_only_rows_with_a_valid_date() -> None:
    """ANBU 10 medio: only rows of «Diagnósticos pagados» with a valid payment date count; a bad date, an
    empty date, a date in another form, an incomplete row or a row of dashes do not."""
    table = (
        DIAG_HEADER
        + "| Colmado Ejemplo | 2026-10-20 | 50 |\n"
        + "| Salón Ejemplo | 2026-02-30 | 50 |\n"
        + "| Taller Ejemplo |  | 50 |\n"
        + "| Farmacia Ejemplo | 20-10-2026 | 50 |\n"
        + "| Solo una celda |\n"
        + "| — | — | — |\n"
        + "| Panadería Ejemplo | 2026-11-02 | 50 |\n"
    )
    assert diagnostics_count(table, test_mode=False, today=TODAY) == 2


def test_goals_and_table_failing_together_give_both_reasons() -> None:
    """ANBU 10 bajo: when the goals line and the payments table both fail, the FALTA says both reasons."""
    goals_reason = "no se encontró la línea de metas en CLAUDE.md"
    table_reason = "no hay tabla de clientes pagados"
    result = goal_progress(Missing(goals_reason), Missing(table_reason), TODAY)
    assert isinstance(result, Missing)
    assert goals_reason in result.reason
    assert table_reason in result.reason
    assert not result.reason.upper().startswith("FALTA")


# --- Paso 10 (ANBU 4, 2026-12-18): D-0194 punto 1 y avisos del segundo revisor ---

ZERO_WIDTH_SPACE = chr(0x200B)  # built with chr(), never written literally (E-0039, E-0042)
ZERO_WIDTH_JOINER = chr(0x200D)
WORD_JOINER = chr(0x2060)
BYTE_ORDER_MARK = chr(0xFEFF)
SOFT_HYPHEN = chr(0x00AD)
COMBINING_TILDE = chr(0x0303)
NO_CLIENT_NOTE = "la fila {} de clientes pagados no dice el nombre del cliente (no se cuenta)"


def _two_payments(first: str, second: str) -> str:
    return (
        HEADER
        + f"| {first} | Reservas | 2026-10-15 | 300 |\n"
        + f"| {second} | Inventario | 2026-11-03 | 300 |\n"
    )


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("Peña Ejemplo", "Pena Ejemplo"),
        ("PEÑA EJEMPLO", "Pena Ejemplo"),
        ("Pen" + COMBINING_TILDE + "a Ejemplo", "Pena Ejemplo"),  # the «ñ» written as «n» and its tilde
    ],
)
def test_enye_is_kept_two_clients(first: str, second: str) -> None:
    """D-0194 point 1 (Gregory): the «ñ» is kept, so «Peña» and «Pena» are two clients, also when the «ñ» is
    written in capitals or as an «n» followed by its tilde."""
    paid = paid_clients(_two_payments(first, second), False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 15), date(2026, 11, 3)]


@pytest.mark.parametrize(
    "same",
    [
        "peña ejemplo",
        "PEÑA EJEMPLO",
        "**Peña Ejemplo**",
        "Pen" + COMBINING_TILDE + "a Ejemplo",
    ],
)
def test_enye_still_matches_itself(same: str) -> None:
    """The other side of keeping the «ñ»: «Peña» written with capitals, bold or a separate tilde is still the
    same client (D-0186 (d) keeps working)."""
    assert paid_clients(_two_payments("Peña Ejemplo", same), False) == (date(2026, 10, 15),)


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("Acme S.A.", "ACME, S.A."),
        ("Acme S.A.", "Acme, S.A"),
        ("Acme", "[Acme](x)"),
        ("Acme", "[Acme](https://ejemplo.invalid/acme)"),
        ("Acme", "Ac" + ZERO_WIDTH_SPACE + "me"),
        ("Acme", "Acme" + ZERO_WIDTH_SPACE),
        ("Acme", "Ac" + ZERO_WIDTH_JOINER + "me"),
        ("Acme", "Acme" + WORD_JOINER),
        ("Acme", BYTE_ORDER_MARK + "Acme"),
        ("Acme", "Ac" + SOFT_HYPHEN + "me"),
        ("Acme S.A.", "**ACMÉ,  S.A.**"),  # D-0186 (d) and D-0194 together
        ("Acme S.A.", "[**ACME, S.A.**](x)"),
    ],
)
def test_same_client_with_punctuation_links_or_invisible_counts_once(first: str, second: str) -> None:
    """D-0194 point 1: periods and commas, markdown links and invisible characters are ignored when names are
    compared, so the same client never counts twice (it could give «meta cumplida» too soon). D-0186 (d)
    still holds: no bold marks, double spaces, capitals or accents."""
    table = _two_payments(first, second)
    assert paid_clients(table, False) == (date(2026, 10, 15),)
    assert paid_notes(table, False, today=TODAY) == ()


def test_different_names_with_punctuation_still_count_apart() -> None:
    """Guard against a fix that joins too much: two different names stay two clients."""
    paid = paid_clients(_two_payments("Acme S.A.", "Acma S.A."), False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 15), date(2026, 11, 3)]


def test_no_warning_when_two_rows_look_alike() -> None:
    """D-0194 point 1: the «dos filas se parecen mucho» warning is not added (it would need another
    decision). Two close names that are different clients give no note."""
    assert paid_notes(_two_payments("Acme S.A.", "Acma S.A."), False, today=TODAY) == ()


@pytest.mark.parametrize(
    "cell",
    ["—", "-", "–", "?", "...", "/", "— —", "-.-", chr(0x1F642), ZERO_WIDTH_SPACE + "—"],
)
def test_client_cell_without_letters_or_figures_is_no_client(cell: str) -> None:
    """Second reviewer 2: a client cell with no letter and no figure (a dash, a mark, an emoji) is «sin
    cliente»: not counted, with its note by row number, never a copy of the row."""
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas | 2026-10-10 | 600 |\n"
        + f"| {cell} | Inventario | 2026-10-20 | 900 |\n"
    )
    assert paid_clients(table, False) == (date(2026, 10, 10),)
    notes = paid_notes(table, False, today=TODAY)
    assert notes == (NO_CLIENT_NOTE.format(2),)
    for leaked in ("Inventario", "900", "2026-10-20"):
        assert leaked not in notes[0]


@pytest.mark.parametrize("cell", ["n/a", "N/A", "s/n", "3M"])
def test_client_cell_with_letters_or_figures_still_counts(cell: str) -> None:
    """Reading chosen by ANBU 4 for the second reviewer 2: only a cell with no letter and no figure is «sin
    cliente». «n/a» has letters, so it counts as a name: treating words like «n/a» apart would need a list
    of words that could match a real client, and that is a decision for Gregory, not a test."""
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas | 2026-10-10 | 600 |\n"
        + f"| {cell} | Inventario | 2026-10-20 | 900 |\n"
    )
    paid = paid_clients(table, False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 10), date(2026, 10, 20)]


DIAG_FUTURE_NOTE = "la fila {} de diagnósticos pagados tiene una fecha de pago en el futuro (no se cuenta)"
DIAG_INCOMPLETE_NOTE = "la fila {} de diagnósticos pagados está incompleta (no se cuenta)"


def _diagnostics_with_future_and_short_rows() -> str:
    return (
        DIAG_HEADER
        + "| Colmado Ejemplo | 2026-10-20 | 50 |\n"
        + "| Salón Ejemplo | 2026-11-10 | 50 |\n"
        + "| Solo una celda |\n"
        + "| Panadería Ejemplo | 2026-11-04 | 50 |\n"
    )


def test_diagnostics_in_the_future_are_not_counted() -> None:
    """Second reviewer 3: `diagnostics_count` receives today and leaves out a payment dated after it (as the
    paid clients, D-0184 point 4). A payment of today still counts. Reading chosen by ANBU 4: `today` is a
    required keyword, as in `paid_notes`."""
    assert diagnostics_count(_diagnostics_with_future_and_short_rows(), test_mode=False, today=TODAY) == 2


def test_diagnostics_notes_say_the_row_number_only() -> None:
    """Second reviewer 3: a future date and a short row of «Diagnósticos pagados» leave a note with the row
    number, never a copy of a cell. Reading chosen by ANBU 4: a new `diagnostics_notes`, twin of
    `paid_notes` (same parameters), so `diagnostics_count` keeps returning only the number."""
    from ego.goals import diagnostics_notes

    notes = diagnostics_notes(_diagnostics_with_future_and_short_rows(), False, today=TODAY)
    assert DIAG_FUTURE_NOTE.format(2) in notes
    assert DIAG_INCOMPLETE_NOTE.format(3) in notes
    joined = " ".join(notes)
    for leaked in ("Salón", "Solo una celda", "2026-11-10", "50"):
        assert leaked not in joined
    assert diagnostics_notes(_diagnostics_with_future_and_short_rows(), True, today=TODAY) == ()
    assert diagnostics_notes(None, False, today=TODAY) == ()
    clean_table = DIAG_HEADER + "| Colmado Ejemplo | 2026-10-20 | 50 |\n"
    assert diagnostics_notes(clean_table, False, today=TODAY) == ()


def test_diagnostics_table_without_date_column_is_falta() -> None:
    """ANBU 5 B4: a «Diagnósticos pagados» table without the «Fecha de pago» column is FALTA with its reason,
    never 0."""
    table = "## Diagnósticos pagados\n\n| Cliente | Monto (USD) |\n|---|---|\n| Colmado Ejemplo | 50 |\n"
    assert diagnostics_count(table, test_mode=False, today=TODAY) == Missing(
        "la tabla de diagnósticos pagados no tiene la columna «Fecha de pago»"
    )


def test_diagnostics_bad_date_leaves_a_fixed_note() -> None:
    """Devolución del constructor (2026-12-18): a row of «Diagnósticos pagados» with a bad date is not
    counted and leaves the fixed note «no tiene una fecha de pago válida» with its row number, never a copy
    of a cell."""
    from ego.goals import diagnostics_notes

    table = (
        DIAG_HEADER + "| Colmado Ejemplo | 2026-10-20 | 50 |\n" + "| Salón Raro Ejemplo | 2026-02-30 | 75 |\n"
    )
    assert diagnostics_count(table, test_mode=False, today=TODAY) == 1
    notes = diagnostics_notes(table, False, today=TODAY)
    assert notes == ("la fila 2 de diagnósticos pagados no tiene una fecha de pago válida (no se cuenta)",)
    for leaked in ("Salón", "Raro", "2026-02-30", "75"):
        assert leaked not in notes[0]


# --- Vuelta corta del paso 10 (ANBU 4, 2026-12-18): D-0195 point 3, spaces are ignored too ---

HYPHEN = chr(0x2D)  # built with chr(), as every special character of these tests


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("Juan" + HYPHEN + "Pérez", "Juan Pérez"),
        ("Juan Pérez", "JuanPérez"),
        ("Acme,SA", "Acme SA"),
        ("Acme S. A.", "Acme S.A."),
        ("Coca" + HYPHEN + "Cola", "Coca Cola"),
        ("[Acme][1]", "Acme"),
        ("![logo](a.png) Acme", "Acme"),
        ("![logo](a.png)Acme", "Acme"),
    ],
)
def test_same_client_without_spaces_counts_once(first: str, second: str) -> None:
    """D-0195 point 3: besides D-0194, spaces are ignored when names are compared (so a dash, a comma or a
    period between words never makes two clients); a reference link `[Acme][1]` is its text, and an image
    `![...](...)` is not part of the name."""
    table = _two_payments(first, second)
    assert paid_clients(table, False) == (date(2026, 10, 15),)
    assert paid_notes(table, False, today=TODAY) == ()


@pytest.mark.parametrize(("first", "second"), [("Peña", "Pena"), ("Peña Ejemplo", "PenaEjemplo")])
def test_enye_still_makes_two_clients_without_spaces(first: str, second: str) -> None:
    """D-0195 point 3 keeps D-0194: «Peña» and «Pena» are still two clients."""
    paid = paid_clients(_two_payments(first, second), False)
    assert not isinstance(paid, Missing)
    assert sorted(paid) == [date(2026, 10, 15), date(2026, 11, 3)]


def test_cell_with_only_an_image_has_no_client() -> None:
    """D-0195 point 3: an image is not part of the name, so a cell with only an image has no name: not
    counted, with its fixed note by row number."""
    table = (
        HEADER
        + "| Repostería Dulce Ejemplo | Reservas | 2026-10-10 | 600 |\n"
        + "| ![logo](a.png) | Inventario | 2026-10-20 | 900 |\n"
    )
    assert paid_clients(table, False) == (date(2026, 10, 10),)
    assert paid_notes(table, False, today=TODAY) == (NO_CLIENT_NOTE.format(2),)
