// Pruebas del medidor de contexto (D-0153 (WEB)).
// Uso (desde la raíz de ByAloio): node --test scripts/
const { test } = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
// Keep the test state apart from the real one (os.tmpdir reads these on every call).
const aparte = fs.mkdtempSync(path.join(os.tmpdir(), "ctx-estado-"));
process.env.TMPDIR = process.env.TEMP = process.env.TMP = aparte;
delete process.env.ALOIO_VENTANA_CONTEXTO;
const { porcentaje, barra, aviso, archivoDe, archivoVentanas } = require("./contexto.js");

let n = 0;
const sesionNueva = () => {
  const id = `prueba-${process.pid}-${Date.now()}-${n++}`;
  fs.rmSync(archivoDe(id), { force: true });
  return id;
};

const transcript = (filas) => {
  const ruta = path.join(fs.mkdtempSync(path.join(os.tmpdir(), "ctx-")), "t.jsonl");
  fs.writeFileSync(ruta, filas.map((f) => JSON.stringify(f)).join("\n"));
  return ruta;
};

test("usa el porcentaje que da Claude Code", () => {
  assert.strictEqual(porcentaje({ context_window: { used_percentage: 37.6 } }), 38);
});

test("sin dato directo, lo calcula con la última respuesta del transcript", () => {
  const ruta = transcript([
    { type: "assistant", message: { usage: { input_tokens: 10, cache_read_input_tokens: 50000 } } },
    { type: "assistant", isSidechain: true, message: { usage: { input_tokens: 190000 } } },
    { type: "user", message: { content: "hola" } },
  ]);
  assert.strictEqual(porcentaje({ transcript_path: ruta }), 25);
  assert.strictEqual(porcentaje({ transcript_path: ruta, model: { id: "claude-x[1m]" } }), 5);
});

test("sin datos no inventa un número", () => {
  assert.strictEqual(porcentaje({}), null);
  assert.strictEqual(porcentaje({ transcript_path: "/no/existe.jsonl" }), null);
});

test("la barra muestra el porcentaje y marca desde el 50 %", () => {
  const s = sesionNueva();
  assert.match(barra({ session_id: s, context_window: { used_percentage: 20 } }), /Contexto: 20 %$/);
  assert.match(barra({ session_id: s, context_window: { used_percentage: 51 } }), /51 % · conviene cerrar/);
});

test("no avisa por debajo del 50 %", () => {
  const s = sesionNueva();
  barra({ session_id: s, context_window: { used_percentage: 49 } });
  assert.strictEqual(aviso({ session_id: s }), "");
});

test("avisa al llegar al 50 % con el porcentaje, una vez por cada tramo de 10", () => {
  const s = sesionNueva();
  barra({ session_id: s, context_window: { used_percentage: 52 } });
  const primero = aviso({ session_id: s });
  assert.match(primero, /va en 52 %/);
  assert.match(primero, /cerrar-sesion/);
  assert.strictEqual(aviso({ session_id: s }), "", "no repite en el mismo tramo");
  barra({ session_id: s, context_window: { used_percentage: 58 } });
  assert.strictEqual(aviso({ session_id: s }), "");
  barra({ session_id: s, context_window: { used_percentage: 61 } });
  assert.match(aviso({ session_id: s }), /va en 61 %/);
});

test("el aviso funciona sin la barra, leyendo el transcript", () => {
  const s = sesionNueva();
  const ruta = transcript([{ type: "assistant", message: { usage: { input_tokens: 130000 } } }]);
  assert.match(aviso({ session_id: s, transcript_path: ruta }), /va en 65 %/);
});

test("como Claude Code, no cuenta los tokens de salida", () => {
  const ruta = transcript([
    { type: "assistant", message: { model: "m-salida", usage: { input_tokens: 100000, output_tokens: 60000 } } },
  ]);
  assert.strictEqual(porcentaje({ transcript_path: ruta }), 50);
});

test("la variable ALOIO_VENTANA_CONTEXTO fija el tamaño de la ventana", () => {
  const ruta = transcript([{ type: "assistant", message: { model: "m-var", usage: { input_tokens: 100000 } } }]);
  process.env.ALOIO_VENTANA_CONTEXTO = "1000000";
  try {
    assert.strictEqual(porcentaje({ transcript_path: ruta }), 10);
  } finally {
    delete process.env.ALOIO_VENTANA_CONTEXTO;
  }
});

test("un modelo que pasó de 200 mil tokens queda aprendido con la ventana de 1 millón", () => {
  const grande = transcript([{ type: "assistant", message: { model: "m-grande", usage: { input_tokens: 250000 } } }]);
  assert.strictEqual(porcentaje({ transcript_path: grande }), 25);
  const despues = transcript([{ type: "assistant", message: { model: "m-grande", usage: { input_tokens: 120000 } } }]);
  assert.strictEqual(porcentaje({ transcript_path: despues }), 12, "antes habría dicho 60 %");
  const otro = transcript([{ type: "assistant", message: { model: "m-chico", usage: { input_tokens: 120000 } } }]);
  assert.strictEqual(porcentaje({ transcript_path: otro }), 60, "otro modelo sigue con 200 mil");
  assert.ok(fs.existsSync(archivoVentanas()));
});
