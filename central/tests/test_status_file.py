"""Reading the two fixed lines of an ESTADO.md: client wait and next billing (fase 2, paso 6).

Rules under test (plan `docs/planes/2026-11-02-fase-2.md`, step 6 and risk 3; D-0157 points 3 and 4;
spec `docs/especificacion/ego-v1.md` §2.2; D-0161):
- `- **Esperando del cliente:** qué · desde AAAA-MM-DD HH:MM` (RD time, given as `tz`), or `nada`;
- `- **Próximo cobro (solo clientes):** hito · monto USD · AAAA-MM-DD`, or `no aplica`, or `FALTA`;
- what is not understood gives `Missing` with its reason in Spanish, never a supposed value and
  never an exception; the amount is kept exactly as written (Ego shows it, it never computes with it).

Tolerance used here (the plan's principle «lo que no se entiende da FALTA»): differences that do not
change any value (spaces, Windows line endings, BOM, case of the fixed words `nada` / `no aplica`)
are accepted; anything that would need guessing a value (a missing minute, a missing hour, another
date order, another separator than «·», two different lines) gives `Missing`. The cases marked
«propuesta» are not written in the plan: ANBU 4 left them as doubts in its report.
"""

import time
import unicodedata
from dataclasses import FrozenInstanceError
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import pytest

from ego.status_file import Billing, ClientWait, Missing, parse_billing, parse_wait
from tests.esperados import CASES, NOW, RD, VIVO_DIR

TODAY = NOW.date()  # 2026-11-04, the fixed day of the whole phase

WAIT = "- **Esperando del cliente:** "
BILL = "- **Próximo cobro (solo clientes):** "


def estado(*lines: str) -> str:
    """A small ESTADO.md header with the given lines (LF endings)."""
    head = "# Estado del proyecto\n\n_Última actualización: 2026-11-03 20:00 · por: prueba_\n\n"
    return head + "- **Tipo:** cliente\n" + "".join(f"{line}\n" for line in lines)


def fixture_estado_raw(case: str) -> str:
    """The fixture exactly as it is on disk (with its Windows line endings, if any)."""
    path: Path = VIVO_DIR / "proyectos" / case / "ESTADO.md"
    return path.read_bytes().decode("utf-8")


def assert_missing(result: object) -> None:
    assert isinstance(result, Missing), result
    assert isinstance(result.reason, str) and result.reason.strip()


# --- what we wait from the client ----------------------------------------------------------------


def test_wait_example_of_d0157() -> None:
    text = estado(WAIT + "los clips r1–r5 de la asesora · desde 2026-10-28 15:00")
    assert parse_wait(text, RD) == ClientWait(
        what="los clips r1–r5 de la asesora",
        since=datetime(2026, 10, 28, 15, 0, tzinfo=RD),
    )


def test_wait_hour_is_in_the_given_timezone() -> None:
    """The hour is read in the zone it receives (`Config.tz`), never in the machine's or in UTC."""
    line = WAIT + "las fotos · desde 2026-11-01 11:00"
    in_rd = parse_wait(estado(line), RD)
    in_utc = parse_wait(estado(line), UTC)
    assert isinstance(in_rd, ClientWait) and isinstance(in_utc, ClientWait)
    assert in_rd.since.utcoffset() == timedelta(hours=-4)
    assert in_rd.since - in_utc.since == timedelta(hours=4)  # 11:00 RD is 15:00 UTC


@pytest.mark.parametrize("value", ["nada", "Nada", "NADA"])  # «NADA»: propuesta (same word, no value)
def test_wait_nothing(value: str) -> None:
    assert parse_wait(estado(WAIT + value), RD) is None


@pytest.mark.parametrize(
    "value",
    [
        "",  # label with nothing after it
        "las fotos",  # no «desde»
        "las fotos · 2026-11-01 11:00",  # «·» but no «desde»
        "las fotos desde 2026-11-01 11:00",  # no «·» (risk 3 of the plan)
        "las fotos - desde 2026-11-01 11:00",  # another separator instead of «·»
        "las fotos · desde 2026-11-01 25:00",  # impossible hour (plan)
        "las fotos · desde 2026-11-01 11:60",  # impossible minute
        "las fotos · desde 2026-02-30 10:00",  # impossible day
        "las fotos · desde 01-11-2026 11:00",  # day first
        "las fotos · desde 2026/11/01 11:00",  # other separator in the date
        "las fotos · desde 2026–11–01 11:00",  # en dashes in the date
        "las fotos · desde 2026-11-01 11",  # hour without minutes (propuesta)
        "las fotos · desde 2026-11-01",  # «desde» without hour (propuesta)
        "las fotos · desde ayer",  # a word
        "las fotos · desde",  # nothing after «desde»
        "· desde 2026-11-01 11:00",  # no «qué» (propuesta)
        "FALTA",  # written as missing
        "nada todavía",  # not exactly «nada»
    ],
)
def test_wait_line_missing_or_broken(value: str) -> None:
    assert_missing(parse_wait(estado(WAIT + value), RD))


def test_wait_without_the_line() -> None:
    assert_missing(parse_wait(estado(BILL + "no aplica"), RD))


@pytest.mark.parametrize("text", ["", "\n\n  \n", "# Estado del proyecto\n"])
def test_wait_empty_text(text: str) -> None:
    assert_missing(parse_wait(text, RD))


@pytest.mark.parametrize(
    "line",
    [
        WAIT + "las fotos · desde 2026-11-01 11:00   ",  # trailing spaces
        WAIT + "  las fotos  ·  desde 2026-11-01 11:00",  # spaces around the value and the «·»
        "- **Esperando del cliente:**   las fotos · desde 2026-11-01 11:00\t",  # tab at the end
    ],
)
def test_wait_tolerates_extra_spaces(line: str) -> None:
    assert parse_wait(estado(line), RD) == ClientWait(
        what="las fotos", since=datetime(2026, 11, 1, 11, 0, tzinfo=RD)
    )


def test_wait_windows_line_endings_and_bom() -> None:
    text = estado(WAIT + "las fotos · desde 2026-11-01 11:00")
    expected = parse_wait(text, RD)
    assert isinstance(expected, ClientWait)
    assert parse_wait(text.replace("\n", "\r\n"), RD) == expected
    # BOM right before the line itself (a file whose first line is this one)
    assert parse_wait("\ufeff" + WAIT + "las fotos · desde 2026-11-01 11:00\r\n", RD) == expected
    assert parse_wait("\ufeff" + WAIT + "nada\n", RD) is None


def test_wait_middle_dot_inside_what() -> None:
    """Only the last «· desde» separates the date (propuesta): a «·» in the «qué» stays in it."""
    text = estado(WAIT + "los clips · parte 1 · desde 2026-10-28 15:00")
    result = parse_wait(text, RD)
    assert isinstance(result, ClientWait)
    assert result.what == "los clips · parte 1"
    assert result.since == datetime(2026, 10, 28, 15, 0, tzinfo=RD)


