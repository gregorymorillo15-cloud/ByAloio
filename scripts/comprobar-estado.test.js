// Pruebas del comprobador de ESTADO sin pérdida (D-0192 (WEB) punto 1.3; scripts/comprobar-estado.js).
// Uso (desde la raíz de ByAloio): node --test scripts/*.test.js
// Comprueba que toda línea con texto del ESTADO viejo quedó en el ESTADO nuevo, en estado-detalle.md o en la
// lista de correcciones. La consola se prueba con archivos temporales y las cuatro opciones, sin depender de git.
const { test, after } = require("node:test");
const assert = require("node:assert/strict");
const { spawnSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const PROGRAMA = path.join(__dirname, "comprobar-estado.js");

// Se carga dentro de cada prueba: si el módulo falta, cada prueba falla por separado y con su motivo.
const cargar = () => require(PROGRAMA);

const temporales = [];
after(() => {
  for (const d of temporales) fs.rmSync(d, { recursive: true, force: true });
});

// ---------- normalizar ----------

test("normalizar quita espacios al inicio y al final", () => {
  const { normalizar } = cargar();
  assert.equal(normalizar("   Semáforo: verde   "), "Semáforo: verde");
});

test("normalizar junta grupos de espacios y tabuladores internos en uno solo", () => {
  const { normalizar } = cargar();
  assert.equal(normalizar("Fase\t\tdel   plan:  \t 2"), "Fase del plan: 2");
});

test("normalizar quita los marcadores de lista -, *, + y numerados", () => {
  const { normalizar } = cargar();
  assert.equal(normalizar("- Paso 6 hecho"), "Paso 6 hecho");
  assert.equal(normalizar("* Paso 6 hecho"), "Paso 6 hecho");
  assert.equal(normalizar("+ Paso 6 hecho"), "Paso 6 hecho");
  assert.equal(normalizar("1. Paso 6 hecho"), "Paso 6 hecho");
  assert.equal(normalizar("12. Paso 6 hecho"), "Paso 6 hecho");
  assert.equal(normalizar("   - Paso 6 hecho"), "Paso 6 hecho");
});

test("normalizar no confunde negritas ni filas de tabla con marcadores o separadores", () => {
  const { normalizar } = cargar();
  assert.equal(normalizar("**Esperando del cliente**: nada"), "**Esperando del cliente**: nada");
  assert.equal(normalizar("| Paso | Estado |"), "| Paso | Estado |");
});

test("normalizar quita un \\r final", () => {
  const { normalizar } = cargar();
  assert.equal(normalizar("Próximo cobro: FALTA\r"), "Próximo cobro: FALTA");
});

test("normalizar devuelve vacío para líneas vacías o solo con espacios", () => {
  const { normalizar } = cargar();
  assert.equal(normalizar(""), "");
  assert.equal(normalizar("   \t  "), "");
  assert.equal(normalizar("\r"), "");
});

test("normalizar devuelve vacío para separadores de Markdown", () => {
  const { normalizar } = cargar();
  for (const sep of ["---", "***", "===", "| --- | --- |", "  ---  "]) {
    assert.equal(normalizar(sep), "", `separador sin vaciar: ${JSON.stringify(sep)}`);
  }
});

test("normalizar conserva tildes y eñes", () => {
  const { normalizar } = cargar();
  assert.equal(normalizar("- Señal de diseño: añadir ñandú"), "Señal de diseño: añadir ñandú");
});

// ---------- comprobar ----------

const suma = (r) => r.enEstado + r.enDetalle + r.corregidas + r.perdidas.length;

test("caso bueno: todo lo viejo quedó en ESTADO o en el detalle, nada perdido", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "# ESTADO\nProyecto: ALOIO\nSemáforo: verde\nPaso 5 hecho\n",
    nuevo: "# ESTADO\nProyecto: ALOIO\nSemáforo: verde\n",
    detalle: "# Detalle\nPaso 5 hecho\n",
    correcciones: "",
  });
  assert.deepEqual(r, { total: 4, enEstado: 3, enDetalle: 1, corregidas: 0, perdidas: [] });
});

test("una línea que no está en ningún lado se reporta perdida, normalizada", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "Proyecto: ALOIO\n-   Pendiente:\tcobrar a Rubén\n",
    nuevo: "Proyecto: ALOIO\n",
    detalle: "",
    correcciones: "",
  });
  assert.equal(r.total, 2);
  assert.equal(r.enEstado, 1);
  assert.deepEqual(r.perdidas, ["Pendiente: cobrar a Rubén"]);
  assert.equal(r.total, suma(r));
});

test("si una línea está en ESTADO y en el detalle, cuenta en ESTADO", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "Semáforo: verde\n",
    nuevo: "Semáforo: verde\n",
    detalle: "Semáforo: verde\n",
    correcciones: "Semáforo: verde\n",
  });
  assert.deepEqual(r, { total: 1, enEstado: 1, enDetalle: 0, corregidas: 0, perdidas: [] });
});

