"""Reading the two fixed lines of an ESTADO.md: client wait and next billing (spec §2.2, D-0157, D-0165).

Only text: it does not know about GitHub. The lines are
`- **Esperando del cliente:** qué · desde AAAA-MM-DD HH:MM` (RD time) or `nada`, and
`- **Próximo cobro (solo clientes):** hito · monto USD · AAAA-MM-DD` or `no aplica` or `FALTA`.
What is not understood gives `Missing` with its reason in Spanish, never a supposed value and never
an exception. The template hint `_(…)_` at the end of a line is ignored (D-0165 point 1); lines inside
code blocks are examples and are ignored, as in `plan.py`. The same line written twice counts once
when it reads the same. The amount must look like a figure with an optional currency and is kept
exactly as written: Ego shows it and never computes with it (D-0165 point 2). No billing reason
repeats an amount. A wait dated in the future is returned as it is: step 7 checks it (D-0165 point 4).

A line with its label longer than `MAX_LINE_LENGTH` gives FALTA before any other reading, so a
hostile line never slows the reading (ANBU 9). The template hint cut on both sides (it still says
`AAAA-MM-DD` or `ejemplo:`) gives FALTA, never the template's own example. A milestone that starts
with the word «falta», in any writing, gives FALTA (D-0171 point 1). The reason of a bad wait date
copies the whole written line, so Gregory sees the context, even if it carries an amount or a cédula
(D-0177, risk accepted by Gregory); that reason is marked `copied`, so it only reaches the notes of
the report of the moment and never the traffic light saved in the database (D-0186 point 2).
Every written text that reaches a reason or `ClientWait.what` is cleaned first (D-0177 point 4):
hidden, control, text-direction and invisible-mark characters go away (the bad-date reason says so);
at most two marks per letter; its « » “ ” become ‹ › so it never closes Ego's own quote.
A «qué» with no letter or figure once cleaned gives FALTA.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from types import MappingProxyType
from typing import Literal

from ego.plan import next_fence

WAIT_LABEL = "Esperando del cliente"
BILLING_LABEL = "Próximo cobro (solo clientes)"

MAX_LINE_LENGTH = 500
# In a copied line (D-0177): controls and line breaks become a space; hidden and unassigned go away.
_BREAKING = frozenset({"Cc", "Zl", "Zp"})
_HIDDEN_IN_COPY = frozenset({"Cf", "Co", "Cs", "Cn"})
# Marks that draw nothing: variation selectors (they can hide a text only the AI reads), the
# grapheme joiner and the Khmer and Mongolian invisible ones (ANBU 9, 2026-11-05).
_INVISIBLE_MARKS = frozenset(
    map(
        chr,
        [
            *range(0xFE00, 0xFE10),
            *range(0xE0100, 0xE01F0),
            0x034F,
            0x17B4,
            0x17B5,
            *range(0x180B, 0x180E),
            0x180F,
        ],
    )
)
_MARKS = frozenset({"Mn", "Me"})
_MAX_MARKS = 2
# « » “ ” and the look-alikes ≪ ≫ 《 》 (ANBU 9): they never close Ego's own quote.
_OPENING_QUOTES = ("«", "“", chr(0x226A), chr(0x300A))
_CLOSING_QUOTES = ("»", "”", chr(0x226B), chr(0x300B))
_QUOTES = MappingProxyType({**dict.fromkeys(_OPENING_QUOTES, "‹"), **dict.fromkeys(_CLOSING_QUOTES, "›")})
_HIDDEN_NOTE = "; la línea traía caracteres ocultos que se quitaron"
# The last «· desde» separates the date; a «·» inside the «qué» stays in it.
_WAIT_RE = re.compile(r"^(.*)·[ \t]*desde\b[ \t]*(.*)$", re.IGNORECASE)
_WAIT_SINCE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})[ \t]+([0-9]{1,2}):([0-9]{2})$", re.ASCII)
_ISO_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$", re.ASCII)
_CURRENCY = r"(?:USD|US\$|RD\$|\$)"
_FIGURE = r"[0-9]+(?:[.,][0-9]+)*"
# A figure with its currency on exactly one side: `300 USD`, `RD$ 15,000`, `1.500,50 USD` (D-0166).
_AMOUNT_RE = re.compile(
    rf"^(?:{_CURRENCY}[ \t]*{_FIGURE}|{_FIGURE}[ \t]*{_CURRENCY})$", re.IGNORECASE | re.ASCII
)
# The kit template's own examples (estudio/metodo-aloio/plantillas/bitacora/ESTADO.md): never real.
_TEMPLATE_BILLING_DUE = date(2026, 11, 10)
_TEMPLATE_BILLING_FIGURE = "250"
_TEMPLATE_WAIT_SINCE = (2026, 11, 1, 11, 0)
_TEMPLATE_WAIT_WHAT = "las fotos de los productos"
_TEMPLATE_RE = re.compile(r"_\(|aaaa-mm-dd|(?:ej|emplo)\.?\s*:")
# Invisible fillers that are not format characters (Cf) nor marks (Mn, Me).
_FILLERS = frozenset(map(chr, (0x115F, 0x1160, 0x2800, 0x3164, 0xFFA0)))
_MILESTONE_EXTRA = frozenset("¡¿«»“”‘’–—·°ºª€£")
# «falta» not followed by a letter: `FALTA.`, `_FALTA_`, `falta definir`, but never «Faltante».
_FALTA_RE = re.compile(r"^falta(?![^\W\d_])", re.IGNORECASE)


@dataclass(frozen=True)
class Missing:
    """The FALTA of a calculation, with its reason in Spanish (shared by every calculation).

    `copied` marks a reason that carries text written by the project: it is shown only in the report of
    the moment and never saved in Ego's database (D-0186 point 2). It does not change equality.
    """

    reason: str
    copied: bool = field(default=False, compare=False)


# The FALTA of a missing «Esperando del cliente» line, compared by value (D-0186 (b), as M2).
NO_WAIT_LINE = Missing(reason=f"no está la línea «{WAIT_LABEL}» en ESTADO.md")
# The fixed reason that replaces a copied one in the traffic light and the database (D-0186 point 2).
WAIT_NOT_UNDERSTOOD = Missing(reason=f"la línea «{WAIT_LABEL}» no se entiende")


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
        is_mark, fence = next_fence(fence, line)
        if is_mark or fence is not None:
            continue
        if len(line) > MAX_LINE_LENGTH:
            if f"**{label}" in line:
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


def _plain(text: str) -> str:
    """`text` as it is seen: NFKC, without invisible characters, with single spaces."""
    seen = unicodedata.normalize("NFKC", text)
    hidden = {"Cf", "Mn", "Me"}
    kept = (char for char in seen if unicodedata.category(char) not in hidden and char not in _FILLERS)
    return " ".join("".join(kept).split())


def _is_template(value: str) -> bool:
    """The template hint left in the value, even cut on both sides (the hint is never a real value)."""
    return _TEMPLATE_RE.search(_plain(value).casefold()) is not None


def _is_readable(milestone: str) -> bool:
    """Only plain ASCII, Latin letters and a few Spanish signs: a look-alike letter is not read."""
    return all(
        " " <= char <= "~"
        or char in _MILESTONE_EXTRA
        or (char.isalpha() and unicodedata.name(char, "").startswith("LATIN"))
        for char in unicodedata.normalize("NFKC", milestone)
    )


def _is_falta(text: str) -> bool:
    """`text` says FALTA (D-0171): it starts with the word «falta» after any signs, in any writing,
    or it has the word FALTA in capitals anywhere, even with its letters apart."""
    plain = _plain(text)
    start = next((index for index, char in enumerate(plain) if char.isalnum()), len(plain))
    letters = "".join(char for char in plain if char.isalnum())
    return _FALTA_RE.match(plain[start:]) is not None or "FALTA" in letters


def _cleaned(value: str) -> tuple[str, bool]:
    """Written text made safe to show (D-0177 point 4), and whether something hidden was taken out.

    NFC first, so a Spanish accent written apart stays on its letter. A control or line-break
    character becomes a space; a hidden, direction, unassigned or invisible-mark one goes away; a
    letter keeps at most `_MAX_MARKS` marks on it; the quotes « » “ ” become ‹ › so the copy never
    closes Ego's own quote; spaces are single. Tabs count as spaces, not as hidden characters."""
    shown: list[str] = []
    hidden = False
    marks = 0
    for char in unicodedata.normalize("NFC", value):
        category = unicodedata.category(char)
        if char == "\t":
            shown.append(" ")
        elif category in _BREAKING:
            shown.append(" ")
            hidden = True
        elif category in _HIDDEN_IN_COPY or char in _FILLERS or char in _INVISIBLE_MARKS:
            hidden = True
        elif category in _MARKS:
            marks += 1
            if marks <= _MAX_MARKS:
                shown.append(char)
        else:
            marks = 0
            shown.append(_QUOTES.get(char, char))
    return " ".join("".join(shown).split()), hidden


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
    shown_what = _cleaned(what)[0]
    if not any(char.isalnum() for char in shown_what):
        return Missing(reason="falta qué se espera del cliente antes de «· desde»")
    if _plain(what).casefold() == "nada":
        return Missing(reason="la línea «Esperando del cliente» dice «nada» y a la vez una fecha")
    when = _WAIT_SINCE_RE.match(since)
    if when is None:
        shown, hidden = _cleaned(value)
        reason = f"la fecha de la espera no tiene la forma AAAA-MM-DD HH:MM (la línea dice «{shown}»)"
        return Missing(reason=reason + (_HIDDEN_NOTE if hidden else ""), copied=True)
    year, month, day, hour, minute = (int(part) for part in when.groups())
    try:
        start = datetime(year, month, day, hour, minute, tzinfo=tz)
    except ValueError:
        shown, hidden = _cleaned(value)
        reason = f"la fecha de la espera no existe (la línea dice «{shown}»)"
        return Missing(reason=reason + (_HIDDEN_NOTE if hidden else ""), copied=True)
    is_example = _plain(what).casefold() == _TEMPLATE_WAIT_WHAT
    if is_example and (year, month, day, hour, minute) == _TEMPLATE_WAIT_SINCE:
        return Missing(reason="la línea «Esperando del cliente» es el ejemplo de la plantilla")
    return ClientWait(what=shown_what, since=start)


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
    if not any(char.isalnum() for char in _plain(milestone)):
        return Missing(reason="el próximo cobro no dice el hito")
    if not _is_readable(milestone):
        return Missing(reason="el hito del próximo cobro trae caracteres que no se pueden leer")
    if _is_falta(milestone):
        return Missing(reason="el proyecto escribió FALTA en el hito del próximo cobro")
    if not _AMOUNT_RE.match(amount):
        return Missing(reason="el monto del próximo cobro no tiene forma de cifra con su moneda a un lado")
    figure = "".join(char for char in amount if char.isdigit()).lstrip("0")
    if not figure:
        return Missing(reason="el monto del próximo cobro es cero")
    written = _ISO_DATE_RE.match(due)
    if written is None:
        return Missing(reason="la fecha del próximo cobro no tiene la forma AAAA-MM-DD")
    try:
        day = date(*(int(part) for part in written.groups()))
    except ValueError:
        return Missing(reason=f"la fecha del próximo cobro no existe (dice «{due}»)")
    is_example = figure == _TEMPLATE_BILLING_FIGURE and "USD" in amount.upper()
    if is_example and day == _TEMPLATE_BILLING_DUE:
        return Missing(reason="la línea «Próximo cobro» es el ejemplo de la plantilla")
    return Billing(milestone=" ".join(milestone.split()), amount=amount, due=day)