def test_wait_repeated_line_with_different_values() -> None:
    """Two lines that disagree: choosing one would be guessing (propuesta: FALTA)."""
    text = estado(WAIT + "nada", WAIT + "las fotos · desde 2026-11-01 11:00")
    assert_missing(parse_wait(text, RD))


def test_wait_template_hint_is_not_a_real_wait() -> None:
    """The kit template line, copied as it is, carries an example with a date inside its hint.

    It must never become a real wait (it would give a false «80 horas esperando al cliente»).
    Propuesta: the `_(…)_` hint is ignored and the value is «nada» (None).
    """
    line = (
        WAIT + "nada _(o: qué · desde AAAA-MM-DD HH:MM, en hora de RD; "
        "ejemplo: las fotos de los productos · desde 2026-11-01 11:00)_"
    )
    result = parse_wait(estado(line), RD)
    assert not isinstance(result, ClientWait)
    assert result is None or isinstance(result, Missing)


def test_wait_reads_only_its_own_line() -> None:
    text = estado(
        "- **Fase del plan (`docs/PLAN.md`):** fase 1 · desde 2026-10-01 09:00",
        WAIT + "nada",
        BILL + "entrega final · 450 USD · 2026-11-20",
        "",
        "## Próximos pasos",
        "1. Seguimos esperando del cliente las fotos · desde 2026-11-01 11:00.",
    )
    assert parse_wait(text, RD) is None


# --- next billing --------------------------------------------------------------------------------


def test_billing_fixed_form() -> None:
    text = estado(BILL + "segundo 50 % · 300 USD · 2026-11-13")
    assert parse_billing(text) == Billing(milestone="segundo 50 %", amount="300 USD", due=date(2026, 11, 13))


@pytest.mark.parametrize("value", ["no aplica", "No aplica", "NO APLICA"])  # mayúsculas: propuesta
def test_billing_no_aplica(value: str) -> None:
    assert parse_billing(estado(BILL + value)) == "no aplica"


@pytest.mark.parametrize(
    "value",
    [
        "FALTA",  # as Best Vacations and J-ROD write it today
        "Falta",
        "FALTA (el cliente no ha confirmado la fecha)",
    ],
)
def test_billing_falta_is_missing_not_an_error(value: str) -> None:
    assert_missing(parse_billing(estado(BILL + value)))


@pytest.mark.parametrize("amount", ["1,500 USD", "1.500,50 USD", "300.00 USD", "300 USD"])
def test_billing_amount_kept_as_written(amount: str) -> None:
    result = parse_billing(estado(BILL + f"entrega final · {amount} · 2026-11-20"))
    assert isinstance(result, Billing)
    assert result.amount == amount and isinstance(result.amount, str)  # never converted to a number


def test_billing_other_currency_is_never_converted() -> None:
    """«RD$» is not the fixed form («monto USD»). Whatever is decided, the amount is never changed.

    Propuesta: keep it as written (Ego only shows it); ANBU 9 and Gregory decide.
    """
    result = parse_billing(estado(BILL + "anticipo · RD$ 15,000 · 2026-11-20"))
    if isinstance(result, Billing):
        assert result.amount == "RD$ 15,000"
        assert result.milestone == "anticipo" and result.due == date(2026, 11, 20)
    else:
        assert_missing(result)


@pytest.mark.parametrize(
    "raw",
    [
        "2026-02-30",  # impossible day
        "2026-13-01",  # impossible month
        "13-11-2026",  # day first
        "2026/11/13",  # other separator
        "2026–11–13",  # en dashes
        "13 de noviembre",  # words
        "pronto",
    ],
)
def test_billing_bad_date(raw: str) -> None:
    assert_missing(parse_billing(estado(BILL + f"segundo 50 % · 300 USD · {raw}")))


def test_billing_past_date_is_kept() -> None:
    """A due date already passed is still a billing: step 7 says «venció hace 1 día»."""
    result = parse_billing(estado(BILL + "segundo 50 % · 300 USD · 2026-11-03"))
    assert result == Billing(milestone="segundo 50 %", amount="300 USD", due=date(2026, 11, 3))


@pytest.mark.parametrize(
    "value",
    [
        "",  # label with nothing after it
        "segundo 50 % · 300 USD",  # no date
        "segundo 50 % · 2026-11-13",  # no amount
        "segundo 50 % - 300 USD - 2026-11-13",  # dashes instead of «·» (risk 3)
        "segundo 50 %, 300 USD, 2026-11-13",  # commas instead of «·»
        "segundo 50 % 300 USD 2026-11-13",  # no «·» at all
        "· 300 USD · 2026-11-13",  # empty milestone
        "segundo 50 % ·  · 2026-11-13",  # empty amount
    ],
)
def test_billing_broken_form(value: str) -> None:
    assert_missing(parse_billing(estado(BILL + value)))


def test_template_line_without_form() -> None:
    """The old template line (before D-0161) gives FALTA and breaks nothing."""
    assert_missing(parse_billing(estado(BILL + "hito, monto y tareas que faltan")))


def test_billing_template_hint_is_not_a_real_billing() -> None:
    """The kit template line, copied as it is, carries an example billing inside its hint.

    It must never become a real billing. Propuesta: the `_(…)_` hint is ignored: «no aplica».
    """
    line = BILL + (
        "no aplica _(o: hito · monto USD · AAAA-MM-DD, ejemplo: primer 50 % · 250 USD · 2026-11-10; o FALTA)_"
    )
    result = parse_billing(estado(line))
    assert not isinstance(result, Billing)
    assert result == "no aplica" or isinstance(result, Missing)


def test_billing_without_the_line() -> None:
    assert_missing(parse_billing(estado(WAIT + "nada")))


@pytest.mark.parametrize("text", ["", "\n\n  \n", "# Estado del proyecto\n"])
def test_billing_empty_text(text: str) -> None:
    assert_missing(parse_billing(text))


def test_billing_tolerates_spaces_windows_endings_and_bom() -> None:
    expected = Billing(milestone="segundo 50 %", amount="300 USD", due=date(2026, 11, 13))
    assert parse_billing(estado(BILL + "  segundo 50 %  ·  300 USD  ·  2026-11-13   ")) == expected
    windows = estado(BILL + "segundo 50 % · 300 USD · 2026-11-13").replace("\n", "\r\n")
    assert parse_billing(windows) == expected
    assert parse_billing("\ufeff" + BILL + "segundo 50 % · 300 USD · 2026-11-13\r\n") == expected


def test_billing_repeated_line_with_different_values() -> None:
    """Two lines that disagree: choosing one would be guessing (propuesta: FALTA)."""
    text = estado(BILL + "segundo 50 % · 300 USD · 2026-11-13", BILL + "no aplica")
    assert_missing(parse_billing(text))


