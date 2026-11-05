"""Company goals and client payments counting (fase 2, paso 9; spec §2.1, D-0157, D-0158, D-0184).

Reads goals from the Meta line in CLAUDE.md and counts paid clients from the «Clientes pagados»
table of clientes/README.md. A client counts once, from its first payment (D-0184 point 1); a payment
dated after today does not count (D-0184 point 4). Pure calculation functions under 50 lines (ANBU 5).
Client names, amounts and cells of the table are never copied into notes or logs (ANBU 9): a note
says the row number.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from typing import Literal

from ego.status_file import Missing

_SPANISH_MONTHS: dict[str, int] = {
    "ene": 1,
    "feb": 2,
    "mar": 3,
    "abr": 4,
    "may": 5,
    "jun": 6,
    "jul": 7,
    "ago": 8,
    "sep": 9,
    "oct": 10,
    "nov": 11,
    "dic": 12,
}

_META_LINE_RE = re.compile(r"^\s*-\s*\*{0,2}Meta:\*{0,2}\s*(.+)$", re.IGNORECASE | re.MULTILINE)
_GOAL_ITEM_RE = re.compile(
    r"([0-9]+)\s+(?:clientes?\s+)?(?:pagados?\s+)?antes\s+del?\s+([0-9]{1,2}-[a-z]{3}-[0-9]{4}|[0-9]{4}-[0-9]{2}-[0-9]{2})",
    re.IGNORECASE,
)
# Between two goals only commas, spaces, a final period and the word «y» are allowed (M6).
_GOAL_GLUE_WORDS = frozenset({"y"})
_ISO_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$", re.ASCII)
_DASH_DATE_RE = re.compile(r"^([0-9]{1,2})-([A-Za-z]{3})-([0-9]{4})$", re.ASCII)
_HEADING_RE = re.compile(r"^(#{1,3})\s+(.+)$", re.MULTILINE)

_TEST_MODE_REASON = "FALTA (modo pruebas: no se leen los clientes)"
_PAID_SECTION = "Clientes pagados"
_CLIENT_HEADER = "cliente"
_DATE_HEADER = "fecha de pago"
_NO_DATE_COLUMN = "la tabla de clientes pagados no tiene la columna «Fecha de pago»"
_NO_CLIENT_COLUMN = "la tabla de clientes pagados no tiene la columna «Cliente»"
_ROW_NOTES = {
    "incompleta": "la fila {} de clientes pagados está incompleta (no se cuenta)",
    "fecha mala": "la fila {} de clientes pagados no tiene una fecha de pago válida (no se cuenta)",
    "futura": "la fila {} de clientes pagados tiene una fecha de pago en el futuro (no se cuenta)",
}

RowProblem = Literal["incompleta", "fecha mala"]


@dataclass(frozen=True)
class Goal:
    """A business goal: reaching a target count of paying clients before a deadline."""

    clients: int
    deadline: date


@dataclass(frozen=True)
class GoalProgress:
    """Progress toward a business goal: days left and whether it is achieved or Missing."""

    goal: Goal
    days_left: int
    achieved: bool | Missing


@dataclass(frozen=True)
class _PaidRow:
    """One data row of «Clientes pagados»: its number (from 1), client and date, or its problem."""

    number: int
    client: str
    paid_on: date | None
    problem: RowProblem | None


def _parse_iso_date(raw: str) -> date | None:
    """Parses AAAA-MM-DD into a date, returning None if invalid."""
    match = _ISO_DATE_RE.match(raw.strip())
    if match is None:
        return None
    try:
        return date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
    except ValueError:
        return None


def _parse_date(raw: str) -> date | None:
    """Parses DD-mes-AAAA or AAAA-MM-DD into a date, returning None if invalid."""
    cleaned = raw.strip().rstrip(".")
    iso = _parse_iso_date(cleaned)
    if iso is not None:
        return iso
    dash = _DASH_DATE_RE.match(cleaned)
    if dash is None:
        return None
    day_str, mon_str, year_str = dash.groups()
    mon = _SPANISH_MONTHS.get(mon_str.lower())
    if mon is None:
        return None
    try:
        return date(int(year_str), mon, int(day_str))
    except ValueError:
        return None


def _has_part_not_understood(line: str, matches: list[re.Match[str]]) -> bool:
    """True if, after removing the goals understood, a word is left (M6: a goal is never lost)."""
    leftover = line
    for m in reversed(matches):
        leftover = leftover[: m.start()] + " " + leftover[m.end() :]
    return any(word.lower() not in _GOAL_GLUE_WORDS for word in re.findall(r"\w+", leftover))


def parse_goals(claude_md: str) -> tuple[Goal, ...] | Missing:
    """Parses business goals from the Meta line in CLAUDE.md."""
    match = _META_LINE_RE.search(claude_md)
    if match is None:
        return Missing(reason="no se encontró la línea de metas en CLAUDE.md")
    line = match.group(1).strip()
    matches = list(_GOAL_ITEM_RE.finditer(line))
    if not matches:
        return Missing(reason="la línea de metas en CLAUDE.md no tiene el formato esperado")
    if _has_part_not_understood(line, matches):
        return Missing(reason="la línea de metas en CLAUDE.md tiene una parte que no se entiende")
    goals: list[Goal] = []
    for m in matches:
        clients_str, date_str = m.group(1), m.group(2)
        parsed_date = _parse_date(date_str)
        if parsed_date is None:
            return Missing(reason=f"la fecha «{date_str}» de la meta no es válida")
        clients = int(clients_str)
        if clients <= 0:
            return Missing(reason=f"la cantidad de clientes «{clients}» no es válida")
        goals.append(Goal(clients=clients, deadline=parsed_date))
    return tuple(goals)


def _extract_table(text: str, section_name: str) -> tuple[list[str], list[list[str]]] | Missing:
    """Extracts the header and the data rows of the table in a section of a markdown document."""
    sec_pattern = re.compile(r"^(#{2,3})\s+" + re.escape(section_name) + r"\b", re.IGNORECASE | re.MULTILINE)
    match = sec_pattern.search(text)
    if match is None:
        return Missing(reason=f"no hay sección de {section_name.lower()}")
    start = match.end()
    next_match = _HEADING_RE.search(text, start)
    section_text = text[start : next_match.start()] if next_match else text[start:]

    header: list[str] | None = None
    rows: list[list[str]] = []
    has_separator = False
    for line in section_text.splitlines():
        line = line.strip()
        if not (line.startswith("|") and line.endswith("|") and line.count("|") >= 2):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r"[-:]+", c) for c in cells):
            has_separator = True
        elif header is None:
            header = cells
        else:
            rows.append(cells)
    if header is None or not has_separator:
        return Missing(reason=f"no hay tabla de {section_name.lower()}")
    return header, rows


def _paid_rows(readme: str) -> list[_PaidRow] | Missing:
    """Reads «Clientes pagados» once, finding the client and the date by their headers (M7)."""
    table = _extract_table(readme, _PAID_SECTION)
    if isinstance(table, Missing):
        return table
    header, rows = table
    names = [cell.lower() for cell in header]
    if _DATE_HEADER not in names:
        return Missing(reason=_NO_DATE_COLUMN)
    if _CLIENT_HEADER not in names:
        return Missing(reason=_NO_CLIENT_COLUMN)
    date_at, client_at = names.index(_DATE_HEADER), names.index(_CLIENT_HEADER)
    paid: list[_PaidRow] = []
    for number, row in enumerate(rows, start=1):
        if len(row) < len(header):
            paid.append(_PaidRow(number, "", None, "incompleta"))
            continue
        paid_on = _parse_iso_date(row[date_at])
        problem: RowProblem | None = None if paid_on is not None else "fecha mala"
        # A row without a client name is its own client: rows are never merged by an empty cell
        # (a cell can never hold «|», so this key never matches a real name).
        client = row[client_at].casefold() or f"|fila {number}"
        paid.append(_PaidRow(number, client, paid_on, problem))
    return paid


def paid_clients(readme: str | None, test_mode: bool) -> tuple[date, ...] | Missing:
    """The first valid payment date of each client in «Clientes pagados», or Missing.

    A client that paid the advance and the balance counts once (D-0184 point 1). Future dates are
    kept here and left out by `goal_progress`, which knows today.
    """
    if test_mode:
        return Missing(reason=_TEST_MODE_REASON)
    if readme is None:
        return Missing(reason="no hay archivo de clientes")
    rows = _paid_rows(readme)
    if isinstance(rows, Missing):
        return rows
    first: dict[str, date] = {}
    for row in rows:
        if row.paid_on is not None and (row.client not in first or row.paid_on < first[row.client]):
            first[row.client] = row.paid_on
    return tuple(first.values())


def paid_notes(readme: str | None, test_mode: bool = False, *, today: date) -> tuple[str, ...]:
    """Notes for the rows of «Clientes pagados» that do not count, by row number, never copying a cell."""
    if test_mode or readme is None:
        return ()
    rows = _paid_rows(readme)
    if isinstance(rows, Missing):
        return ()
    notes: list[str] = []
    for row in rows:
        if row.problem is not None:
            notes.append(_ROW_NOTES[row.problem].format(row.number))
        elif row.paid_on is not None and row.paid_on > today:
            notes.append(_ROW_NOTES["futura"].format(row.number))
    return tuple(notes)


def diagnostics_count(readme: str | None, test_mode: bool) -> int | Missing:
    """Returns the count of paid diagnostics from the separate indicator table."""
    if test_mode:
        return Missing(reason=_TEST_MODE_REASON)
    if readme is None:
        return Missing(reason="no hay archivo de clientes")
    table = _extract_table(readme, "Diagnósticos pagados")
    if isinstance(table, Missing):
        return table
    return len(table[1])


def goal_progress(
    goals: tuple[Goal, ...] | Missing,
    paid: tuple[date, ...] | Missing,
    today: date,
) -> tuple[GoalProgress, ...] | Missing:
    """Computes progress for each goal: days remaining and achieved status.

    A payment dated after today does not count (D-0184 point 4).
    """
    if isinstance(goals, Missing):
        return goals
    progress: list[GoalProgress] = []
    for goal in goals:
        days_left = (goal.deadline - today).days
        if isinstance(paid, Missing):
            achieved: bool | Missing = paid
        else:
            achieved = sum(1 for p in paid if p <= goal.deadline and p <= today) >= goal.clients
        progress.append(GoalProgress(goal=goal, days_left=days_left, achieved=achieved))
    return tuple(progress)
