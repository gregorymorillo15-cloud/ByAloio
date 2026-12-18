"""Reading a PLAN.md of the ALOIO method: phases, boxes, closing dates and percent (fase 2, paso 5).

Rules under test (plan `docs/planes/2026-11-02-fase-2.md`, precisions 1 and 2, D-0157 point 2):
- a phase starts at a `### Fase …` heading; any other heading of level 1 to 3 ends it, and boxes
  outside a phase (before the first one, under `## Ideas para después`, etc.) are not counted;
- a box is `- [ ]` / `- [x]` / `- [X]`, also indented; the closing date goes at the end: `· AAAA-MM-DD`;
- a strange date (impossible, other order, in the future, a word) never breaks the reading: the box
  counts as done without date and leaves a note;
- current phase: the first one with boxes and at least one open; if all are complete, the last one
  with boxes; the percent rounds down and is `None` when the phase has no boxes.
"""

from dataclasses import FrozenInstanceError
from datetime import date
from pathlib import Path

import pytest

from ego.plan import Phase, Plan, Task, current_phase, last_closed, parse_plan, phase_percent
from tests.esperados import CASES, NOW, VIVO_DIR

TODAY = NOW.date()  # 2026-11-04, the fixed day of the whole phase


def fixture_plan(case: str) -> str:
    path: Path = VIVO_DIR / "proyectos" / case / "PLAN.md"
    return path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")


def done(closed_on: date | None = None) -> Task:
    return Task(done=True, closed_on=closed_on, note=None)


def open_task() -> Task:
    return Task(done=False, closed_on=None, note=None)


# --- reading -------------------------------------------------------------------------------------


def test_reads_phases_and_boxes() -> None:
    plan = parse_plan(fixture_plan("cliente-al-dia"), TODAY)
    assert [p.name for p in plan.phases] == ["Fase 1 · Base", "Fase 2 · Reservas", "Fase 3 · Entrega"]
    assert [len(p.tasks) for p in plan.phases] == [2, 5, 2]
    reservas = plan.phases[1]
    assert [t.done for t in reservas.tasks] == [True, True, True, False, False]
    assert [t.closed_on for t in reservas.tasks] == [
        date(2026, 10, 26),
        date(2026, 10, 30),
        date(2026, 11, 2),
        None,
        None,
    ]
    assert all(t.note is None for p in plan.phases for t in p.tasks)
    assert plan.notes == ()
    assert current_phase(plan) == reservas
    assert phase_percent(reservas) == 60
    assert last_closed(plan) == date(2026, 11, 2)


def test_closed_date_at_end() -> None:
    plan = parse_plan("### Fase 1 · Base\n- [x] tarea · 2026-11-02\n", TODAY)
    assert plan.phases == (
        Phase(name="Fase 1 · Base", tasks=(Task(done=True, closed_on=date(2026, 11, 2), note=None),)),
    )
    assert plan.notes == ()


def test_closed_date_with_trailing_spaces_and_accents() -> None:
    text = "### Fase 1 · Señales\n- [x] Aviso a la dueña por WhatsApp · 2026-11-03   \n"
    task = parse_plan(text, TODAY).phases[0].tasks[0]
    assert task == Task(done=True, closed_on=date(2026, 11, 3), note=None)


def test_date_equal_to_today_is_valid() -> None:
    task = parse_plan(f"### Fase 1 · Hoy\n- [x] tarea · {TODAY.isoformat()}\n", TODAY).phases[0].tasks[0]
    assert task.closed_on == TODAY and task.note is None


def test_open_box_never_has_closing_date() -> None:
    task = parse_plan("### Fase 1 · Base\n- [ ] tarea · 2026-11-01\n", TODAY).phases[0].tasks[0]
    assert task.done is False and task.closed_on is None


def test_date_in_the_middle_is_not_a_closing_date() -> None:
    text = "### Fase 1 · Base\n- [x] Instalar la herramienta. Hecho el 2026-10-30 (D-0109): sale bien.\n"
    plan = parse_plan(text, TODAY)
    assert plan.phases[0].tasks[0] == Task(done=True, closed_on=None, note=None)
    assert plan.notes == ()  # an old box without date is normal, not strange (D-0157 point 2)