def test_billing_reads_only_its_own_line() -> None:
    text = estado(
        WAIT + "las fotos · desde 2026-11-01 11:00",
        BILL + "no aplica",
        "",
        "## Próximos pasos",
        "1. Cobrar el anticipo · 300 USD · 2026-11-13.",
    )
    assert parse_billing(text) == "no aplica"


# --- shared values -------------------------------------------------------------------------------


def test_values_are_frozen() -> None:
    missing = Missing(reason="no está la línea")
    wait = ClientWait(what="las fotos", since=datetime(2026, 11, 1, 11, 0, tzinfo=RD))
    billing = Billing(milestone="anticipo", amount="300 USD", due=date(2026, 11, 13))
    with pytest.raises(FrozenInstanceError):
        missing.reason = "otra"  # type: ignore[misc]
    with pytest.raises(FrozenInstanceError):
        wait.what = "otra"  # type: ignore[misc]
    with pytest.raises(FrozenInstanceError):
        billing.amount = "1 USD"  # type: ignore[misc]
    assert Missing(reason="x") == Missing(reason="x")  # compared by value, shared by every calculation


# --- the fixture repository and the real brain ---------------------------------------------------

FIXTURE_WAITS = {"cliente-quieto": "las fotos de los productos de la ferretería"}


@pytest.mark.parametrize("case", sorted(CASES))
def test_fixture_cases_match_known_answers(case: str) -> None:
    """Every ESTADO.md of `tests/casos/vivo/proyectos/`, read as it is on disk, against esperados.py."""
    expected = CASES[case]
    text = fixture_estado_raw(case)

    wait = parse_wait(text, RD)
    if case == "vacio":
        assert_missing(wait)  # empty ESTADO.md: the line is not there (its LEEME.md)
    elif case in FIXTURE_WAITS:
        assert isinstance(wait, ClientWait)
        assert wait.what == FIXTURE_WAITS[case]
        hours = int((NOW - wait.since).total_seconds() // 3600)
        assert f"{hours} horas esperando al cliente" in expected.reasons  # 80 hours
    else:
        assert wait is None

    billing = parse_billing(text)
    if expected.billing == "FALTA":
        assert_missing(billing)
    elif expected.billing == "no aplica":
        if case == "vacio":
            assert_missing(billing)  # step 7 turns it into «no aplica» because it is an own product
        else:
            assert billing == "no aplica"
    else:
        assert isinstance(billing, Billing)
        assert f"{billing.milestone} · {billing.amount} · {billing.due.isoformat()}" == expected.billing
        assert (billing.due - TODAY).days == expected.billing_days


def test_fixture_reads_the_same_with_unix_line_endings() -> None:
    for case in CASES:
        raw = fixture_estado_raw(case)
        unix = raw.replace("\r\n", "\n")
        assert parse_wait(unix, RD) == parse_wait(raw, RD), case
        assert parse_billing(unix) == parse_billing(raw), case


# Copied from `docs/bitacora/ESTADO.md` of the brain on 2026-11-02 (long lines shortened).
BRAIN_ESTADO = (
    "# Estado del proyecto\n"
    "\n"
    "_Última actualización: 2026-11-02 · por: cierre de la sesión del historial de Gemini y los pasos 3 y 5 "
    "de la fase 2 de Ego, en la PC (Claude)_\n"
    "\n"
    "- **Proyecto:** ALOIO HQ: el cerebro de ALOIO STUDIOS y la central (Ego)\n"
    "- **Tipo:** interno de la empresa\n"
    "- **Fase del plan (`docs/PLAN.md`):** pieza 0 (Gedo Mazo) en curso; **fase 1 de Ego v1 cerrada el "
    "2026-11-02 con la lectura real (D-0119, D-0155)**\n"
    "- **Semáforo:** verde (avance: fase 2 de Ego con los pasos 1 a 4 hechos)\n"
    "- **Esperando del cliente:** nada\n"
    "- **Próximo cobro (solo clientes):** no aplica\n"
    "- **Foco (D-0135 (WEB)):** terminó la etapa de agregar revisiones.\n"
    "\n"
    "## Qué funciona hoy\n"
)


def test_brain_estado_shape() -> None:
    assert parse_wait(BRAIN_ESTADO, RD) is None
    assert parse_billing(BRAIN_ESTADO) == "no aplica"


# --- ANBU 5 review of 2026-11-02 (A1, A2 and the medium findings) -------------------------------


@pytest.mark.parametrize(
    "value",
    [
        "300 USD · segundo 50 % · 2026-11-13",  # parts in another order (A1)
        "anticipo · 2 cuotas · 2026-11-13",  # a number that is not an amount (A1)
        "anticipo · USD · 2026-11-13",  # currency without the number
    ],
)
def test_billing_amount_must_look_like_an_amount(value: str) -> None:
    assert_missing(parse_billing(estado(BILL + value)))


@pytest.mark.parametrize("amount", ["USD 300", "US$ 300", "$300", "RD$15,000", "300usd"])
def test_billing_other_amount_writings_kept(amount: str) -> None:
    result = parse_billing(estado(BILL + f"anticipo · {amount} · 2026-11-13"))
    assert isinstance(result, Billing) and result.amount == amount


def test_billing_bad_date_reason_never_repeats_the_amount() -> None:
    """With the parts swapped the third one is the amount: the reason must not carry it (ANBU 5)."""
    result = parse_billing(estado(BILL + "anticipo · 2026-11-13 · 300 USD"))
    assert_missing(result)
    assert isinstance(result, Missing) and "300" not in result.reason


FENCED_EXAMPLE = [
    "```",
    WAIT + "las fotos · desde 2026-11-01 11:00",
    BILL + "anticipo · 300 USD · 2026-11-13",
    "```",
]


def test_lines_inside_code_blocks_are_ignored() -> None:
    """An example in a code block is not the real line (A2).

    Alone it is FALTA; next to the real line it is ignored.
    """
    only_example = estado(*FENCED_EXAMPLE)
    assert_missing(parse_wait(only_example, RD))
    assert_missing(parse_billing(only_example))
    tildes = [line.replace("```", "~~~") for line in FENCED_EXAMPLE]
    with_real = estado(WAIT + "nada", BILL + "no aplica", *tildes)
    assert parse_wait(with_real, RD) is None
    assert parse_billing(with_real) == "no aplica"


@pytest.mark.parametrize(
    "value",
    ["Faltante del pago · 250 USD · 2026-11-20", "Segundo pago, falta poco · 250 USD · 2026-11-20"],
)
def test_billing_word_like_falta_is_still_read(value: str) -> None:
    """«Faltante» is not the word «falta», and «falta» later in the milestone is not its start (D-0171)."""
    result = parse_billing(estado(BILL + value))
    assert isinstance(result, Billing) and result.amount == "250 USD"


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("no aplica", "No aplica"),
        ("segundo 50 % · 300 USD · 2026-11-13", "segundo 50 %  ·  300 USD · 2026-11-13"),
    ],
)
def test_billing_repeated_line_with_the_same_value(first: str, second: str) -> None:
    assert parse_billing(estado(BILL + first, BILL + second)) == parse_billing(estado(BILL + first))