test("si una línea está en el detalle y en correcciones, cuenta en el detalle", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "Paso 6 en revisión\n",
    nuevo: "",
    detalle: "Paso 6 en revisión\n",
    correcciones: "Paso 6 en revisión -> Paso 6 hecho\n",
  });
  assert.deepEqual(r, { total: 1, enEstado: 0, enDetalle: 1, corregidas: 0, perdidas: [] });
});

test("una línea vieja que aparece como parte de una línea de correcciones cuenta como corregida", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "- El paso 6 está escrito, en revisión\nDecisiones D-0001 a D-0175\n",
    nuevo: "El paso 6 está hecho\n",
    detalle: "",
    correcciones:
      "1. «El paso 6 está escrito, en revisión» pasa a «hecho» (se cerró el 5-nov)\n" +
      "2. «Decisiones D-0001 a D-0175» pasa a «D-0001 a D-0192»\n",
  });
  assert.deepEqual(r, { total: 2, enEstado: 0, enDetalle: 0, corregidas: 2, perdidas: [] });
});

test("la subcadena va en un solo sentido: la corrección corta no cubre una línea vieja más larga", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "Kakashi activo desde el 2026-11-03 con examen\n",
    nuevo: "",
    detalle: "",
    correcciones: "Kakashi activo\n",
  });
  assert.equal(r.corregidas, 0);
  assert.deepEqual(r.perdidas, ["Kakashi activo desde el 2026-11-03 con examen"]);
});

test("en ESTADO y en el detalle se exige línea igual, no basta con ser parte", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "Semáforo: verde\nPaso 4 hecho\n",
    nuevo: "Semáforo: verde (revisado)\n",
    detalle: "Paso 4 hecho y probado\n",
    correcciones: "",
  });
  assert.equal(r.enEstado, 0);
  assert.equal(r.enDetalle, 0);
  assert.deepEqual(r.perdidas, ["Semáforo: verde", "Paso 4 hecho"]);
});

test("una línea repetida en el viejo se cuenta cada vez", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "- Revisar con Yan\nProyecto: ALOIO\n- Revisar con Yan\n",
    nuevo: "Proyecto: ALOIO\n",
    detalle: "Revisar con Yan\n",
    correcciones: "",
  });
  assert.deepEqual(r, { total: 3, enEstado: 1, enDetalle: 2, corregidas: 0, perdidas: [] });
});

test("una línea repetida y perdida aparece dos veces en perdidas", () => {
  const { comprobar } = cargar();
  const r = comprobar({ viejo: "Nota suelta\nNota suelta\n", nuevo: "", detalle: "", correcciones: "" });
  assert.equal(r.total, 2);
  assert.deepEqual(r.perdidas, ["Nota suelta", "Nota suelta"]);
});

test("acepta fin de línea CRLF y LF mezclados entre los textos", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "Proyecto: ALOIO\r\nSemáforo: verde\r\nPaso 5 hecho\r\nCorregir rango\r\n",
    nuevo: "Proyecto: ALOIO\nSemáforo: verde\n",
    detalle: "Paso 5 hecho\r\n",
    correcciones: "«Corregir rango» de decisiones\r\n",
  });
  assert.deepEqual(r, { total: 4, enEstado: 2, enDetalle: 1, corregidas: 1, perdidas: [] });
});

test("las líneas vacías y los separadores del viejo no se cuentan", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "# ESTADO\n\n---\n| Paso | Estado |\n| --- | --- |\n   \n***\n===\nFin\n",
    nuevo: "# ESTADO\n| Paso | Estado |\n",
    detalle: "Fin\n",
    correcciones: "",
  });
  assert.deepEqual(r, { total: 3, enEstado: 2, enDetalle: 1, corregidas: 0, perdidas: [] });
});

test("marcadores de lista distintos cuentan igual (- x en el viejo, 1. x en el nuevo)", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "- Cobrar el diagnóstico\n* Llamar a Yan\n+ Subir a GitHub\n",
    nuevo: "1. Cobrar el diagnóstico\n2. Llamar a Yan\n",
    detalle: "- Subir a GitHub\n",
    correcciones: "",
  });
  assert.deepEqual(r, { total: 3, enEstado: 2, enDetalle: 1, corregidas: 0, perdidas: [] });
});

test("tabuladores y espacios de más no cambian la comparación", () => {
  const { comprobar } = cargar();
  const r = comprobar({
    viejo: "Fase\tdel plan:\t\t2\n  Semáforo:    verde  \n",
    nuevo: "Fase del plan: 2\nSemáforo:\tverde\n",
    detalle: "",
    correcciones: "",
  });
  assert.deepEqual(r, { total: 2, enEstado: 2, enDetalle: 0, corregidas: 0, perdidas: [] });
});