@pytest.mark.parametrize(
    "raw",
    [
        "2026-02-30",  # impossible day
        "30-10-2026",  # day first
        "2026-11-05",  # one day after `today`: future
        "2026-12-25",  # future, as in the fixture `fechas-raras`
        "2026-13-01",  # impossible month
        "ayer",  # a word
    ],
)
def test_strange_dates_are_ignored_with_note(raw: str) -> None:
    text = f"### Fase 1 · Cotizador\n- [x] Tabla de precios · {raw}\n- [ ] Prueba con la vendedora\n"
    plan = parse_plan(text, TODAY)
    task = plan.phases[0].tasks[0]
    assert task.done is True and task.closed_on is None
    assert task.note is not None and raw in task.note
    assert len(plan.notes) == 1 and raw in plan.notes[0]
    assert phase_percent(plan.phases[0]) == 50  # the box still counts as done
    assert last_closed(plan) is None


def test_fixture_with_strange_dates() -> None:
    expected = CASES["fechas-raras"]
    plan = parse_plan(fixture_plan("fechas-raras"), TODAY)
    tasks = plan.phases[0].tasks
    assert [t.done for t in tasks] == [True, True, True, True, False]
    assert all(t.closed_on is None for t in tasks)
    assert len(plan.notes) == len(expected.strange_dates)
    for raw in expected.strange_dates:
        assert sum(raw in note for note in plan.notes) == 1, raw
    assert tasks[3].note is None  # no date at all is not strange
    assert phase_percent(plan.phases[0]) == expected.phase_percent
    assert last_closed(plan) is None


def test_uppercase_and_indented_boxes() -> None:
    text = (
        "### Fase 1 · Sangría\n"
        "- [X] Mayúscula · 2026-11-01\n"
        "  - [x] Con sangría · 2026-11-03\n"
        "    - [ ] Sangría doble\n"
        "\t- [ ] Con tabulador\n"
    )
    phase = parse_plan(text, TODAY).phases[0]
    assert [t.done for t in phase.tasks] == [True, True, False, False]
    assert [t.closed_on for t in phase.tasks] == [date(2026, 11, 1), date(2026, 11, 3), None, None]
    assert phase_percent(phase) == 50


def test_lines_that_only_look_like_boxes_are_not_counted() -> None:
    text = (
        "### Fase 1 · Base\n"
        "- [x] La de verdad · 2026-11-01\n"
        "Un texto que menciona - [x] en medio de la línea.\n"
        "- **Pendiente:** una nota con viñeta, sin casilla.\n"
        "**Terminado significa:** las pruebas pasan.\n"
    )
    assert len(parse_plan(text, TODAY).phases[0].tasks) == 1


def test_windows_line_endings_read_the_same() -> None:
    text = fixture_plan("cliente-al-dia")
    assert parse_plan(text.replace("\n", "\r\n"), TODAY) == parse_plan(text, TODAY)


def test_plan_without_boxes() -> None:
    plan = parse_plan(fixture_plan("vacio"), TODAY)
    assert [p.name for p in plan.phases] == ["Fase 0 · Idea"]
    assert plan.phases[0].tasks == ()
    assert phase_percent(plan.phases[0]) is None
    assert current_phase(plan) is None
    assert last_closed(plan) is None
    assert plan.notes == ()


@pytest.mark.parametrize("text", ["", "\n\n   \n", "# Plan del proyecto\n\nTodavía nada.\n"])
def test_plan_empty_text(text: str) -> None:
    plan = parse_plan(text, TODAY)
    assert plan == Plan(phases=(), notes=())
    assert current_phase(plan) is None
    assert last_closed(plan) is None


def test_template_shape_with_billing_milestones_and_ideas() -> None:
    """The kit template wraps phases in `## Hito de cobro …` and ends with `## Ideas para después`."""
    text = (
        "# Plan del proyecto\n"
        "- [x] Casilla suelta antes de cualquier fase · 2026-10-01\n"
        "## Hito de cobro 1 · primer 50 % (solo clientes)\n"
        "### Fase 0 · Arranque\n"
        "- [x] tarea · 2026-10-10\n"
        "- [ ] tarea\n"
        "## Hito de cobro 2 · segundo 50 % (solo clientes)\n"
        "### Fase 1 · Entrega\n"
        "- [ ] tarea\n"
        "#### Detalle de la entrega\n"
        "- [ ] tarea bajo un subtítulo\n"
        "## Ideas para después (no comprometidas)\n"
        "- [x] idea suelta · 2026-11-03\n"
        "- [ ] otra idea\n"
    )
    plan = parse_plan(text, TODAY)
    assert [p.name for p in plan.phases] == ["Fase 0 · Arranque", "Fase 1 · Entrega"]
    assert [len(p.tasks) for p in plan.phases] == [2, 2]
    assert last_closed(plan) == date(2026, 10, 10)  # the loose boxes do not count
    current = current_phase(plan)
    assert current is not None and current.name == "Fase 0 · Arranque"