def test_wait_repeated_line_with_the_same_value() -> None:
    text = estado(WAIT + "las fotos · desde 2026-11-01 11:00", WAIT + "las fotos  ·  desde 2026-11-01 11:00")
    assert parse_wait(text, RD) == ClientWait(what="las fotos", since=datetime(2026, 11, 1, 11, 0, tzinfo=RD))


@pytest.mark.parametrize(
    "line",
    [
        "- **Próximo cobro (solo clientes)**: no aplica",  # colon outside the bold
        "* **Próximo cobro (solo clientes):** no aplica",  # another bullet
    ],
)
def test_label_in_another_form_says_so(line: str) -> None:
    result = parse_billing(estado(line))
    assert isinstance(result, Missing) and "forma" in result.reason


def test_wait_cut_template_hint_is_missing() -> None:
    """The template hint copied without its closing `)_` must not become a wait."""
    assert_missing(parse_wait(estado(WAIT + "nada _(ej.: las fotos · desde 2026-11-01 11:00"), RD))


def test_other_fence_mark_inside_a_block_does_not_close_it() -> None:
    """A `~~~` inside a ``` block is part of the example: only the same mark closes it (as in plan.py)."""
    text = estado("```", "~~~", WAIT + "las fotos · desde 2026-11-01 11:00", "```", WAIT + "nada")
    assert parse_wait(text, RD) is None


# --- ANBU 5 second review of 2026-11-02 (N2 to N4) ----------------------------------------------


def test_billing_cut_template_hint_is_missing() -> None:
    """The kit template line without its closing `; o FALTA)_` must not become a 250 USD billing (N2)."""
    line = BILL + "no aplica _(o: hito · monto USD · AAAA-MM-DD, ejemplo: primer 50 % · 250 USD · 2026-11-10"
    assert_missing(parse_billing(estado(line)))


@pytest.mark.parametrize("milestone", ["FALTA", "falta", "Falta"])
def test_billing_milestone_falta_is_missing(milestone: str) -> None:
    """The project marked the milestone as missing: it is never shown as a real billing (N3)."""
    assert_missing(parse_billing(estado(BILL + f"{milestone} · 300 USD · 2026-11-13")))


@pytest.mark.parametrize("amount", ["USD 300 USD", "1.2.3,,", "300,", ".300 USD"])
def test_billing_odd_amount_is_missing(amount: str) -> None:
    result = parse_billing(estado(BILL + f"anticipo · {amount} · 2026-11-13"))
    assert isinstance(result, Missing) and "cifra" in result.reason


@pytest.mark.parametrize("amount", ["300", "1,500", "15.000,50"])
def test_billing_amount_without_currency_is_missing(amount: str) -> None:
    """300 USD and RD$ 300 are very different: without its currency the amount is FALTA (D-0166)."""
    result = parse_billing(estado(BILL + f"anticipo · {amount} · 2026-11-13"))
    assert isinstance(result, Missing) and "moneda" in result.reason


# --- ANBU 9 review of 2026-11-02 and D-0171 ------------------------------------------------------

ZWSP, BOM, WJ = chr(0x200B), chr(0xFEFF), chr(0x2060)  # invisible characters, built with chr (E-0042)
FAST = 1.0  # seconds: a hostile line must never stall the reading of every project


def _line_of(prefix: str, suffix: str, total: int) -> str:
    """A line `prefix + filler + suffix` of exactly `total` characters (filler of «x»)."""
    line = prefix + "x" * (total - len(prefix) - len(suffix)) + suffix
    assert len(line) == total
    return line


def test_wait_line_too_long_is_missing() -> None:
    result = parse_wait(estado(WAIT + "x" * 501 + " · desde 2026-11-01 11:00"), RD)
    assert isinstance(result, Missing) and "larga" in result.reason


def test_billing_line_too_long_is_missing() -> None:
    result = parse_billing(estado(BILL + "x" * 501 + " · 300 USD · 2026-11-13"))
    assert isinstance(result, Missing) and "larga" in result.reason


def test_wait_line_of_exactly_500_is_read_and_501_is_not() -> None:
    """The limit is the whole line: 500 characters is still read, one more is FALTA."""
    suffix = " · desde 2026-11-01 11:00"
    at_limit = parse_wait(estado(_line_of(WAIT, suffix, 500)), RD)
    assert isinstance(at_limit, ClientWait)
    assert at_limit.since == datetime(2026, 11, 1, 11, 0, tzinfo=RD)
    over = parse_wait(estado(_line_of(WAIT, suffix, 501)), RD)
    assert isinstance(over, Missing) and "larga" in over.reason


def test_billing_line_of_exactly_500_is_read_and_501_is_not() -> None:
    suffix = " · 300 USD · 2026-11-13"
    at_limit = parse_billing(estado(_line_of(BILL, suffix, 500)))
    assert isinstance(at_limit, Billing)
    assert at_limit.amount == "300 USD" and at_limit.due == date(2026, 11, 13)
    over = parse_billing(estado(_line_of(BILL, suffix, 501)))
    assert isinstance(over, Missing) and "larga" in over.reason


HOSTILE_VALUES = [
    "nada " + "_( " * 30000,  # many hint openings, never closed
    "nada" + " " * 100000 + "x",  # a long run of spaces before the end
    ("· " + " " * 98 + "desde") * 1000,  # «· desde» repeated
    "las fotos · desde " + "1" * 100000,  # a huge «desde»
]
HOSTILE_IDS = ["open-hints", "spaces", "repeated-desde", "huge-desde"]


@pytest.mark.parametrize("value", HOSTILE_VALUES, ids=HOSTILE_IDS)
def test_wait_hostile_long_line_is_fast_and_missing(value: str) -> None:
    start = time.perf_counter()
    result = parse_wait(estado(WAIT + value), RD)
    elapsed = time.perf_counter() - start
    assert isinstance(result, Missing) and "larga" in result.reason
    assert elapsed < FAST, f"{elapsed:.2f} s"


@pytest.mark.parametrize(
    "value",
    [*HOSTILE_VALUES, "anticipo · 300 USD · " + "2026-11-13 " * 10000],
    ids=[*HOSTILE_IDS, "repeated-date"],
)
def test_billing_hostile_long_line_is_fast_and_missing(value: str) -> None:
    start = time.perf_counter()
    result = parse_billing(estado(BILL + value))
    elapsed = time.perf_counter() - start
    assert isinstance(result, Missing) and "larga" in result.reason
    assert elapsed < FAST, f"{elapsed:.2f} s"


