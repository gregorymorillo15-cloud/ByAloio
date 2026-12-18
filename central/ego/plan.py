"""Reading a PLAN.md of the ALOIO method: phases, boxes, closing dates and percent (spec §2.2, D-0157).

Only text: it does not know about GitHub. A phase starts at a `### Fase …` heading and any other
heading of level 1 to 3 ends it; a done box carries its closing date at the end, `· AAAA-MM-DD`.
Nothing in the text breaks the reading: a strange date leaves the box done without date and a note.
Lines inside code blocks (``` or ~~~) are ignored. Only `- [ ]` boxes count (the kit defines no
other mark). A date that is not at the end (`· 2026-10-30. **La parte…`) is not a closing date and
leaves no note on purpose: old boxes are written that way and are not touched (D-0157 point 2).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date

# Words that mean a day, written where the date goes: a date attempt, never a valid one.
TIME_WORDS = frozenset({"hoy", "ayer", "anteayer", "mañana"})

_HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
_PHASE_RE = re.compile(r"^Fase\b")
_BOX_RE = re.compile(r"^[ \t]*- \[([ xX])\](?:[ \t]+(.*))?$")
# Only digits and separators: `2026-02-30`, `30-10-2026`, `2026/11/02`; not `D-0044` nor `3D`.
_DATE_LIKE_RE = re.compile(r"^[0-9][0-9./-]*$", re.ASCII)
_ISO_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$", re.ASCII)


@dataclass(frozen=True)
class Task:
    done: bool
    closed_on: date | None
    note: str | None


@dataclass(frozen=True)
class Phase:
    name: str
    tasks: tuple[Task, ...]


@dataclass(frozen=True)
class Plan:
    phases: tuple[Phase, ...]
    notes: tuple[str, ...]


def next_fence(fence: str | None, line: str) -> tuple[bool, str | None]:
    """Whether `line` is a code block mark, and the block still open after it.

    As in CommonMark, only a mark of the same character, as long or longer and with nothing after it,
    closes the block: «```js» inside a ```` block is part of the example.
    """
    mark = FENCE_RE.match(line)
    if mark is None:
        return False, fence
    run, rest = mark.group(1), mark.group(2)
    if fence is None:
        return True, run
    if run[0] == fence[0] and len(run) >= len(fence) and not rest.strip():
        return True, None
    return True, fence


def parse_plan(text: str, today: date) -> Plan:
    """Phases and boxes of a PLAN.md; boxes outside a `### Fase …` section are not counted."""
    phases: list[Phase] = []
    notes: list[str] = []
    name: str | None = None
    tasks: list[Task] = []
    outside = 0

    def close_phase() -> None:
        if name is not None:
            phases.append(Phase(name=name, tasks=tuple(tasks)))

    fence: str | None = None
    for line in text.removeprefix("\ufeff").replace("\r\n", "\n").split("\n"):
        is_mark, fence = next_fence(fence, line)
        if is_mark or fence is not None:
            continue
        heading = _HEADING_RE.match(line)
        if heading:
            level, title = len(heading.group(1)), heading.group(2) or ""
            if level == 3 and _PHASE_RE.match(title):
                close_phase()
                name, tasks = title, []
            elif level <= 3:
                close_phase()
                name, tasks = None, []
            continue
        box = _BOX_RE.match(line)
        if box is None:
            continue
        if name is None:
            outside += 1
            continue
        if box.group(1) == " ":
            tasks.append(Task(done=False, closed_on=None, note=None))
            continue
        closed_on, note = _closing_date((box.group(2) or "").rstrip(), today)
        tasks.append(Task(done=True, closed_on=closed_on, note=note))
        if note is not None:
            notes.append(note)

    close_phase()
    if outside:
        notes.append(_outside_note(outside))
    return Plan(phases=tuple(phases), notes=tuple(notes))


def _outside_note(count: int) -> str:
    """One note per plan with the number of boxes outside a phase, never their text (ANBU 10 medio)."""
    if count == 1:
        return "1 casilla del plan no está bajo un título «### Fase …» y no se cuenta."
    return f"{count} casillas del plan no están bajo un título «### Fase …» y no se cuentan."


def _closing_date(body: str, today: date) -> tuple[date | None, str | None]:
    """The date after the last «·» of a done box and, when it is strange, a Spanish note.

    What follows the «·» is a date attempt only when it is digits and separators or a word of
    TIME_WORDS; anything else (`· por WhatsApp`, `· Telegram`, `· D-0044`) is part of the name.
    """
    task_name, dot, raw = body.rpartition("·")
    raw = raw.strip()
    if not dot or not (_DATE_LIKE_RE.match(raw) or raw.lower() in TIME_WORDS):
        return None, None
    task_name = task_name.strip()
    match = _ISO_DATE_RE.match(raw)
    if match is None:
        return None, _strange(task_name, raw, "no tiene la forma AAAA-MM-DD")
    try:
        closed_on = date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
    except ValueError:
        return None, _strange(task_name, raw, "ese día no existe")
    if closed_on > today:
        return None, _strange(task_name, raw, "es una fecha en el futuro")
    return closed_on, None


def _strange(task_name: str, raw: str, why: str) -> str:
    return f"Fecha rara en «{task_name}»: «{raw}» {why}; la casilla cuenta como hecha, sin fecha."


def current_phase(plan: Plan) -> Phase | None:
    """The first phase with an open box; if all are complete, the last one with boxes."""
    with_boxes = [phase for phase in plan.phases if phase.tasks]
    for phase in with_boxes:
        if not all(task.done for task in phase.tasks):
            return phase
    return with_boxes[-1] if with_boxes else None


def phase_percent(phase: Phase) -> int | None:
    """Done boxes over all boxes, rounded down (never «100 %» with something pending)."""
    if not phase.tasks:
        return None
    return sum(task.done for task in phase.tasks) * 100 // len(phase.tasks)


def last_closed(plan: Plan) -> date | None:
    """The latest closing date among all phases."""
    dates = [task.closed_on for phase in plan.phases for task in phase.tasks if task.closed_on]
    return max(dates, default=None)
