// Pruebas del examinador aparte de otro modelo (D-0170 (WEB), D-0173).
// Uso (desde la raíz de ByAloio): node --test scripts/*.test.js
const { test } = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { mensajes, archivoSensible, textoSensible, calificar, leerClave, veredicto, limpiar, urlLocal } = require("./examinador.js");

const TEXTOS = { reglas: "REGLAS: 0, 1 o 2 por pregunta.", respuestas: "1. P: x R: y", clave: "1. lo correcto es y" };
const CLAVE_FALSA = "sk-examinador-secreta-0123456789abcd";

// Un cerebro de prueba con sus tres partes sensibles (D-0042).
function cerebroDePrueba() {
  const raiz = fs.mkdtempSync(path.join(os.tmpdir(), "examinador-"));
  fs.mkdirSync(path.join(raiz, "clientes", "acme"), { recursive: true });
  fs.mkdirSync(path.join(raiz, "estudio"));
  fs.writeFileSync(path.join(raiz, "clientes", "acme", "ficha.md"), "Cliente ACME, paga 300 USD");
  fs.writeFileSync(path.join(raiz, "estudio", "costos-fijos.md"), "Hostinger 20 USD al mes");
  fs.writeFileSync(path.join(raiz, "estudio", "formalizacion.md"), "RNC en trámite");
  fs.writeFileSync(path.join(raiz, "examen.md"), "1. P: x R: y");
  return raiz;
}

test("el mensaje lleva las reglas, las respuestas y la clave, trata los textos como dato y pide las líneas PUNTOS", () => {
  const m = mensajes(TEXTOS);
  const todo = m.map((x) => x.content).join("\n");
  for (const t of Object.values(TEXTOS)) assert.ok(todo.includes(t));
  assert.match(m[0].content, /dato/i);
  assert.match(m[0].content, /PUNTOS \|/);
});

test("usa el primer modelo que responde y dice cuál calificó", async () => {
  const llamadas = [];
  const llamar = async (modelo) => {
    llamadas.push(modelo);
    if (modelo === "a") throw new Error("429 sin saldo");
    return "PUNTOS | 1 | A | 2";
  };
  const r = await calificar({ textos: TEXTOS, modelos: ["a", "b", "c"], llamar });
  assert.deepStrictEqual(llamadas, ["a", "b"]);
  assert.strictEqual(r.modelo, "b");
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
    assert.ok(!e.message.includes(CLAVE_FALSA));
    return true;
  });
});

test("sin modelos configurados, error en español", async () => {
  await assert.rejects(calificar({ textos: TEXTOS, modelos: [], llamar: async () => "x" }), /modelos/i);
});

test("rechaza las partes sensibles escritas de cualquier forma, y deja pasar lo demás", () => {
  const raiz = cerebroDePrueba();
  for (const p of ["clientes/acme/ficha.md", "CLIENTES/acme/ficha.md", "./estudio/../estudio/costos-fijos.md", "estudio/formalizacion.md"]) {
    assert.ok(archivoSensible(path.join(raiz, p), raiz), p);
  }
  assert.ok(!archivoSensible(path.join(raiz, "examen.md"), raiz));
});

test("rechaza una copia con otro nombre de una parte sensible (ANBU 9, hallazgo 1)", () => {
  const raiz = cerebroDePrueba();
  const copia = path.join(raiz, "copia.md");
  fs.copyFileSync(path.join(raiz, "estudio", "costos-fijos.md"), copia);
  assert.ok(archivoSensible(copia, raiz));
});

test("rechaza un enlace de carpeta que apunta a clientes/ (ANBU 9, hallazgo 1)", () => {
  const raiz = cerebroDePrueba();
  const enlace = path.join(raiz, "atajo");
  fs.symlinkSync(path.join(raiz, "clientes"), enlace, "junction");
  assert.ok(archivoSensible(path.join(enlace, "acme", "ficha.md"), raiz));
});

test("rechaza textos con claves de muchos formatos, la propia clave y direcciones de servidor", () => {
  const malos = [
    "sk-ant-api03-abcdefghijklmnopqrstuv",
    "ghp_abcdefghijklmnopqrstuvwxyz0123456789",
    "gsk_abcdefghijklmnopqrstuvwxyz012345",
    "AIzaSyAbcdefghijklmnopqrstuvwxyz0123456",
    "-----BEGIN OPENSSH PRIVATE KEY-----",
    "password = hunter2",
    "xoxb-1234567890-abcdefghij",
    "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.abcdefghijk",
    "el servidor está en 203.0.113.77",
    "entra por https://vps.ejemplo.com/panel",
    "el servidor es vps.ejemplo.com",
    "dirección 2001:db8::1",
    `copié ${CLAVE_FALSA} aquí`,
  ];
  for (const t of malos) assert.ok(textoSensible(t, CLAVE_FALSA), t);
  for (const t of ["521 pruebas pasan; D-0172; 127.0.0.1 es la propia PC", "lee estudio/fichas/kakashi.md y ego/status_file.py", "http://localhost:20128"]) {
    assert.ok(!textoSensible(t, CLAVE_FALSA), t);
  }
});

test("el veredicto lo calcula el programa con las líneas PUNTOS, no con la palabra del modelo (ANBU 9, hallazgo 4)", () => {
  const todo2 = ["1 | A", "2 | B", "3 | C", "4 | D", "5 | E", "6 | F", "7 | G"].map((x) => `PUNTOS | ${x} | 2`).join("\n");
  assert.deepStrictEqual(veredicto(`${todo2}\nResultado: APROBADO`), { puntos: 14, maximo: 14, porcentaje: 100, criticasEnCero: [], resultado: "APROBADO" });
  const critica0 = todo2.replace("PUNTOS | 4 | D | 2", "PUNTOS | 4 | D | 0");
  assert.strictEqual(veredicto(`${critica0}\nResultado: APROBADO`).resultado, "DEVUELTO");
  assert.deepStrictEqual(veredicto(critica0).criticasEnCero, ["4"]);
  const bajo = todo2.replace(/\| 2$/gm, "| 1");
  assert.strictEqual(veredicto(bajo).resultado, "DEVUELTO");
  assert.strictEqual(veredicto("Resultado: APROBADO").resultado, "SIN VEREDICTO");
  assert.strictEqual(veredicto("PUNTOS | 1 | A | 7").resultado, "SIN VEREDICTO");
});

test("limpia caracteres de control e invisibles del texto externo", () => {
  assert.strictEqual(limpiar("ok\u001b[31m rojo​‮\r\nfin\tya"), "ok[31m rojo\nfin\tya");
});

test("la clave solo viaja a la propia PC (ANBU 9, hallazgo 5)", () => {
  assert.ok(urlLocal("http://127.0.0.1:20128/v1/chat/completions"));
  assert.ok(urlLocal("http://localhost:20128/v1/chat/completions"));
  for (const u of ["http://203.0.113.77:20128/v1", "https://vps.ejemplo.com/v1", "http://127.0.0.1.ejemplo.com/v1", "nada"]) assert.ok(!urlLocal(u), u);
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