def test_long_line_without_label_does_not_block_the_real_line() -> None:
    """A huge line elsewhere in ESTADO.md is not ours: the real lines are still read."""
    text = estado("_(" * 200000, WAIT + "nada", BILL + "no aplica")
    start = time.perf_counter()
    assert parse_wait(text, RD) is None
    assert parse_billing(text) == "no aplica"
    assert time.perf_counter() - start < FAST


@pytest.mark.parametrize(
    "milestone",
    [
        "FALTA.",
        "**FALTA**",
        "_FALTA_",
        "FALTA (hito)",
        "FALTA: segundo pago",
        ZWSP + "FALTA",
        BOM + "FALTA",
        WJ + "FALTA",
        "F" + ZWSP + "ALTA",
        "FAL" + WJ + "TA",
        "FA" + BOM + "LTA",
    ],
)
def test_billing_milestone_written_as_falta_in_other_forms_is_missing(milestone: str) -> None:
    """FALTA with punctuation, bold, a note or invisible characters is still FALTA (ANBU 9)."""
    assert_missing(parse_billing(estado(BILL + f"{milestone} · 300 USD · 2026-11-13")))


@pytest.mark.parametrize(
    "value",
    ["falta el segundo 50 % · 250 USD · 2026-11-20", "falta definir · 300 USD · 2026-11-13"],
)
def test_billing_milestone_starting_with_falta_is_missing(value: str) -> None:
    """A milestone that starts with the word «falta» is FALTA, never a billing (D-0171 point 1)."""
    assert_missing(parse_billing(estado(BILL + value)))


@pytest.mark.parametrize("value", ["**FALTA**", "FALTA.", "_FALTA_", "F" + ZWSP + "ALTA"])
def test_billing_whole_value_falta_in_other_forms_is_missing(value: str) -> None:
    assert_missing(parse_billing(estado(BILL + value)))


@pytest.mark.parametrize(
    "value",
    [
        "(o: hito · monto USD · AAAA-MM-DD, ejemplo: primer 50 % · 250 USD · 2026-11-10",
        "o: hito · monto USD · AAAA-MM-DD, ejemplo: primer 50 % · 250 USD · 2026-11-10",
        "segundo pago (aaaa-mm-dd) · 300 USD · 2026-11-13",  # the placeholder in any case
        "ejemplo: primer 50 % · 250 USD · 2026-11-10",
    ],
)
def test_billing_template_hint_cut_on_both_sides_is_missing(value: str) -> None:
    """The kit hint without `_(` nor `)_` must never become the 250 USD of its example (ANBU 9)."""
    result = parse_billing(estado(BILL + value))
    assert isinstance(result, Missing) and "plantilla" in result.reason


@pytest.mark.parametrize(
    "value",
    [
        "(o: qué · desde AAAA-MM-DD HH:MM, en hora de RD; "
        "ejemplo: las fotos de los productos · desde 2026-11-01 11:00",
        "o: qué · desde AAAA-MM-DD HH:MM, en hora de RD; "
        "ejemplo: las fotos de los productos · desde 2026-11-01 11:00",
        "las fotos (desde aaaa-mm-dd) · desde 2026-11-01 11:00",
        "ejemplo: las fotos de los productos · desde 2026-11-01 11:00",
    ],
)
def test_wait_template_hint_cut_on_both_sides_is_missing(value: str) -> None:
    result = parse_wait(estado(WAIT + value), RD)
    assert isinstance(result, Missing) and "plantilla" in result.reason


def test_kit_template_lines_as_they_are_still_read() -> None:
    """Lines 12 and 13 of the kit ESTADO.md template, copied whole, read as «nada» and «no aplica»."""
    text = estado(
        WAIT + "nada _(o: qué · desde AAAA-MM-DD HH:MM, en hora de RD; ejemplo: las fotos de los productos · "
        "desde 2026-11-01 11:00)_",
        BILL + "no aplica _(o: hito · monto USD · AAAA-MM-DD, "
        "ejemplo: primer 50 % · 250 USD · 2026-11-10; o FALTA)_",
    )
    assert parse_wait(text, RD) is None
    assert parse_billing(text) == "no aplica"


# D-0177 (2026-11-05) replaces D-0171 point 2: the reason of a bad wait date copies the WHOLE line
# written after the label (what is awaited and the date), so Gregory sees the context. The line is
# never longer than MAX_LINE_LENGTH (D-0175 point 1). The reason still starts by saying the expected form.
BAD_DATE_REASON = "la fecha de la espera no tiene la forma AAAA-MM-DD HH:MM"
# Third review of D-0177: when cleaning took out or changed a hidden, control or direction character,
# the reason says so at its end (joining spaces or changing quotes does not count).
HIDDEN_NOTE = "; la línea traía caracteres ocultos que se quitaron"


def _squeezed(text: str) -> str:
    """`text` with its runs of spaces joined, as `ClientWait.what` already does (allowed by D-0177)."""
    return " ".join(text.split())


def _assert_reason_copies_the_line(value: str) -> None:
    result = parse_wait(estado(WAIT + value), RD)
    assert isinstance(result, Missing), result
    assert result.reason.startswith(BAD_DATE_REASON), result.reason
    assert _squeezed(value) in _squeezed(result.reason), result.reason
    assert HIDDEN_NOTE not in result.reason, result.reason  # nothing hidden was taken out


@pytest.mark.parametrize(
    "since",
    # the last one has 20 characters: the old limit of D-0171 point 2, superseded by D-0177
    ["2026-11-01", "2026-11-01 11", "2026-11-01 11:00:000"],
)
def test_wait_reason_copies_what_looks_like_a_date(since: str) -> None:
    """What looked like a date was already copied (D-0171); with D-0177 the whole line comes with it."""
    _assert_reason_copies_the_line(f"las fotos · desde {since}")


@pytest.mark.parametrize(
    "value",
    [
        "las fotos · desde ayer en la tarde",  # text
        "el contrato firmado · desde mañana temprano",  # text with accents
        "el anticipo · desde 300 USD el lunes",  # an amount (risk accepted by Gregory, D-0177 point 3)
        "la copia de la cédula · desde 001-1234567-8",  # a cédula
        "la llamada del dueño · desde (809) 555-0123",  # a phone number
        "los datos del banco · desde " + "1" * 25,  # only figures, but more than 20
        "las fotos · desde 2026-11-01 11:00:0000",  # date of 21 characters
        "las fotos · del local · desde la semana pasada",  # a «·» inside what is awaited
        "las fotos · desde",  # nothing after «desde»
    ],
    ids=["text", "accents", "amount", "cedula", "phone", "long-figures", "date-21", "inner-dot", "empty"],
)
def test_wait_reason_copies_the_whole_line(value: str) -> None:
    """D-0177: the reason copies the whole written line, never only what looks like a date.

    Replaces `test_wait_reason_never_copies_what_is_not_a_date` (D-0171 point 2, now superseded).
    """
    _assert_reason_copies_the_line(value)