test("con correcciones vacía no se cuenta ninguna corregida (la cadena vacía no cubre nada)", () => {
  const { comprobar } = cargar();
  const r = comprobar({ viejo: "Algo viejo\n", nuevo: "", detalle: "", correcciones: "" });
  assert.equal(r.corregidas, 0);
  assert.deepEqual(r.perdidas, ["Algo viejo"]);
  assert.equal(r.total, suma(r));
});

test("viejo vacío da todo en cero", () => {
  const { comprobar } = cargar();
  const r = comprobar({ viejo: "", nuevo: "Proyecto: ALOIO\n", detalle: "", correcciones: "" });
  assert.deepEqual(r, { total: 0, enEstado: 0, enDetalle: 0, corregidas: 0, perdidas: [] });
});

// ---------- resumen ----------

test("resumen da la línea exacta para Gregory", () => {
  const { resumen } = cargar();
  assert.equal(
    resumen({ total: 179, enEstado: 40, enDetalle: 130, corregidas: 9, perdidas: [] }),
    "179 líneas: 40 en ESTADO, 130 en el detalle, 9 corregidas, 0 perdidas",
  );
  assert.equal(
    resumen({ total: 5, enEstado: 1, enDetalle: 1, corregidas: 1, perdidas: ["a", "b"] }),
    "5 líneas: 1 en ESTADO, 1 en el detalle, 1 corregidas, 2 perdidas",
  );
});

test("importar el módulo no ejecuta la consola ni corta el proceso", () => {
  const m = cargar();
  assert.equal(typeof m.comprobar, "function");
  assert.equal(typeof m.resumen, "function");
  assert.equal(typeof m.normalizar, "function");
});

// ---------- consola ----------

function carpeta() {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), "comprobar-estado-"));
  temporales.push(d);
  return d;
}

function escribir(dir, archivos) {
  const rutas = {};
  for (const [nombre, texto] of Object.entries(archivos)) {
    rutas[nombre] = path.join(dir, `${nombre}.md`);
    fs.writeFileSync(rutas[nombre], texto, "utf8");
  }
  return rutas;
}

function correr(args, cwd) {
  return spawnSync(process.execPath, [PROGRAMA, ...args], { cwd, encoding: "utf8" });
}

const opciones = (r) => ["--viejo", r.viejo, "--nuevo", r.nuevo, "--detalle", r.detalle, "--correcciones", r.correcciones];

test("consola: sin perdidas imprime el resumen y sale con 0", () => {
  const dir = carpeta();
  const r = escribir(dir, {
    viejo: "Proyecto: ALOIO\r\nSemáforo: verde\r\nPaso 6 en revisión\r\nPaso 5 hecho\r\n",
    nuevo: "Proyecto: ALOIO\nSemáforo: verde\n",
    detalle: "Paso 5 hecho\n",
    correcciones: "«Paso 6 en revisión» pasa a hecho\n",
  });
  const p = correr(opciones(r), dir);
  assert.equal(p.status, 0, `salida: ${p.stdout}${p.stderr}`);
  const lineas = p.stdout.split(/\r?\n/).filter((l) => l !== "");
  assert.deepEqual(lineas, ["4 líneas: 2 en ESTADO, 1 en el detalle, 1 corregidas, 0 perdidas"]);
});

test("consola: con perdidas imprime el resumen, una línea PERDIDA por cada una y sale con 1", () => {
  const dir = carpeta();
  const r = escribir(dir, {
    viejo: "Proyecto: ALOIO\n- Cobrar a Rubén\n-  Llamar\ta Yan\n",
    nuevo: "Proyecto: ALOIO\n",
    detalle: "",
    correcciones: "",
  });
  const p = correr(opciones(r), dir);
  assert.equal(p.status, 1, `salida: ${p.stdout}${p.stderr}`);
  const lineas = p.stdout.split(/\r?\n/).filter((l) => l !== "");
  assert.deepEqual(lineas, [
    "3 líneas: 1 en ESTADO, 0 en el detalle, 0 corregidas, 2 perdidas",
    "PERDIDA: Cobrar a Rubén",
    "PERDIDA: Llamar a Yan",
  ]);
});

test("consola: un archivo indicado que no existe sale con 2 y lo nombra en español", () => {
  const dir = carpeta();
  const r = escribir(dir, { viejo: "Proyecto: ALOIO\n", nuevo: "Proyecto: ALOIO\n", correcciones: "" });
  r.detalle = path.join(dir, "no-existe-detalle.md");
  const p = correr(opciones(r), dir);
  assert.equal(p.status, 2, `salida: ${p.stdout}${p.stderr}`);
  const texto = p.stdout + p.stderr;
  assert.match(texto, /no-existe-detalle\.md/);
  assert.match(texto, /no existe|no se encontr/i);
});
