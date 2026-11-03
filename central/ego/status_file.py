"""Reading the two fixed lines of an ESTADO.md: client wait and next billing (spec §2.2, D-0157, D-0165).

Only text: it does not know about GitHub. The lines are
`- **Esperando del cliente:** qué · desde AAAA-MM-DD HH:MM` (RD time) or `nada`, and
`- **Próximo cobro (solo clientes):** hito · monto USD · AAAA-MM-DD` or `no aplica` or `FALTA`.
What is not understood gives `Missing` with its reason in Spanish, never a supposed value and never
an exception. The template hint `_(…)_` at the end of a line is ignored (D-0165 point 1); lines inside
code blocks are examples and are ignored, as in `plan.py`. The same line written twice counts once
when it reads the same. The amount must look like a figure with an optional currency and is kept
exactly as written: Ego shows it and never computes with it (D-0165 point 2). No reason repeats an
amount. A wait dated in the future is returned as it is: step 7 checks it (D-0165 point 4).

A line with its label longer than `MAX_LINE_LENGTH` gives FALTA before any other reading, so a
hostile line never slows the reading (ANBU 9). The template hint cut on both sides (it still says
`AAAA-MM-DD` or `ejemplo:`) gives FALTA, never the template's own example. A milestone that starts
with the word «falta», in any writing, gives FALTA (D-0171 point 1); the reason of a bad wait date
copies what was written only when it looks like a short date (D-0171 point 2).
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from datetime import date, datetime, timezone
from typing import Literal

from ego.plan import FENCE_RE

WAIT_LABEL = "Esperando del cliente"
BILLING_LABEL = "Próximo cobro (solo clientes)"

MAX_LINE_LENGTH = 500
_DATE_CHARS = frozenset("0123456789 -:")
_MAX_SHOWN_DATE = 20
# The last «· desde» separates the date; a «·» inside the «qué» stays in it.
_WAIT_RE = re.compile(r"^(.*)·[ \t]*desde\b[ \t]*(.*)$", re.IGNORECASE)
_WAIT_SINCE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})[ \t]+([0-9]{1,2}):([0-9]{2})$", re.ASCII)
_ISO_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$", re.ASCII)
_CURRENCY = r"(?:USD|US\$|RD\$|\$)"
_FIGURE = r"[0-9]+(?:[.,][0-9]+)*"
# A figure with its currency on exactly one side: `300 USD`, `RD$ 15,000`, `1.500,50 USD` (D-0166).
_AMOUNT_RE = re.compile(rf"^(?:{_CURRENCY}[ \t]*{_FIGURE}|{_FIGURE}[ \t]*{_CURRENCY})$", re.IGNORECASE)
# «falta» not followed by a letter: `FALTA.`, `_FALTA_`, `falta definir`, but never «Faltante».
_FALTA_RE = re.compile(r"^falta(?![^\W\d_])", re.IGNORECASE)


@dataclass(frozen=True)
class Missing:
    """The FALTA of a calculation, with its reason in Spanish (shared by every calculation)."""

    reason: str


@dataclass(frozen=True)
class ClientWait:
    what: str
    since: datetime


@dataclass(frozen=True)
class Billing:
    milestone: str
    amount: str
    due: date


def _values(text: str, label: str) -> list[str] | Missing:
    """Every value of `- **label:** value` outside code blocks, without the `_(…)_` hint."""
    line_re = re.compile(r"^[ \t]*-[ \t]+\*\*" + re.escape(label) + r":\*\*(.*)$")
    values: list[str] = []
    seen_label = False
    fence: str | None = None
    for line in text.removeprefix("\ufeff").replace("\r\n", "\n").split("\n"):
        mark = FENCE_RE.match(line)
        if mark is not None:
            if fence is None:
                fence = mark.group(1)
            elif mark.group(1) == fence:
                fence = None
            continue
        if fence is not None:
            continue
        if len(line) > MAX_LINE_LENGTH:
            if label in line:
                too_long = f"más de {MAX_LINE_LENGTH} caracteres"
                return Missing(reason=f"la línea «{label}» es demasiado larga ({too_long})")
            continue
        found = line_re.match(line)
        if found is not None:
            values.append(_without_hint(found.group(1).strip()))
        elif f"**{label}" in line:
            seen_label = True
    if values:
        return values
    if seen_label:
        return Missing(reason=f"la línea «{label}» no tiene la forma «- **{label}:** valor»")
    return Missing(reason=f"no está la línea «{label}» en ESTADO.md")


def _without_hint(value: str) -> str:
    """The value without a closed `_(…)_` hint at its end, found without a regular expression."""
    start = value.find("_(")
    if start != -1 and value.endswith(")_") and start + 2 <= len(value) - 2:
        return value[:start].strip()
    return value


def _is_template(value: str) -> bool:
    """The template hint left in the value, even cut on both sides (the hint is never a real value)."""
    folded = value.casefold()
    return "_(" in value or "aaaa-mm-dd" in folded or "ejemplo:" in folded


def _is_falta(text: str) -> bool:
    """`text` starts with the word «falta» in any writing: bold, italics, invisible characters."""
    visible = "".join(char for char in text if unicodedata.category(char) != "Cf")
    return _FALTA_RE.match(visible.lstrip("*_ \t")) is not None


def _shown_date(since: str) -> str:
    """What a wait reason may copy: only a short text that looks like a date (D-0171 point 2)."""
    if since and len(since) <= _MAX_SHOWN_DATE and set(since) <= _DATE_CHARS:
        return f"dice «{since}»"
    return "lo escrito no parece una fecha"


def _one[T](results: list[T], label: str) -> T | Missing:
    """The single reading of a line written once or more; two different readings give FALTA."""
    distinct = list(dict.fromkeys(results))
    if len(distinct) > 1:
        return Missing(reason=f"la línea «{label}» está más de una vez con valores distintos")
    return distinct[0]


def parse_wait(text: str, tz: timezone) -> ClientWait | None | Missing:
    """What the project waits from the client, read in `tz`; `None` means «nada»."""
    values = _values(text, WAIT_LABEL)
    if isinstance(values, Missing):
        return values
    return _one([_wait(value, tz) for value in values], WAIT_LABEL)


def _wait(value: str, tz: timezone) -> ClientWait | None | Missing:
    if not value:
        return Missing(reason="la línea «Esperando del cliente» está vacía")
    if value.casefold() == "nada":
        return None
    if _is_template(value):
        return Missing(reason="la línea «Esperando del cliente» trae la pista de la plantilla")
    found = _WAIT_RE.match(value)
    if found is None:
        return Missing(reason="lo que se espera del cliente no tiene la forma «qué · desde AAAA-MM-DD HH:MM»")
    what, since = found.group(1).strip(), found.group(2).strip()
    if not what:
        return Missing(reason="falta qué se espera del cliente antes de «· desde»")
    when = _WAIT_SINCE_RE.match(since)
    if when is None:
        shown = _shown_date(since)
        return Missing(reason=f"la fecha de la espera no tiene la forma AAAA-MM-DD HH:MM ({shown})")
    year, month, day, hour, minute = (int(part) for part in when.groups())
    try:
        start = datetime(year, month, day, hour, minute, tzinfo=tz)
    except ValueError:
        return Missing(reason=f"la fecha de la espera no existe (dice «{since}»)")
    return ClientWait(what=" ".join(what.split()), since=start)


def parse_billing(text: str) -> Billing | Literal["no aplica"] | Missing:
    """The next billing of a client project; the amount is kept exactly as written."""
    values = _values(text, BILLING_LABEL)
    if isinstance(values, Missing):
        return values
    return _one([_billing(value) for value in values], BILLING_LABEL)


def _billing(value: str) -> Billing | Literal["no aplica"] | Missing:
    if not value:
        return Missing(reason="la línea «Próximo cobro» está vacía")
    if value.casefold() == "no aplica":
        return "no aplica"
    if _is_template(value):
        return Missing(reason="la línea «Próximo cobro» trae la pista de la plantilla")
    if "·" not in value and _is_falta(value):
        return Missing(reason="el proyecto escribió FALTA en el próximo cobro")
    parts = [part.strip() for part in value.rsplit("·", 2)]
    if len(parts) != 3:
        return Missing(reason="el próximo cobro no tiene la forma «hito · monto USD · AAAA-MM-DD»")
    milestone, amount, due = parts
    if not milestone.strip("*_ \t"):
        return Missing(reason="el próximo cobro no dice el hito")
    if _is_falta(milestone):
        return Missing(reason="el proyecto escribió FALTA en el hito del próximo cobro")
    if not _AMOUNT_RE.match(amount):
        return Missing(reason="el monto del próximo cobro no tiene forma de cifra con su moneda a un lado")
    written = _ISO_DATE_RE.match(due)
    if written is None:
        return Missing(reason="la fecha del próximo cobro no tiene la forma AAAA-MM-DD")
    try:
        day = date(*(int(part) for part in written.groups()))
    except ValueError:
        return Missing(reason=f"la fecha del próximo cobro no existe (dice «{due}»)")
    return Billing(milestone=" ".join(milestone.split()), amount=amount, due=day)