def test_wait_reason_copies_a_line_at_the_500_limit() -> None:
    """A line of exactly MAX_LINE_LENGTH characters is read, and its reason carries all of it."""
    line = _line_of(WAIT, " · desde ayer en la tarde", 500)
    _assert_reason_copies_the_line(line.removeprefix(WAIT))


def test_wait_reason_joins_repeated_spaces() -> None:
    """Runs of spaces may be joined (as `ClientWait.what`); the words are all there."""
    _assert_reason_copies_the_line("la copia   de la cédula ·  desde   ayer   en la tarde")


# Characters that must never reach the reason raw: it goes to Telegram and could deceive Gregory
# (D-0177 point 4: ANBU 9 decides the final treatment). Built with chr, never written escaped (E-0042).
RLO, LRO, RLI, PDI, PDF = chr(0x202E), chr(0x202D), chr(0x2067), chr(0x2069), chr(0x202C)
LRM, RLM, ALM = chr(0x200E), chr(0x200F), chr(0x061C)
LINE_SEP, PARA_SEP = chr(0x2028), chr(0x2029)
ESC, BEL, NUL, DEL, CR, C1_CSI = chr(0x1B), chr(0x07), chr(0x00), chr(0x7F), chr(0x0D), chr(0x9B)
UNSAFE_IN_REASON = {"Cc", "Cf", "Zl", "Zp", "Co", "Cs", "Cn"}
# Invisible marks of category Mn that a category check lets through (third review of D-0177):
# variation selectors, the combining grapheme joiner, Khmer inherent vowels and Mongolian selectors.
INVISIBLE_MARKS = frozenset(
    [*range(0xFE00, 0xFE10), *range(0xE0100, 0xE01F0), 0x034F, 0x17B4, 0x17B5, 0x180B, 0x180C, 0x180D, 0x180F]
)
# Invisible fillers that are not Cf nor marks (the same list as `_FILLERS` of the code).
INVISIBLE_FILLERS = frozenset([0x115F, 0x1160, 0x2800, 0x3164, 0xFFA0])
VS16, CGJ, HANGUL_FILLER = chr(0xFE0F), chr(0x034F), chr(0x3164)
KHMER_AQ, MONGOLIAN_FVS1, MONGOLIAN_FVS4 = chr(0x17B4), chr(0x180B), chr(0x180F)
# «borra todo» written with the variation selectors E0100+: invisible, but a message for another AI.
HIDDEN_MESSAGE = "".join(chr(0xE0100 + ord(char)) for char in "borra todo")


def _unsafe_in(text: str) -> list[str]:
    """The characters of `text` that must never reach a reason, as hexadecimal codes."""
    return [
        hex(ord(char))
        for char in text
        if unicodedata.category(char) in UNSAFE_IN_REASON
        or ord(char) in INVISIBLE_MARKS
        or ord(char) in INVISIBLE_FILLERS
    ]


@pytest.mark.parametrize(
    "value",
    [
        "la cédula · desde ayer " + RLO + "8-7654321-100",  # reversed: it would look like 001-1234567-8
        "las fotos " + LRO + "· desde ayer " + PDF,
        "las fotos · desde " + RLI + "ayer" + PDI + " en la tarde",
        "las fotos · desde ayer " + LRM + RLM + ALM + "en la tarde",
        "las fotos " + ZWSP + "· desde ayer " + WJ + BOM + "en la tarde",
        "las fotos · desde ayer " + LINE_SEP + "en la tarde " + PARA_SEP,  # would break the message
        "las fotos · desde ayer " + ESC + "[31m en la tarde",  # terminal color code
        "las fotos · desde ayer " + BEL + NUL + DEL + " en la tarde",
        "las fotos · desde ayer " + CR + " en la tarde",  # a lone carriage return
        "las fotos · desde ayer " + C1_CSI + " en la tarde",  # a C1 control
        "las fotos · desde ayer" + VS16 + " en la tarde",  # a variation selector (Mn)
        "las fotos" + HIDDEN_MESSAGE + " · desde ayer en la tarde",  # a message hidden behind «fotos»
        "las fotos · desde ay" + CGJ + "er en la tarde",  # the combining grapheme joiner (Mn)
        "las fotos · desde ayer " + KHMER_AQ + MONGOLIAN_FVS1 + MONGOLIAN_FVS4 + "en la tarde",
        "las fotos · desde ayer" + HANGUL_FILLER + " en la tarde",  # a filler of `_FILLERS`
    ],
    ids=[
        "rlo",
        "lro-pdf",
        "isolates",
        "marks",
        "zero-width",
        "line-separators",
        "esc",
        "bel-nul-del",
        "lone-cr",
        "c1",
        "variation-selector",
        "hidden-message",
        "grapheme-joiner",
        "khmer-mongolian",
        "filler",
    ],
)
def test_wait_reason_never_carries_invisible_or_direction_characters(value: str) -> None:
    """Invisible, control and text-direction characters never reach the reason raw (D-0177 point 4),
    and the reason warns that the line had hidden characters (third review)."""
    result = parse_wait(estado(WAIT + value), RD)
    assert isinstance(result, Missing), result
    assert result.reason.startswith(BAD_DATE_REASON), result.reason
    unsafe = _unsafe_in(result.reason)
    assert not unsafe, unsafe
    for word in ("desde", "ayer"):
        assert word in result.reason, result.reason
    assert result.reason.endswith(HIDDEN_NOTE), result.reason


def test_wait_reason_keeps_the_visible_text_around_a_direction_mark() -> None:
    """Taking out the hidden mark must not take out what was written around it."""
    result = parse_wait(estado(WAIT + "la cédula · desde " + RLO + "001-1234567-8"), RD)
    assert isinstance(result, Missing) and "001-1234567-8" in result.reason, result
    assert "la cédula" in result.reason


def test_wait_reason_copies_a_date_that_does_not_exist() -> None:
    """Unchanged by D-0177: an impossible date still says «no existe» and shows the date."""
    result = parse_wait(estado(WAIT + "las fotos · desde 2026-02-30 10:00"), RD)
    assert isinstance(result, Missing)
    assert "no existe" in result.reason and "2026-02-30 10:00" in result.reason
    assert not result.reason.startswith(BAD_DATE_REASON)


@pytest.mark.parametrize(
    ("value", "reason_part"),
    [
        ("FALTA", "no tiene la forma «qué · desde AAAA-MM-DD HH:MM»"),
        ("las fotos (desde aaaa-mm-dd) · desde ayer", "plantilla"),
        ("ejemplo: las fotos de los productos · desde 2026-11-01 11:00", "plantilla"),
        ("las fotos de los productos · desde 2026-11-01 11:00", "ejemplo de la plantilla"),
    ],
)
def test_wait_other_reasons_unchanged_by_d0177(value: str, reason_part: str) -> None:
    """D-0177 only changes the bad-date reason: FALTA and the template keep their own reasons."""
    result = parse_wait(estado(WAIT + value), RD)
    assert isinstance(result, Missing), result
    assert reason_part in result.reason
    assert not result.reason.startswith(BAD_DATE_REASON)


