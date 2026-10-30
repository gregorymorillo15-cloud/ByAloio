// Pruebas de la revisión automática de Gedo Mazo.
// Uso (desde la raíz de ByAloio): node --test scripts/
const { test } = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { revisar } = require("./revisar-gedo-mazo.js");

// Encabezado correcto de la skill de prueba ego:prueba. Un campo en null se quita.
const CAMPOS = {
  name: '"ego:prueba"',
  description: '"Una skill de prueba."',
  origen: '"ECC (affaan-m/ECC), commit abc123"',
  licencia: '"MIT (gedo-mazo/licencias/ECC.txt)"',
  fuentes: '"D-0096"',
  limites: '"No decide nada."',
  escaneo: '"gedo-mazo/escaneos/ego/prueba.md (2026-10-30, riesgo 0)"',
};
const encabezado = (cambios = {}) =>
  [
    "---",
    ...Object.entries({ ...CAMPOS, ...cambios })
      .filter(([, v]) => v !== null)
      .map(([k, v]) => `${k}: ${v}`),
    "---",
    "",
    "# Prueba",
  ].join("\n");

const CATALOGO = "## Skills que ya entraron\n\n| Skill | Fuente |\n| --- | --- |\n| `ego:prueba` | ECC |\n\n## Por entrar\n";

// Arma un Gedo Mazo de prueba en una carpeta temporal y devuelve su raíz.
function gedoMazo({ skill = encabezado(), catalogo = CATALOGO, conEscaneo = true, carpeta = "ego/prueba" } = {}) {
  const raiz = fs.mkdtempSync(path.join(os.tmpdir(), "gedo-"));
  const g = path.join(raiz, "gedo-mazo");
  fs.mkdirSync(path.join(g, "skills", carpeta), { recursive: true });
  fs.mkdirSync(path.join(g, "escaneos", "ego"), { recursive: true });
  if (conEscaneo) fs.writeFileSync(path.join(g, "escaneos", "ego", "prueba.md"), "# escaneo\n");
  fs.writeFileSync(path.join(g, "skills", carpeta, "SKILL.md"), skill);
  fs.writeFileSync(path.join(g, "CATALOGO.md"), catalogo);
  return raiz;
}

// Comprueba que entre los avisos haya uno con todos los textos dados.
function avisa(raiz, ...textos) {
  const avisos = revisar(raiz);
  assert.ok(avisos.some(a => textos.every(t => a.includes(t))), `se esperaba ${textos.join(" + ")} y salió:\n${avisos.join("\n")}`);
}

test("una skill correcta no da avisos", () => {
  assert.deepStrictEqual(revisar(gedoMazo()), []);
});

for (const campo of Object.keys(CAMPOS)) {
  test(`avisa si falta el campo ${campo}`, () => {
    avisa(gedoMazo({ skill: encabezado({ [campo]: null }) }), `falta «${campo}»`);
  });
}

test("avisa si un valor no va entre comillas (E-0011)", () => {
  avisa(gedoMazo({ skill: encabezado({ limites: "No decide: nada." }) }), "«limites» sin comillas");
});

test("avisa si un valor está vacío", () => {
  avisa(gedoMazo({ skill: encabezado({ fuentes: '""' }) }), "«fuentes» vacío");
});

test("avisa si la skill no tiene encabezado", () => {
  avisa(gedoMazo({ skill: "# Sin encabezado\n" }), "sin encabezado");
});

test("avisa si el nombre no coincide con su carpeta (departamento:skill)", () => {
  avisa(gedoMazo({ skill: encabezado({ name: '"ego:otra"' }) }), "debería llamarse «ego:prueba»");
});

test("avisa si el departamento no existe", () => {
  avisa(gedoMazo({ carpeta: "ventas/prueba", skill: encabezado({ name: '"ventas:prueba"' }) }), "departamento «ventas» no existe");
});

test("avisa si el informe de escaneo no existe", () => {
  avisa(gedoMazo({ conEscaneo: false }), "no existe el informe de escaneo");
});

test("avisa si una carpeta de skill no tiene SKILL.md", () => {
  const raiz = gedoMazo();
  fs.mkdirSync(path.join(raiz, "gedo-mazo/skills/ego/vacia"));
  avisa(raiz, "skills/ego/vacia", "sin SKILL.md");
});

test("avisa si la skill no está en la tabla del catálogo", () => {
  avisa(gedoMazo({ catalogo: "## Skills que ya entraron\n\n## Por entrar\n" }), "«ego:prueba» no está en la tabla");
});

test("avisa si el catálogo tiene una skill que no existe", () => {
  const catalogo = "## Skills que ya entraron\n\n| `ego:prueba` | x |\n| `ego:fantasma` | x |\n\n## Por entrar\n";
  avisa(gedoMazo({ catalogo }), "«ego:fantasma»", "no existe");
});

test("avisa si un nombre se repite en el catálogo", () => {
  const catalogo = "## Skills que ya entraron\n\n| `ego:prueba` | x |\n| `ego:prueba` | y |\n\n## Por entrar\n";
  avisa(gedoMazo({ catalogo }), "«ego:prueba» está repetida");
});

test("el Gedo Mazo real pasa la revisión", () => {
  assert.deepStrictEqual(revisar(path.resolve(__dirname, "..")), []);
});