# --- current phase, percent and last closed ------------------------------------------------------


def test_current_phase_rules() -> None:
    complete = Phase(name="Fase 1", tasks=(done(), done()))
    halfway = Phase(name="Fase 2", tasks=(done(), open_task()))
    untouched = Phase(name="Fase 3", tasks=(open_task(),))
    no_boxes = Phase(name="Fase 0", tasks=())

    # the first incomplete one, even if a later one is also open
    assert current_phase(Plan(phases=(complete, halfway, untouched), notes=())) == halfway
    # a phase without boxes is skipped
    assert current_phase(Plan(phases=(no_boxes, untouched), notes=())) == untouched
    # all complete: the last one with boxes, at 100 %
    last = Plan(phases=(complete, Phase(name="Fase 2", tasks=(done(),)), no_boxes), notes=())
    assert current_phase(last) == last.phases[1]
    assert phase_percent(last.phases[1]) == 100
    # nothing with boxes: no current phase
    assert current_phase(Plan(phases=(no_boxes,), notes=())) is None
    assert current_phase(Plan(phases=(), notes=())) is None


@pytest.mark.parametrize(
    ("closed", "total", "percent"),
    [
        (0, 3, 0),
        (1, 3, 33),
        (2, 3, 66),
        (9, 10, 90),
        (199, 200, 99),  # never «100 %» with something pending
        (3, 3, 100),
        (0, 0, None),
    ],
)
def test_percent_rounds_down(closed: int, total: int, percent: int | None) -> None:
    tasks = (done(),) * closed + (open_task(),) * (total - closed)
    assert phase_percent(Phase(name="Fase 1", tasks=tasks)) == percent


def test_last_closed_is_the_latest_across_phases() -> None:
    plan = Plan(
        phases=(
            Phase(name="Fase 1", tasks=(done(date(2026, 10, 20)), done(date(2026, 11, 3)))),
            Phase(name="Fase 2", tasks=(done(date(2026, 11, 1)), done(None), open_task())),
        ),
        notes=(),
    )
    assert last_closed(plan) == date(2026, 11, 3)


def test_last_closed_without_dates() -> None:
    plan = Plan(phases=(Phase(name="Fase 1", tasks=(done(None), open_task())),), notes=())
    assert last_closed(plan) is None


@pytest.mark.parametrize("case", [c for c, e in CASES.items() if "PLAN.md" in e.files])
def test_fixture_cases_match_known_answers(case: str) -> None:
    """Percent of the current phase and last closing day of every fixture (table of step 4)."""
    expected = CASES[case]
    plan = parse_plan(fixture_plan(case), TODAY)
    current = current_phase(plan)
    percent = None if current is None else phase_percent(current)
    assert percent == expected.phase_percent
    closed = last_closed(plan)
    if expected.close_is_approximate or expected.days_since_close is None:
        assert closed is None  # the approximate date comes from GitHub (step 7), not from the plan
    else:
        assert closed is not None and (TODAY - closed).days == expected.days_since_close


def test_task_is_frozen() -> None:
    task = done(date(2026, 11, 2))
    with pytest.raises(FrozenInstanceError):
        task.done = False  # type: ignore[misc]


# --- the real brain plan -------------------------------------------------------------------------