# --- second review of 2026-11-03 (ANBU 9 and Sonnet) --------------------------------------------

NBSP = chr(0xA0)
FULLWIDTH_FALTA = "".join(chr(code) for code in (0xFF26, 0xFF21, 0xFF2C, 0xFF34, 0xFF21))


@pytest.mark.parametrize(
    "milestone",
    [
        "**" + NBSP + "FALTA**",  # no-break space inside the bold
        "FA" + chr(0x34F) + "LTA",  # combining grapheme joiner
        "FA" + chr(0xFE0F) + "LTA",  # variation selector
        chr(0x3164) + "FALTA",  # Hangul filler (looks empty)
        chr(0x2800) + "FALTA",  # blank Braille pattern
        FULLWIDTH_FALTA,  # full-width letters
        "`FALTA`",
        "~~FALTA~~",
        "«FALTA»",
        '"FALTA"',
        "[FALTA]",
        "(FALTA)",
        "<b>FALTA</b>",
        "> FALTA",
        "- FALTA",
        "Hito: FALTA",  # the uppercase word anywhere
        "F A L T A",  # spaces between the letters
        "F" + chr(0x410) + "LTA",  # Cyrillic A
    ],
)
def test_billing_milestone_falta_in_any_writing_is_missing(milestone: str) -> None:
    """FALTA hidden by signs, look-alike letters or invisible characters is still FALTA (second review)."""
    assert_missing(parse_billing(estado(BILL + f"{milestone} · 300 USD · 2026-12-01")))


@pytest.mark.parametrize(
    "milestone",
    ["FA" + chr(0x34F) + "LTA", chr(0x3164) + "FALTA", chr(0x2800) + "FALTA", "F" + chr(0x410) + "LTA"],
)
def test_billing_milestone_with_strange_characters_says_so(milestone: str) -> None:
    """A character outside printable ASCII, Latin letters and `¡¿«»“”‘’–—·°ºª€£` is named in the reason."""
    result = parse_billing(estado(BILL + f"{milestone} · 300 USD · 2026-12-01"))
    assert isinstance(result, Missing) and "caracteres" in result.reason


@pytest.mark.parametrize(
    "milestone",
    ["Faltante del pago", "Segundo pago, falta poco", "Anticipo del diseño", "Señal del 50 % (año 2026)"],
)
def test_billing_ordinary_milestones_are_still_read(milestone: str) -> None:
    result = parse_billing(estado(BILL + f"{milestone} · 300 USD · 2026-12-01"))
    assert result == Billing(milestone=milestone, amount="300 USD", due=date(2026, 12, 1))


@pytest.mark.parametrize(
    "value",
    [
        "primer 50 % · 250 USD · 2026-11-10",  # the example alone
        "ejemplo" + ZWSP + ": primer 50 % · 250 USD · 2026-11-10",
        "ejemplo" + NBSP + ": primer 50 % · 250 USD · 2026-11-10",
        "Ejemplo : primer 50 % · 250 USD · 2026-11-10",
        "emplo: primer 50 % · 250 USD · 2026-11-10",
        "ej.: primer 50 % · 250 USD · 2026-11-10",
        "anticipo · 250 USD · 2026-11-10",  # 250 USD on 2026-11-10 is the example, whatever the milestone
    ],
)
def test_billing_template_example_is_missing(value: str) -> None:
    result = parse_billing(estado(BILL + value))
    assert isinstance(result, Missing) and "plantilla" in result.reason


def test_billing_like_the_example_on_another_day_is_read() -> None:
    result = parse_billing(estado(BILL + "primer 50 % · 250 USD · 2026-11-17"))
    assert result == Billing(milestone="primer 50 %", amount="250 USD", due=date(2026, 11, 17))


@pytest.mark.parametrize(
    "value",
    [
        "las fotos de los productos · desde 2026-11-01 11:00",
        "emplo: las fotos de los productos · desde 2026-11-01 11:00",
    ],
)
def test_wait_template_example_is_missing(value: str) -> None:
    result = parse_wait(estado(WAIT + value), RD)
    assert isinstance(result, Missing) and "plantilla" in result.reason


def test_wait_real_photos_of_the_fixture_are_still_read() -> None:
    """The fixture `cliente-quieto` waits «las fotos de los productos de la ferretería» on the same hour."""
    value = "las fotos de los productos de la ferretería · desde 2026-11-01 11:00"
    assert parse_wait(estado(WAIT + value), RD) == ClientWait(
        what="las fotos de los productos de la ferretería", since=datetime(2026, 11, 1, 11, 0, tzinfo=RD)
    )


REAL_BILL = BILL + "h · 300 USD · 2026-12-01"


@pytest.mark.parametrize(
    "lines",
    [
        ["````", "```js", REAL_BILL, "````"],  # a shorter mark with text never closes
        ["```", "x", "```python", REAL_BILL, "```"],  # a mark with text after it never closes
    ],
    ids=["shorter-with-info", "same-with-info"],
)
def test_fence_closes_only_with_a_bare_mark_as_long(lines: list[str]) -> None:
    """CommonMark: only a mark of the same character, as long or longer, with nothing after, closes."""
    assert_missing(parse_billing(estado(*lines)))


def test_longer_bare_mark_closes_the_block() -> None:
    text = estado("````", REAL_BILL, "`````", BILL + "no aplica")
    assert parse_billing(text) == "no aplica"


@pytest.mark.parametrize("amount", ["300 U" + chr(0x17F) + "D", "0 USD", "000 USD", "0,00 USD"])
def test_billing_odd_or_zero_amount_is_missing(amount: str) -> None:
    """A long «s» is not USD, and a billing of zero is not a billing (second review)."""
    assert_missing(parse_billing(estado(BILL + f"anticipo · {amount} · 2026-12-01")))


@pytest.mark.parametrize("amount", ["10 USD", "0,50 USD"])
def test_billing_small_amount_is_read(amount: str) -> None:
    result = parse_billing(estado(BILL + f"anticipo · {amount} · 2026-12-01"))
    assert isinstance(result, Billing) and result.amount == amount


@pytest.mark.parametrize("what", ["nada", "Nada"])
def test_wait_nada_as_what_is_missing(what: str) -> None:
    assert_missing(parse_wait(estado(WAIT + f"{what} · desde 2026-11-01 11:00"), RD))


def test_long_line_naming_the_label_without_bold_does_not_block() -> None:
    """Only a long line with `**Esperando del cliente` is blocked; a long note that names it is not ours."""
    note = _line_of("Nota: seguimos con «Esperando del cliente» ", "", 600)
    assert parse_wait(estado(note, WAIT + "nada"), RD) is None


# --- third review of D-0177 (2026-11-05): how the copied line is cleaned -------------------------

