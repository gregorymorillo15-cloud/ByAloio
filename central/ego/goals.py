"""Company goals and client payments counting (fase 2, paso 9; spec §2.1, D-0157, D-0158, D-0184).

Reads goals from the Meta line in CLAUDE.md and counts paid clients from the «Clientes pagados»
table of clientes/README.md. A client counts once, from its first payment (D-0184 point 1); a payment
dated after today does not count (D-0184 point 4). Pure calculation functions under 50 lines (ANBU 5).
Client names, amounts and cells of the table are never copied into notes or logs (ANBU 9): a note
says the row number. A row without the client's name is not counted (D-0186 (c)); names are compared
without bold marks, double spaces, capitals or accents (D-0186 (d)), keeping the «ñ» and ignoring
punctuation, markdown links and invisible characters (D-0194 point 1); a row only of dashes or empty
cells, as a template leaves it, is ignored (ANBU 10 bajo). Diagnostics dated after today do not count.
"""

from __future__ import annotations

import re
import unicodedata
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
_DIAG_SECTION = "Diagnósticos pagados"
_PAID_TABLE = "clientes pagados"
_DIAG_TABLE = "diagnósticos pagados"
# Fixed notes: the row number and the table, never a cell (ANBU 9 medio 1).
_ROW_NOTES = {
    "incompleta": "la fila {} de {} está incompleta (no se cuenta)",
    "sin cliente": "la fila {} de {} no dice el nombre del cliente (no se cuenta)",
    "fecha mala": "la fila {} de {} no tiene una fecha de pago válida (no se cuenta)",
    "futura": "la fila {} de {} tiene una fecha de pago en el futuro (no se cuenta)",
}

RowProblem = Literal["incompleta", "fecha mala", "sin cliente"]
# A cell of a template row: only dashes (-, –, —) or nothing (ANBU 10 bajo).
_DASH_CELL_RE = re.compile(r"[-\u2013\u2014]*")
# A markdown link «[text](address)»: only its text is the name (D-0194 point 1).
_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
# A reference link «[text][id]» is its text too; an image «![alt](address)» is not part of the name
# (D-0195 point 3).
_REFERENCE_LINK_RE = re.compile(r"\[([^\]]*)\]\[[^\]]*\]")
_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
# The tilde of the «ñ» (U+0303), built with chr(), never written literally (E-0039, E-0042).
_ENYE_TILDE = chr(0x0303)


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
    """Parses business goals from the Meta line in CLAUDE.md; two Meta lines are FALTA (ANBU 10 bajo)."""
    found = list(_META_LINE_RE.finditer(claude_md))
    if not found:
        return Missing(reason="no se encontró la línea de metas en CLAUDE.md")
    if len(found) > 1:
        return Missing(reason="hay más de una línea de metas en CLAUDE.md")
    line = found[0].group(1).strip()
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


def _read_rows(readme: str, section: str, table: str, *, with_client: bool) -> list[_PaidRow] | Missing:
    """Reads the rows of a payments table once, finding the columns by their headers (M7)."""
    found = _extract_table(readme, section)
    if isinstance(found, Missing):
        return found
    header, rows = found
    names = [cell.lower() for cell in header]
    if _DATE_HEADER not in names:
        return Missing(reason=f"la tabla de {table} no tiene la columna «Fecha de pago»")
    if with_client and _CLIENT_HEADER not in names:
        return Missing(reason=f"la tabla de {table} no tiene la columna «Cliente»")
    date_at = names.index(_DATE_HEADER)
    client_at = names.index(_CLIENT_HEADER) if with_client else None
    return [
        _read_row(number, row, len(header), date_at, client_at)
        for number, row in enumerate(rows, start=1)
        if not _is_template_row(row)
    ]


def _read_row(number: int, row: list[str], width: int, date_at: int, client_at: int | None) -> _PaidRow:
    """One data row: its client (when the table has that column), its date, or its problem."""
    if len(row) < width:
        return _PaidRow(number, "", None, "incompleta")
    client = "" if client_at is None else _client_key(row[client_at])
    paid_on = _parse_iso_date(row[date_at])
    if client_at is not None and not client:
        return _PaidRow(number, client, paid_on, "sin cliente")
    if paid_on is None:
        return _PaidRow(number, client, None, "fecha mala")
    return _PaidRow(number, client, paid_on, None)


def _is_template_row(row: list[str]) -> bool:
    """A row only of dashes or empty cells, as a table template leaves it: not a payment (ANBU 10 bajo)."""
    return all(_DASH_CELL_RE.fullmatch(cell.strip()) for cell in row)


