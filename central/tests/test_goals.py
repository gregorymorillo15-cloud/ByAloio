"""Tests for business goals and client payments counting (fase 2, paso 9; D-0157, D-0158).

Written first by ANBU 4 to verify failures before implementation.
Reviewed by ANBU 5 (coverage, pure functions) and ANBU 9 (security & privacy:
no client names or money figures leaked in notes/logs).
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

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


def test_goals_from_claude_md() -> None:
    """The real line from CLAUDE.md gives the three goals with their deadlines."""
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

    notes = paid_notes(text, test_mode=False)
    assert len(notes) == 1
    assert "2026-02-30" in notes[0]

    # ANBU 9 security/privacy check: no client names or money figures in notes
    assert "Mueblería" not in notes[0]
    assert "Caoba" not in notes[0]
    assert "450" not in notes[0]

    # In test mode or None, paid_notes returns empty tuple
    assert paid_notes(text, test_mode=True) == ()
    assert paid_notes(None, test_mode=False) == ()
    assert paid_notes("Sin tabla", test_mode=False) == ()

    # Incomplete row with fewer than 3 cells
    incomplete_table = "## Clientes pagados\n\n| Cliente | Proyecto |\n|---|---|\n| Solo dos | columnas |\n"
    assert paid_clients(incomplete_table, test_mode=False) == ()
    inc_notes = paid_notes(incomplete_table, test_mode=False)
    assert len(inc_notes) == 1
    assert "incompleta" in inc_notes[0]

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