# Copied from `docs/PLAN.md` of the brain on 2026-11-02 (long lines split only to fit the line length).
BRAIN_PLAN = (
    "### Con Ego v4 (oficina 3D)\n"
    "- [ ] Sótano en el plano para Desmonte (D-0092) y la sala de control con Gojo, Maki y Tengen "
    "(D-0085).\n"
    "\n"
    "## Ego v1\n"
    "\n"
    "### Fase 0 · Base del código · cerrada el 2026-10-30\n"
    "Plan detallado: `docs/planes/AAAA-MM-DD-fase-0.md` (lo escribe el agente al empezar la fase).\n"
    "- [x] Estructura de `central/` (paquete `ego`, `tests/`, `pyproject.toml` con Python 3.12 y `uv`), "
    "con versiones fijas.\n"
    "- [x] Revisión de fallos conocidos de cada biblioteca antes de instalarla, explicada a Gregory en "
    "llano (D-0113).\n"
    "- [x] Configuración en archivo (repositorios y apodos, horarios, exclusiones del modo pruebas, "
    "umbrales del semáforo, tope de gasto, modelos de IA) validada al arrancar.\n"
    "- [x] Claves cifradas con `systemd-creds` (D-0108), la parte del código: lo recibe de la carpeta de "
    "`systemd-creds` o, en la PC, de variables de entorno, sin mostrarlas nunca. · 2026-10-30. **La "
    "parte del servidor se movió a la fase 6 (D-0113; casilla movida el 2026-11-02 con el «sí» de "
    "Gregory, D-0162):** confirmar el sistema del servidor, revisar los fallos conocidos y explicárselos "
    "a Gregory; Ego las recibe al arrancar, nunca en archivos de texto; `.env.example` solo con los "
    "nombres, sin valores.\n"
    "- [x] Base SQLite con sus tablas (lecturas, semáforo, gasto, avisos, conversaciones, aprendizajes, "
    "camino de cada respuesta) y su búsqueda por palabras.\n"
    "- [x] Archivo de personalidad de Ego (`central/ego/personalidad.md`, especificación §2.11) y "
    "`central/THIRD_PARTY_NOTICES.md` para el código tomado de Hermes.\n"
    "- [x] Revisiones de `central/` (pruebas, `ruff`, `mypy`) en la PC en cada sesión, dentro de "
    "`scripts/verificar-cerebro.sh`, y control de que no haya claves ni direcciones de servidores "
    "(prueba automática). En GitHub, no por ahora (D-0113); se decide de nuevo en la fase 6.\n"
    "\n"
    "**Terminado significa** (ajustado por D-0113): `uv run pytest`, `ruff` y `mypy` pasan en la PC; "
    "Ego arranca con una configuración de ejemplo y se niega a arrancar si falta un dato obligatorio, "
    "diciéndolo en español.\n"
    "\n"
    "### Fase 1 · Lectura del cerebro y de los proyectos · cerrada el 2026-11-02 con la lectura real\n"
    "Plan detallado: `docs/planes/2026-10-30-fase-1.md` (D-0119). 320 pruebas; revisión de cada tarea y "
    "revisión final de toda la fase, con sus arreglos.\n"
    "- [x] Cliente de GitHub de solo lectura para los cinco repositorios; detecta cambios cada hora en el "
    "cerebro y en `estado-vivo` y solo vuelve a leer lo que cambió. (Una lectura sin cambios hace un "
    "solo pedido por repositorio; el reloj que la repite cada hora llega con la fase 3.)\n"
    "- [ ] (Hecho para el cerebro; falta `aloio-historial`, ver el pendiente de abajo.) Lectura del "
    "cerebro con `INDICE.md` como mapa, cualquier documento a pedido y búsqueda por palabras en todo el "
    "cerebro y en `aloio-historial`, rehecha cuando cambian (especificación §2.1 y §2.9).\n"
    "- [x] Estado de cada proyecto desde `estado-vivo` (D-0079); de los repositorios, solo el resultado "
    "de las revisiones de GitHub y los cambios de 30 días; si el proyecto no tiene método, lo marca "
    "«sin método»; si tiene cambios que no llegaron a `estado-vivo`, lo dice.\n"
    "- [ ] (Hecho en el kit, v2, D-0120, y Ego ya la lee; subida a los cuatro proyectos el 2026-10-30; "
    "falta que cada proyecto la aplique al traer lo nuevo de GitHub.) Agregar la línea de agentes y "
    "resultado (APROBADO o DEVUELTO, con hallazgos) a la plantilla del diario y a `/cerrar-sesion` del "
    "kit del método, subirla a los cuatro proyectos y leerla de los diarios (D-0054, especificación "
    "§2.12).\n"
    "- [x] Detector de frases que parecen órdenes en lo que lee (D-0051, especificación §3).\n"
    "- [x] Exclusiones del modo pruebas (D-0042).\n"
    "- [x] Escritura solo en `tablero/` de ByAloio, impedida por código en cualquier otra ruta.\n"
    "- [x] Lo leído se guarda marcado como datos externos.\n"
    "- **Pendiente, decide Gregory (2026-10-30):** `aloio-historial` guarda las conversaciones en "
    "archivos `.jsonl` de más de 1 MB, que Ego hoy se salta. Se decide antes de la fase 4.\n"
    "\n"
    "### Fase 2 · Cálculos\n"
    "_En construcción con `docs/planes/2026-11-02-fase-2.md`: pasos 1 (cobertura), 2 (candado de "
    "escritura) y 4 (repositorio de prueba con siete casos, `central/tests/casos/`) hechos el "
    "2026-11-02; sigue el paso 5._\n"
    "- [ ] Días desde la última tarea cerrada, porcentaje de la fase, cambios frente a tareas cerradas, "
    "estado de las pruebas y próximo cobro.\n"
    "- [ ] Semáforo (D-0044) y días que faltan para cada meta; FALTA cuando el dato no está escrito.\n"
    "- [x] Repositorios de prueba con `ESTADO.md` y `PLAN.md` conocidos para las pruebas (paso 4, "
    "2026-11-02: siete casos en `central/tests/casos/`, resultados fijos en `central/tests/esperados.py`).\n"
    "\n"
    "**Terminado significa**: pasa la comprobación 1 (§6); todo lo que calcula tiene pruebas con casos "
    "extremos (proyecto vacío, fechas raras, plan sin casillas) y cobertura de al menos 95 %.\n"
)