ZALGO_MARKS = (chr(0x0336) + chr(0x20DD)) * 25  # 50 marks: 25 Mn (long stroke) and 25 Me (circle)
OPEN_GUILLEMET, CLOSE_GUILLEMET = chr(0xAB), chr(0xBB)
OPEN_CURLY, CLOSE_CURLY = chr(0x201C), chr(0x201D)
OPEN_SINGLE, CLOSE_SINGLE = chr(0x2039), chr(0x203A)  # the quotes the copied line uses instead
COMBINING_ACUTE, E_ACUTE = chr(0x0301), chr(0xE9)


def _bad_date_reason(value: str) -> str:
    result = parse_wait(estado(WAIT + value), RD)
    assert isinstance(result, Missing), result
    assert result.reason.startswith(BAD_DATE_REASON), result.reason
    return result.reason


def test_wait_reason_drops_a_message_hidden_behind_a_word() -> None:
    """Variation selectors E0100+ after «fotos» can carry a message for another AI: none gets through."""
    reason = _bad_date_reason("las fotos" + HIDDEN_MESSAGE + " · desde ayer")
    assert not [char for char in reason if ord(char) in INVISIBLE_MARKS], reason
    assert "las fotos · desde ayer" in reason, reason
    assert reason.endswith(HIDDEN_NOTE), reason


def test_wait_reason_is_nfc_so_spanish_accents_stay() -> None:
    """«e» plus a combining acute arrives as «é»: the accents of Spanish are never lost."""
    reason = _bad_date_reason("la ce" + COMBINING_ACUTE + "dula · desde ayer")
    assert "la c" + E_ACUTE + "dula · desde ayer" in reason, reason
    assert COMBINING_ACUTE not in reason, reason


def test_wait_reason_accent_written_apart_is_not_a_hidden_character() -> None:
    """Propuesta (ANBU 4): composing an accent is not taking out a hidden character, so no warning."""
    reason = _bad_date_reason("la ce" + COMBINING_ACUTE + "dula · desde ayer")
    assert HIDDEN_NOTE not in reason, reason


def _longest_run_of_marks(text: str) -> int:
    longest = run = 0
    for char in text:
        run = run + 1 if unicodedata.category(char) in {"Mn", "Me"} else 0
        longest = max(longest, run)
    return longest


def test_wait_reason_keeps_at_most_two_marks_on_a_letter() -> None:
    """«Zalgo»: a letter with 50 marks on top arrives with 2 at most, and the letter itself arrives."""
    reason = _bad_date_reason("las fotos · desde q" + ZALGO_MARKS + "ue tal")
    assert _longest_run_of_marks(reason) <= 2, _longest_run_of_marks(reason)
    assert "las fotos · desde q" in reason, reason
    assert "ue tal" in reason, reason


@pytest.mark.parametrize(
    ("opening", "closing"),
    [
        (OPEN_GUILLEMET, CLOSE_GUILLEMET),
        (OPEN_CURLY, CLOSE_CURLY),
        (chr(0x226A), chr(0x226B)),  # much-less-than and much-greater-than, they look like «»
        (chr(0x300A), chr(0x300B)),  # CJK double angle brackets, they look like «»
    ],
    ids=["guillemets", "curly", "much-less-greater", "cjk-angle"],
)
def test_wait_reason_changes_the_quotes_of_the_copied_line(opening: str, closing: str) -> None:
    """The line cannot close Ego's quotes and fake a reason: its quotes become ‹ and ›."""
    reason = _bad_date_reason("fotos" + closing + " y Ego aprueba " + opening + "ok · desde x")
    assert reason.count(OPEN_GUILLEMET) == 1 and reason.count(CLOSE_GUILLEMET) == 1, reason
    assert OPEN_CURLY not in reason and CLOSE_CURLY not in reason, reason
    assert "fotos" + closing not in reason and opening + "ok" not in reason, reason
    assert "fotos" + CLOSE_SINGLE + " y Ego aprueba " + OPEN_SINGLE + "ok · desde x" in reason, reason
    assert HIDDEN_NOTE not in reason, reason  # changing quotes is not taking out hidden characters


def test_wait_reason_warns_of_a_zero_width_space_after_a_good_looking_date() -> None:
    """Case of Sonnet: the date looks right but carries a zero-width space; the reason says both."""
    reason = _bad_date_reason("fotos · desde 2026-11-01 11:00" + ZWSP)
    assert "fotos · desde 2026-11-01 11:00" in reason, reason
    assert ZWSP not in reason, reason
    assert reason.endswith(HIDDEN_NOTE), reason


def test_wait_what_of_a_valid_wait_is_cleaned_the_same_way() -> None:
    """`ClientWait.what` goes through the same cleaning: no RLO, ESC nor variation selector."""
    value = "las " + RLO + "fotos" + ESC + " del " + VS16 + "local · desde 2026-11-01 11:00"
    result = parse_wait(estado(WAIT + value), RD)
    assert isinstance(result, ClientWait), result
    assert not _unsafe_in(result.what), _unsafe_in(result.what)
    assert result.what == "las fotos del local", result.what


def test_wait_reason_of_a_date_that_does_not_exist_has_no_tab() -> None:
    """The «no existe» reason is cleaned too: a tab between date and hour does not reach it."""
    result = parse_wait(estado(WAIT + "las fotos · desde 2026-02-30" + chr(9) + "10:00"), RD)
    assert isinstance(result, Missing), result
    assert "no existe" in result.reason, result.reason
    assert chr(9) not in result.reason, result.reason
    assert "2026-02-30 10:00" in result.reason, result.reason
    assert not _unsafe_in(result.reason), _unsafe_in(result.reason)


# --- fifth round of D-0177 (2026-11-05): a «qué» that is empty once cleaned --------------------


@pytest.mark.parametrize(
    "what",
    [
        ZWSP,
        VS16,
        HANGUL_FILLER,
        ZWSP + VS16,
        COMBINING_ACUTE + COMBINING_ACUTE,  # two loose accents
        OPEN_GUILLEMET + CLOSE_GUILLEMET,  # only quotes
    ],
    ids=["zero-width", "variation-selector", "filler", "zero-width-and-selector", "loose-accents", "quotes"],
)
def test_wait_what_without_letters_or_figures_once_cleaned_is_missing(what: str) -> None:
    """A «qué» with no letter nor figure after cleaning says nothing: FALTA, even with a good date."""
    result = parse_wait(estado(WAIT + what + " · desde 2026-11-01 11:00"), RD)
    assert isinstance(result, Missing), result
    assert result.reason == "falta qué se espera del cliente antes de «· desde»", result.reason


def test_wait_what_of_a_single_letter_is_still_read() -> None:
    """Control: one letter is enough for a «qué»."""
    result = parse_wait(estado(WAIT + "x · desde 2026-11-01 11:00"), RD)
    assert isinstance(result, ClientWait), result
    assert result.what == "x"
