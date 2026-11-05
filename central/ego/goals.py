"""Company goals and client payments counting (fase 2, paso 9; spec §2.1, D-0157, D-0158).

Reads goals from the Meta line in CLAUDE.md and counts paid client rows from
clientes/README.md. Pure calculation functions under 50 lines (ANBU 5).
Client names and money amounts are never leaked in notes or logs (ANBU 9).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date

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
_ISO_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$", re.ASCII)
_DASH_DATE_RE = re.compile(r"^([0-9]{1,2})-([A-Za-z]{3})-([0-9]{4})$", re.ASCII)
_HEADING_RE = re.compile(r"^(#{1,3})\s+(.+)$", re.MULTILINE)

_TEST_MODE_REASON = "FALTA (modo pruebas: no se leen los clientes)"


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


def parse_goals(claude_md: str) -> tuple[Goal, ...] | Missing:
    """Parses business goals from the Meta line in CLAUDE.md."""
    match = _META_LINE_RE.search(claude_md)
    if match is None:
        return Missing(reason="no se encontró la línea de metas en CLAUDE.md")
    line = match.group(1).strip()
    matches = list(_GOAL_ITEM_RE.finditer(line))
    if not matches:
        return Missing(reason="la línea de metas en CLAUDE.md no tiene el formato esperado")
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


def _extract_table_rows(text: str, section_name: str) -> list[list[str]] | Missing:
    """Extracts table data rows from a section in a markdown document."""
    sec_pattern = re.compile(r"^(#{2,3})\s+" + re.escape(section_name) + r"\b", re.IGNORECASE | re.MULTILINE)
    match = sec_pattern.search(text)
    if match is None:
        return Missing(reason=f"no hay sección de {section_name.lower()}")
    start = match.end()
    next_match = _HEADING_RE.search(text, start)
    section_text = text[start : next_match.start()] if next_match else text[start:]

    rows: list[list[str]] = []
    has_header = False
    has_separator = False
    for line in section_text.splitlines():
        line = line.strip()
        if not (line.startswith("|") and line.endswith("|") and line.count("|") >= 2):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r"[-:]+", c) for c in cells):
            has_separator = True
            continue
        if not has_header:
            has_header = True
            continue
        rows.append(cells)
    if not has_header or not has_separator:
        return Missing(reason=f"no hay tabla de {section_name.lower()}")
    return rows


def paid_clients(readme: str | None, test_mode: bool) -> tuple[date, ...] | Missing:
    """Returns valid payment dates from the Clientes pagados table, or Missing."""
    if test_mode:
        return Missing(reason=_TEST_MODE_REASON)
    if readme is None:
        return Missing(reason="no hay archivo de clientes")
    rows = _extract_table_rows(readme, "Clientes pagados")
    if isinstance(rows, Missing):
        return rows
    dates: list[date] = []
    for row in rows:
        if len(row) < 3:
            continue
        parsed = _parse_iso_date(row[2])
        if parsed is not None:
            dates.append(parsed)
    return tuple(dates)


def paid_notes(readme: str | None, test_mode: bool = False) -> tuple[str, ...]:
    """Returns notes for invalid rows in Clientes pagados without leaking names or amounts."""
    if test_mode or readme is None:
        return ()
    rows = _extract_table_rows(readme, "Clientes pagados")
    if isinstance(rows, Missing):
        return ()
    notes: list[str] = []
    for row in rows:
        if len(row) < 3:
            notes.append("fila de clientes pagados incompleta (se ignora)")
            continue
        raw_date = row[2].strip()
        parsed = _parse_iso_date(raw_date)
        if parsed is None:
            notes.append(f"la fecha de pago «{raw_date}» no es válida (fila ignorada)")
    return tuple(notes)


def diagnostics_count(readme: str | None, test_mode: bool) -> int | Missing:
    """Returns the count of paid diagnostics from the separate indicator table."""
    if test_mode:
        return Missing(reason=_TEST_MODE_REASON)
    if readme is None:
        return Missing(reason="no hay archivo de clientes")
    rows = _extract_table_rows(readme, "Diagnósticos pagados")
    if isinstance(rows, Missing):
        return rows
    return len(rows)


def goal_progress(
    goals: tuple[Goal, ...] | Missing,
    paid: tuple[date, ...] | Missing,
    today: date,
) -> tuple[GoalProgress, ...] | Missing:
    """Computes progress for each goal: days remaining and achieved status."""
    if isinstance(goals, Missing):
        return goals
    progress: list[GoalProgress] = []
    for goal in goals:
        days_left = (goal.deadline - today).days
        if isinstance(paid, Missing):
            achieved: bool | Missing = paid
        else:
            achieved = sum(1 for p in paid if p <= goal.deadline) >= goal.clients
        progress.append(GoalProgress(goal=goal, days_left=days_left, achieved=achieved))
    return tuple(progress)