def test_brain_plan_shape() -> None:
    plan = parse_plan(BRAIN_PLAN, TODAY)
    assert [p.name for p in plan.phases] == [
        "Fase 0 · Base del código · cerrada el 2026-10-30",
        "Fase 1 · Lectura del cerebro y de los proyectos · cerrada el 2026-11-02 con la lectura real",
        "Fase 2 · Cálculos",
    ]
    fase_0, fase_1, fase_2 = plan.phases
    assert [t.done for t in fase_0.tasks] == [True] * 7
    assert [t.done for t in fase_1.tasks] == [True, False, True, False, True, True, True, True]
    assert [t.done for t in fase_2.tasks] == [False, False, True]
    assert [phase_percent(p) for p in plan.phases] == [100, 75, 33]
    # old boxes have no closing date at the end (the `systemd-creds` one has it in the middle): no dates,
    # no notes (the date comes from GitHub, step 7)
    assert all(t.closed_on is None and t.note is None for p in plan.phases for t in p.tasks)
    # Changed by ANBU 4 on 2026-12-18 (ANBU 10 medio): the box under «### Con Ego v4» is outside a phase
    # and now leaves its note; still no note of a strange date (it was `plan.notes == ()`).
    assert plan.notes, "the box under «### Con Ego v4» is outside a phase"
    assert all("Fase" in note and not note.startswith("Fecha rara") for note in plan.notes), plan.notes
    assert last_closed(plan) is None
    # D-0162 moved the open `systemd-creds` box to Fase 6: Fase 0 is complete, Fase 1 is current
    assert current_phase(plan) == fase_1


@pytest.mark.parametrize(
    "line",
    [
        "- [x] Aviso a la dueña · por WhatsApp",  # «·» inside the name, no date at the end
        "- [x] Configurar · Telegram",  # one word without digits is not a date attempt
        "- [x] Tarea con punto al final ·",  # nothing after the «·»
        "- [x] Semáforo · D-0044",  # a decision, not a date
        "- [x] Oficina · 3D",  # a digit alone does not make a date
    ],
)
def test_middle_dot_without_date_is_part_of_the_name(line: str) -> None:
    plan = parse_plan(f"### Fase 1 · Base\n{line}\n", TODAY)
    assert plan.phases[0].tasks[0] == Task(done=True, closed_on=None, note=None)
    assert plan.notes == ()


def test_bom_at_start_keeps_the_first_phase() -> None:
    plan = parse_plan("\ufeff### Fase 1 · Base\n- [x] t · 2026-11-02\n", TODAY)
    assert [p.name for p in plan.phases] == ["Fase 1 · Base"]
    assert plan.phases[0].tasks[0].closed_on == date(2026, 11, 2)


def test_code_blocks_are_ignored() -> None:
    text = (
        "### Fase 1 · Base\n"
        "- [x] antes · 2026-11-01\n"
        "```powershell\n"
        "# instalar\n"
        "- [ ] ejemplo dentro del bloque\n"
        "~~~\n"
        "```\n"
        "~~~\n"
        "### Fase 2 · Falsa\n"
        "~~~\n"
        "- [ ] después\n"
    )
    plan = parse_plan(text, TODAY)
    assert [p.name for p in plan.phases] == ["Fase 1 · Base"]
    assert [t.done for t in plan.phases[0].tasks] == [True, False]