def _client_key(name: str) -> str:
    """The client's name as compared (D-0186 (d), D-0194 point 1, D-0195 point 3): without images, only
    the text of a markdown link (inline or by reference), in small letters, keeping only letters and figures.
    Accents go, but the «ñ» stays; spaces, punctuation, bold marks, symbols and invisible characters are
    ignored. Empty when the cell has no letter nor figure.
    """
    plain = _IMAGE_RE.sub("", unicodedata.normalize("NFKC", name))
    plain = _REFERENCE_LINK_RE.sub(r"\1", _LINK_RE.sub(r"\1", plain)).casefold()
    kept: list[str] = []
    for char in unicodedata.normalize("NFD", plain):
        kind = unicodedata.category(char)[0]
        if kind in ("L", "N"):
            kept.append(char)
        elif char == _ENYE_TILDE and kept and kept[-1] == "n":
            kept.append(char)
    return unicodedata.normalize("NFC", "".join(kept))


def _rows_or_missing(
    readme: str | None, test_mode: bool, section: str, table: str, *, with_client: bool
) -> list[_PaidRow] | Missing:
    """The rows of a payments table, or Missing in test mode (clientes/ is never read) or without file."""
    if test_mode:
        return Missing(reason=_TEST_MODE_REASON)
    if readme is None:
        return Missing(reason="no hay archivo de clientes")
    return _read_rows(readme, section, table, with_client=with_client)


def _row_notes(rows: list[_PaidRow] | Missing, table: str, today: date) -> tuple[str, ...]:
    """A fixed note for each row that does not count, by its number, never copying a cell (ANBU 9)."""
    if isinstance(rows, Missing):
        return ()
    notes: list[str] = []
    for row in rows:
        if row.problem is not None:
            notes.append(_ROW_NOTES[row.problem].format(row.number, table))
        elif row.paid_on is not None and row.paid_on > today:
            notes.append(_ROW_NOTES["futura"].format(row.number, table))
    return tuple(notes)


def paid_clients(readme: str | None, test_mode: bool) -> tuple[date, ...] | Missing:
    """The first valid payment date of each client in «Clientes pagados», or Missing.

    A client that paid the advance and the balance counts once (D-0184 point 1). Future dates are
    kept here and left out by `goal_progress`, which knows today.
    """
    rows = _rows_or_missing(readme, test_mode, _PAID_SECTION, _PAID_TABLE, with_client=True)
    if isinstance(rows, Missing):
        return rows
    first: dict[str, date] = {}
    for row in rows:
        if (
            row.problem is None
            and row.paid_on is not None
            and (row.client not in first or row.paid_on < first[row.client])
        ):
            first[row.client] = row.paid_on
    return tuple(first.values())


def paid_notes(readme: str | None, test_mode: bool, *, today: date) -> tuple[str, ...]:
    """Notes for the rows of «Clientes pagados» that do not count, by row number, never copying a cell."""
    rows = _rows_or_missing(readme, test_mode, _PAID_SECTION, _PAID_TABLE, with_client=True)
    return _row_notes(rows, _PAID_TABLE, today)


def diagnostics_count(readme: str | None, test_mode: bool, *, today: date) -> int | Missing:
    """The paid diagnostics of the separate indicator table: only rows with a valid payment date up to
    today count (ANBU 10 medio, second reviewer 3); an incomplete row, a bad or future date or a row of
    dashes do not."""
    rows = _rows_or_missing(readme, test_mode, _DIAG_SECTION, _DIAG_TABLE, with_client=False)
    if isinstance(rows, Missing):
        return rows
    return sum(1 for row in rows if row.problem is None and row.paid_on is not None and row.paid_on <= today)


def diagnostics_notes(readme: str | None, test_mode: bool, *, today: date) -> tuple[str, ...]:
    """Notes for the rows of «Diagnósticos pagados» that do not count, by row number (twin of
    `paid_notes`)."""
    rows = _rows_or_missing(readme, test_mode, _DIAG_SECTION, _DIAG_TABLE, with_client=False)
    return _row_notes(rows, _DIAG_TABLE, today)


def goal_progress(
    goals: tuple[Goal, ...] | Missing,
    paid: tuple[date, ...] | Missing,
    today: date,
) -> tuple[GoalProgress, ...] | Missing:
    """Computes progress for each goal: days remaining and achieved status.

    A payment dated after today does not count (D-0184 point 4).
    """
    if isinstance(goals, Missing):
        if isinstance(paid, Missing):
            # Both fail: the FALTA says both reasons (ANBU 10 bajo).
            return Missing(reason=f"{goals.reason}; además, {paid.reason}")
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
