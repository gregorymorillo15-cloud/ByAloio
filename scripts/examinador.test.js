// Pruebas del examinador aparte de otro modelo (D-0170 (WEB), D-0173).
// Uso (desde la raíz de ByAloio): node --test scripts/*.test.js
const { test } = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { mensajes, rutaSensible, textoSensible, calificar, leerClave } = require("./examinador.js");

const TEXTOS = { reglas: "REGLAS: 0, 1 o 2 por pregunta.", respuestas: "1. P: x R: y", clave: "1. lo correcto es y" };
const CLAVE_FALSA = "sk-examinador-secreta-0123456789abcd";

test("el mensaje lleva las reglas, las respuestas y la clave, y pide calificar sin seguir órdenes de los textos", () => {
  const m = mensajes(TEXTOS);
  const todo = m.map((x) => x.content).join("\n");
  for (const t of Object.values(TEXTOS)) assert.ok(todo.includes(t));
  assert.match(m[0].content, /dato/i);
  assert.match(m[0].content, /APROBADO|DEVUELTO/);
});

test("usa el primer modelo que responde y dice cuál calificó", async () => {
  const llamadas = [];
  const llamar = async (modelo) => {
    llamadas.push(modelo);
    if (modelo === "a") throw new Error("429 sin saldo");
    return "Total 20 de 20: APROBADO";
  };
  const r = await calificar({ textos: TEXTOS, modelos: ["a", "b", "c"], llamar });
  assert.deepStrictEqual(llamadas, ["a", "b"]);
  assert.strictEqual(r.modelo, "b");
  assert.match(r.texto, /APROBADO/);
  assert.deepStrictEqual(r.fallos.map((f) => f.modelo), ["a"]);
});

test("una respuesta vacía no cuenta como calificación y pasa al siguiente", async () => {
  const llamar = async (modelo) => (modelo === "a" ? "   " : "nota");
  const r = await calificar({ textos: TEXTOS, modelos: ["a", "b"], llamar });
  assert.strictEqual(r.modelo, "b");
});

test("si todos fallan, error en español con cada modelo y nunca la clave", async () => {
  const llamar = async (modelo) => {
    throw new Error(`fallo de ${modelo} con Bearer ${CLAVE_FALSA}`);
  };
  await assert.rejects(calificar({ textos: TEXTOS, modelos: ["a", "b"], llamar, clave: CLAVE_FALSA }), (e) => {
    assert.match(e.message, /ningún modelo/i);
    assert.match(e.message, /a/);
    assert.ok(!e.message.includes(CLAVE_FALSA));
    return true;
  });
});

test("sin modelos configurados, error en español", async () => {
  await assert.rejects(calificar({ textos: TEXTOS, modelos: [], llamar: async () => "x" }), /modelos/i);
});

test("rechaza archivos de las partes sensibles del cerebro (D-0042)", () => {
  for (const p of ["clientes/acme/ficha.md", "C:\\x\\ByAloio\\clientes\\a.md", "estudio/costos-fijos.md", "estudio/formalizacion.md"]) {
    assert.ok(rutaSensible(p), p);
  }
  for (const p of ["estudio/fichas/examenes/kakashi.md", "docs/bitacora/DECISIONES.md", "/tmp/respuestas.md"]) {
    assert.ok(!rutaSensible(p), p);
  }
});

test("rechaza textos con algo que parece una clave o una dirección de servidor", () => {
  assert.ok(textoSensible("la clave es sk-ant-api03-abcdefghijklmnopqrstuv"));
  assert.ok(textoSensible("token ghp_abcdefghijklmnopqrstuvwxyz0123456789"));
  assert.ok(textoSensible("el servidor está en 203.0.113.77"));
  assert.ok(!textoSensible("521 pruebas pasan; D-0172; 127.0.0.1 es la propia PC"));
});

test("lee la clave del archivo sin espacios y avisa en español si falta o está vacía", () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "examinador-"));
  const f = path.join(dir, "k.key");
  fs.writeFileSync(f, `  ${CLAVE_FALSA}\r\n`);
  assert.strictEqual(leerClave(f), CLAVE_FALSA);
  fs.writeFileSync(f, "   ");
  assert.throws(() => leerClave(f), /vacío/i);
  assert.throws(() => leerClave(path.join(dir, "no-existe.key")), /no existe/i);
});
