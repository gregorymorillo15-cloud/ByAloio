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
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime, timezone
from typing import Literal

from ego.plan import FENCE_RE

WAIT_LABEL = "Esperando del cliente"
BILLING_LABEL = "Próximo cobro (solo clientes)"

_HINT_RE = re.compile(r"\s*_\(.*\)_$")
# The last «· desde» separates the date; a «·» inside the «qué» stays in it.
_WAIT_RE = re.compile(r"^(.*)·[ \t]*desde\b[ \t]*(.*)$", re.IGNORECASE)
_WAIT_SINCE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})[ \t]+([0-9]{1,2}):([0-9]{2})$", re.ASCII)
_ISO_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$", re.ASCII)
_CURRENCY = r"(?:USD|US\$|RD\$|\$)"
_FIGURE = r"[0-9]+(?:[.,][0-9]+)*"
# A figure with its currency on exactly one side: `300 USD`, `RD$ 15,000`, `1.500,50 USD` (D-0166).
_AMOUNT_RE = re.compile(rf"^(?:{_CURRENCY}[ \t]*{_FIGURE}|{_FIGURE}[ \t]*{_CURRENCY})$", re.IGNORECASE)
_FALTA_RE = re.compile(r"^falta\b", re.IGNORECASE)
_FALTA_ONLY_RE = re.compile(r"^falta$", re.IGNORECASE)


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
        found = line_re.match(line)
        if found is not None:
            values.append(_HINT_RE.sub("", found.group(1).strip()).strip())
        elif f"**{label}" in line:
            seen_label = True
    if values:
        return values
    if seen_label:
        return Missing(reason=f"la línea «{label}» no tiene la forma «- **{label}:** valor»")
    return Missing(reason=f"no está la línea «{label}» en ESTADO.md")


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
    found = _WAIT_RE.match(value)
    if found is None:
        return Missing(reason="lo que se espera del cliente no tiene la forma «qué · desde AAAA-MM-DD HH:MM»")
    what, since = found.group(1).strip(), found.group(2).strip()
    if not what:
        return Missing(reason="falta qué se espera del cliente antes de «· desde»")
    if "_(" in what:
        return Missing(reason="la línea «Esperando del cliente» trae la pista de la plantilla sin cerrar")
    when = _WAIT_SINCE_RE.match(since)
    if when is None:
        return Missing(reason=f"la fecha de la espera no tiene la forma AAAA-MM-DD HH:MM (dice «{since}»)")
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
    if "_(" in value:
        return Missing(reason="la línea «Próximo cobro» trae la pista de la plantilla sin cerrar")
    if "·" not in value and _FALTA_RE.match(value):
        return Missing(reason="el proyecto escribió FALTA en el próximo cobro")
    parts = [part.strip() for part in value.rsplit("·", 2)]
    if len(parts) != 3:
        return Missing(reason="el próximo cobro no tiene la forma «hito · monto USD · AAAA-MM-DD»")
    milestone, amount, due = parts
    if not milestone or _FALTA_ONLY_RE.match(milestone):
        return Missing(reason="el próximo cobro no dice el hito")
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