@pytest.mark.parametrize(
    "block",
    [
        ["````", "```js", "- [x] dentro · 2026-11-01", "````"],  # a shorter mark with text never closes
        ["```", "x", "```python", "- [x] dentro · 2026-11-01", "```"],  # a mark with text never closes
        ["````", "- [x] dentro · 2026-11-01", "`````"],  # a longer bare mark closes
    ],
    ids=["shorter-with-info", "same-with-info", "longer-bare"],
)
def test_code_block_closes_only_with_a_bare_mark_as_long(block: list[str]) -> None:
    """CommonMark (second review of 2026-11-03): same character, as long or longer, nothing after."""
    text = "### Fase 1 · Base\n- [x] antes · 2026-11-01\n" + "".join(f"{line}\n" for line in block)
    text += "- [ ] después\n"
    plan = parse_plan(text, TODAY)
    assert [t.done for t in plan.phases[0].tasks] == [True, False]


@pytest.mark.parametrize(
    ("heading", "name"),
    [
        ("   ### Fase 1 · Base", "Fase 1 · Base"),  # up to three spaces before
        ("### Fase 1 · C#", "Fase 1 · C#"),  # a «#» stuck to the name stays
        ("### Fase 1 ###", "Fase 1"),  # closing «###» goes away
    ],
)
def test_heading_variants(heading: str, name: str) -> None:
    plan = parse_plan(f"{heading}\n- [ ] tarea\n", TODAY)
    assert [p.name for p in plan.phases] == [name]


def test_empty_heading_ends_the_phase() -> None:
    plan = parse_plan("### Fase 1 · Base\n- [ ] dentro\n###\n- [ ] fuera\n", TODAY)
    assert len(plan.phases[0].tasks) == 1


def test_non_ascii_digits_are_not_a_date() -> None:
    plan = parse_plan("### Fase 1 · Base\n- [x] tarea · ٢٠٢٦-١١-٠٢\n", TODAY)
    assert plan.phases[0].tasks[0] == Task(done=True, closed_on=None, note=None)


@pytest.mark.parametrize("raw", ["hoy", "Anteayer", "2026/11/02", "11-2026", "2026-11-02."])
def test_time_words_and_numbers_after_the_dot_are_date_attempts(raw: str) -> None:
    plan = parse_plan(f"### Fase 1 · Base\n- [x] tarea · {raw}\n", TODAY)
    task = plan.phases[0].tasks[0]
    assert task.closed_on is None and task.note is not None and raw in task.note
    assert len(plan.notes) == 1


# --- Third round (ANBU 4, 2026-12-18): ANBU 10 medio, boxes outside a phase leave a note ---


@pytest.mark.parametrize(
    "text",
    [
        "- [x] suelta antes de la fase · 2026-11-03\n### Fase 1 · Base\n- [ ] dentro\n",
        "### Fase 1 · Base\n- [ ] dentro\n## Ideas para después\n- [ ] idea suelta\n",
        "### Fase 1 · Base\n- [ ] dentro\n###\n- [x] casillaXq7\n",
    ],
)
def test_boxes_outside_a_phase_leave_a_note(text: str) -> None:
    """ANBU 10 medio: a box outside a `### Fase` section is still not counted, but it is no longer lost in
    silence: the plan leaves a note that mentions «Fase». The note does not copy the text of the box."""
    plan = parse_plan(text, TODAY)
    assert [len(p.tasks) for p in plan.phases] == [1]
    assert plan.notes, "a box outside a phase must leave a note"
    assert all("Fase" in note for note in plan.notes), plan.notes
    joined = " ".join(plan.notes)
    # «casillaXq7», not the common word «fuera» (ANBU 5 B1, 2026-12-18): a fixed note could say «fuera».
    for copied in ("suelta", "idea", "casillaXq7"):
        assert copied not in joined


def test_boxes_outside_a_phase_inside_code_leave_no_note() -> None:
    """A box inside a code block is an example, not a box: no note (as the fences of D-0157)."""
    plan = parse_plan("```\n- [x] ejemplo\n```\n### Fase 1 · Base\n- [ ] dentro\n", TODAY)
    assert plan.notes == ()


def test_plan_with_every_box_inside_a_phase_has_no_note() -> None:
    """The normal case stays quiet: every box inside a phase, no note."""
    plan = parse_plan(
        "# Plan\n\nTexto.\n\n### Fase 1 · Base\n- [ ] dentro\n- [x] hecha · 2026-11-02\n", TODAY
    )
    assert plan.notes == ()
