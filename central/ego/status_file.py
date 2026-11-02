"""Reading the two fixed lines of an ESTADO.md: client wait and next billing (spec §2.2, D-0157, D-0165).

Only text: it does not know about GitHub. The lines are
`- **Esperando del cliente:** qué · desde AAAA-MM-DD HH:MM` (RD time) or `nada`, and
`- **Próximo cobro (solo clientes):** hito · monto USD · AAAA-MM-DD` or `no aplica` or `FALTA`.
What is not understood gives `Missing` with its reason in Spanish, never a supposed value and never
an exception. The template hint `_(…)_` at the end of a line is ignored (D-0165 point 1). The amount
is kept exactly as written, in any currency: Ego shows it and never computes with it (D-0165 point 2).
A wait dated in the future is returned as it is: step 7 checks it (D-0165 point 4).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime, timezone, tzinfo
from typing import Literal

WAIT_LABEL = "Esperando del cliente"
BILLING_LABEL = "Próximo cobro (solo clientes)"

_HINT_RE = re.compile(r"\s*_\(.*\)_$")
# The last «· desde» separates the date; a «·» inside the «qué» stays in it.
_WAIT_RE = re.compile(r"^(.*)·[ \t]*desde\b[ \t]*(.*)$", re.IGNORECASE)
_WAIT_SINCE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})[ \t]+([0-9]{1,2}):([0-9]{2})$", re.ASCII)
_ISO_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$", re.ASCII)
_DIGIT_RE = re.compile(r"[0-9]", re.ASCII)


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


def _field(text: str, label: str) -> str | Missing:
    """The value of `- **label:** value`, without the `_(…)_` hint; FALTA if absent or repeated apart."""
    line_re = re.compile(r"^[ \t]*-[ \t]+\*\*" + re.escape(label) + r":\*\*(.*)$")
    values: list[str] = []
    for line in text.removeprefix("﻿").replace("\r\n", "\n").split("\n"):
        found = line_re.match(line)
        if found is not None:
            value = _HINT_RE.sub("", found.group(1).strip()).strip()
            if value not in values:
                values.append(value)
    if not values:
        return Missing(reason=f"no está la línea «{label}» en ESTADO.md")
    if len(values) > 1:
        return Missing(reason=f"la línea «{label}» está más de una vez con valores distintos")
    return values[0]


def parse_wait(text: str, tz: tzinfo | timezone) -> ClientWait | None | Missing:
    """What the project waits from the client, read in `tz`; `None` means «nada»."""
    value = _field(text, WAIT_LABEL)
    if isinstance(value, Missing):
        return value
    if not value:
        return Missing(reason="la línea «Esperando del cliente» está vacía")
    if value.casefold() == "nada":
        return None
    found = _WAIT_RE.match(value)
    if found is None:
        return Missing(reason="lo que se espera del cliente no tiene la forma «qué · desde AAAA-MM-DD HH:MM»")
    what, since = found.group(1).strip(), found.group(2).strip()
    if not what:
        return Missing(reason="falta qué se espera del cliente antes de «· desde»")
    when = _WAIT_SINCE_RE.match(since)
    if when is None:
        return Missing(reason=f"la fecha de la espera no tiene la forma AAAA-MM-DD HH:MM (dice «{since}»)")
    year, month, day, hour, minute = (int(part) for part in when.groups())
    try:
        start = datetime(year, month, day, hour, minute, tzinfo=tz)
    except ValueError:
        return Missing(reason=f"la fecha de la espera no existe (dice «{since}»)")
    return ClientWait(what=what, since=start)


def parse_billing(text: str) -> Billing | Literal["no aplica"] | Missing:
    """The next billing of a client project; the amount is kept exactly as written."""
    value = _field(text, BILLING_LABEL)
    if isinstance(value, Missing):
        return value
    if not value:
        return Missing(reason="la línea «Próximo cobro» está vacía")
    if value.casefold() == "no aplica":
        return "no aplica"
    if value.casefold().startswith("falta"):
        return Missing(reason="el proyecto escribió FALTA en el próximo cobro")
    parts = [part.strip() for part in value.rsplit("·", 2)]
    if len(parts) != 3:
        return Missing(reason="el próximo cobro no tiene la forma «hito · monto USD · AAAA-MM-DD»")
    milestone, amount, due = parts
    if not milestone:
        return Missing(reason="el próximo cobro no dice el hito")
    if not _DIGIT_RE.search(amount):
        return Missing(reason="el próximo cobro no dice el monto")
    written = _ISO_DATE_RE.match(due)
    if written is None:
        return Missing(reason=f"la fecha del próximo cobro no tiene la forma AAAA-MM-DD (dice «{due}»)")
    try:
        day = date(*(int(part) for part in written.groups()))
    except ValueError:
        return Missing(reason=f"la fecha del próximo cobro no existe (dice «{due}»)")
    return Billing(milestone=milestone, amount=amount, due=day)
