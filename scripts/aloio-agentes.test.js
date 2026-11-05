// Pruebas del instalador de agentes del kit (D-0178; estudio/metodo-aloio/pc/aloio-agentes.mjs).
// Uso (desde la raíz de ByAloio): node --test scripts/*.test.js
// Cada prueba corre el instalador como proceso aparte, con ALOIO_CEREBRO, ALOIO_AGENTES, ALOIO_APROBADOS,
// HOME y USERPROFILE apuntando a carpetas temporales nuevas: nunca toca ~/.claude/agents, ~/.aloio ni el cerebro real.
const { test, after } = require("node:test");
const assert = require("node:assert");
const { spawnSync, execFileSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const INSTALADOR = path.join(__dirname, "..", "estudio", "metodo-aloio", "pc", "aloio-agentes.mjs");
const MARCA = "<!-- aloio-agentes: copia automática del cerebro; no editar aquí -->";

// Fotografía de las carpetas reales: al final deben seguir igual.
const reales = [path.join(os.homedir(), ".claude", "agents"), path.join(os.homedir(), ".aloio")];
const foto = (dir) => {
  if (!fs.existsSync(dir)) return "no existe";
  return fs
    .readdirSync(dir)
    .map((f) => `${f}:${fs.lstatSync(path.join(dir, f)).mtimeMs}`)
    .sort()
    .join("|");
};
const fotoAntes = reales.map(foto);

const temporales = [];
after(() => {
  for (const d of temporales) fs.rmSync(d, { recursive: true, force: true });
  assert.deepStrictEqual(reales.map(foto), fotoAntes, "las carpetas reales de agentes y del cerebro cambiaron");
});

function sandbox() {
  const raiz = fs.mkdtempSync(path.join(os.tmpdir(), "aloio-agentes-"));
  temporales.push(raiz);
  const s = {
    raiz,
    cerebro: path.join(raiz, "cerebro"),
    agentes: path.join(raiz, "agentes"),
    aprobados: path.join(raiz, "aprobados.json"),
    casa: path.join(raiz, "casa"),
  };
  fs.mkdirSync(s.casa);
  return s;
}

function git(s, args) {
  return execFileSync(
    "git",
    ["-C", s.cerebro, "-c", "user.name=Prueba", "-c", "user.email=prueba@example.invalid", ...args],
    { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"], env: entorno(s) },
  );
}

function cerebroNuevo(s, fichas = {}) {
  fs.mkdirSync(path.join(s.cerebro, ".claude", "agents"), { recursive: true });
  git(s, ["init", "-q"]);
  git(s, ["config", "core.autocrlf", "false"]);
  fs.writeFileSync(path.join(s.cerebro, "LEEME.md"), "cerebro de prueba\n");
  escribirFichas(s, fichas);
  guardar(s, "inicio");
}

function escribirFichas(s, fichas) {
  for (const [archivo, texto] of Object.entries(fichas)) {
    const ruta = path.join(s.cerebro, ".claude", "agents", archivo);
    if (texto === null) fs.rmSync(ruta);
    else fs.writeFileSync(ruta, texto);
  }
}

function guardar(s, mensaje) {
  git(s, ["add", "-A"]);
  git(s, ["commit", "-q", "--allow-empty", "-m", mensaje]);
}

function entorno(s) {
  return {
    ...process.env,
    ALOIO_CEREBRO: s.cerebro,
    ALOIO_AGENTES: s.agentes,
    ALOIO_APROBADOS: s.aprobados,
    HOME: s.casa,
    USERPROFILE: s.casa,
    GIT_CONFIG_NOSYSTEM: "1",
  };
}

function correr(s, ...args) {
  const r = spawnSync(process.execPath, [INSTALADOR, ...args], {
    encoding: "utf8",
    env: entorno(s),
    timeout: 30000,
  });
  let contexto = "";
  if (r.stdout) {
    const json = JSON.parse(r.stdout);
    assert.strictEqual(json.hookSpecificOutput.hookEventName, "SessionStart");
    contexto = json.hookSpecificOutput.additionalContext;
  }
  return { codigo: r.status, salida: r.stdout, contexto };
}

const ficha = (nombre, { tools = "Read, Grep", extra = "", cuerpo = "Cuerpo de la ficha." } = {}) =>
  `---\nname: ${nombre}\ndescription: Agente de prueba\ntools: ${tools}\n${extra}---\n\n# ${nombre}\n\n${cuerpo}\n`;

const instalado = (s, nombre) => path.join(s.agentes, `${nombre}.md`);
const leer = (ruta) => fs.readFileSync(ruta, "utf8");
const registro = (s) => JSON.parse(leer(path.join(s.agentes, ".aloio-instalados.json")));

// 1. Aprobar e instalar
test("approve installs the card and the next session installs it again with the SessionStart JSON", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });

  const r1 = correr(s, "--aprobar");
  assert.strictEqual(r1.codigo, 0);
  assert.match(r1.contexto, /Agentes de ALOIO disponibles en esta sesión .*: ficha-uno\./);
  const copia = leer(instalado(s, "ficha-uno"));
  assert.ok(copia.includes(MARCA), "la copia lleva la marca");
  assert.ok(copia.includes("Cuerpo de la ficha."));
  assert.ok(copia.startsWith("---\nname: ficha-uno\n"), "la cabecera queda arriba, intacta");
  assert.deepStrictEqual(registro(s), ["ficha-uno"]);
  assert.ok(JSON.parse(leer(s.aprobados))["ficha-uno"], "queda la huella aprobada");

  fs.rmSync(instalado(s, "ficha-uno"));
  const r2 = correr(s);
  assert.strictEqual(r2.codigo, 0);
  assert.match(r2.contexto, /Agentes de ALOIO disponibles en esta sesión .*: ficha-uno\./);
  assert.doesNotMatch(r2.contexto, /Avisos/);
  assert.ok(fs.existsSync(instalado(s, "ficha-uno")));
});

test("Windows line endings in a card are accepted and the approval still matches", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-crlf.md": ficha("ficha-crlf").replace(/\n/g, "\r\n") });
  assert.match(correr(s, "--aprobar").contexto, /: ficha-crlf\./);
  assert.match(correr(s).contexto, /: ficha-crlf\./);
});

// 2. Fichas sin aprobar
test("a card that arrives later without approval is not installed and the session is warned", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });
  correr(s, "--aprobar");
  escribirFichas(s, { "ficha-nueva.md": ficha("ficha-nueva") });
  guardar(s, "llega una ficha nueva");

  const r = correr(s);
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /: ficha-uno\./);
  assert.match(r.contexto, /ficha-nueva: hay una versión nueva o sin aprobar .*\(no se instala\)\./);
  assert.ok(!fs.existsSync(instalado(s, "ficha-nueva")));
  assert.deepStrictEqual(registro(s), ["ficha-uno"]);
});

test("a changed card without approval keeps the previously approved copy and warns", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno", { cuerpo: "Versión aprobada." }) });
  correr(s, "--aprobar");
  escribirFichas(s, { "ficha-uno.md": ficha("ficha-uno", { cuerpo: "Versión cambiada sin aprobar." }) });
  guardar(s, "cambia la ficha");

  const r = correr(s);
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /: ficha-uno\./);
  assert.match(r.contexto, /ficha-uno: hay una versión nueva o sin aprobar .*\(sigue la copia ya aprobada\)\./);
  const copia = leer(instalado(s, "ficha-uno"));
  assert.ok(copia.includes("Versión aprobada."));
  assert.ok(!copia.includes("Versión cambiada sin aprobar."));
  assert.deepStrictEqual(registro(s), ["ficha-uno"]);

  // con el «sí» de Gregory, entra la nueva
  correr(s, "--aprobar");
  assert.ok(leer(instalado(s, "ficha-uno")).includes("Versión cambiada sin aprobar."));
});

test("without any approval file nothing is installed", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });
  const r = correr(s);
  assert.strictEqual(r.codigo, 0);
  assert.doesNotMatch(r.contexto, /disponibles/);
  assert.match(r.contexto, /ficha-uno: .*sin aprobar.*\(no se instala\)/);
  assert.ok(!fs.existsSync(instalado(s, "ficha-uno")));
});

// 3. Agentes propios de Gregory
test("never overwrites Gregory's own agent with the same name, even with approval", () => {
  const s = sandbox();
  cerebroNuevo(s, { "mi-agente.md": ficha("mi-agente") });
  fs.mkdirSync(s.agentes, { recursive: true });
  const propio = "---\nname: mi-agente\ndescription: el mío\ntools: Read\n---\n\nAgente propio de Gregory.\n";
  fs.writeFileSync(instalado(s, "mi-agente"), propio);

  const r = correr(s, "--aprobar");
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /mi-agente: ya hay un agente propio con ese nombre; no se toca\./);
  assert.strictEqual(leer(instalado(s, "mi-agente")), propio);
  assert.deepStrictEqual(registro(s), []);

  // y en la sesión siguiente tampoco
  correr(s);
  assert.strictEqual(leer(instalado(s, "mi-agente")), propio);
});

test("without a registry, only copies with the mark right after the header count as installed by it", () => {
  const s = sandbox();
  cerebroNuevo(s, { "copia-vieja.md": ficha("copia-vieja"), "con-marca-abajo.md": ficha("con-marca-abajo") });
  correr(s, "--aprobar");
  fs.rmSync(path.join(s.agentes, ".aloio-instalados.json"));
  // un agente propio que menciona la marca en el cuerpo, no justo tras la cabecera
  const propio = `---\nname: con-marca-abajo\ndescription: el mío\ntools: Read\n---\n\nTexto propio.\n${MARCA}\n`;
  fs.writeFileSync(instalado(s, "con-marca-abajo"), propio);

  const r = correr(s);
  assert.match(r.contexto, /: copia-vieja\./);
  assert.match(r.contexto, /con-marca-abajo: ya hay un agente propio con ese nombre; no se toca\./);
  assert.strictEqual(leer(instalado(s, "con-marca-abajo")), propio);
  assert.deepStrictEqual(registro(s), ["copia-vieja"]);
});

// 4. Borrado solo de lo suyo
test("removes only what it installed when the card leaves the brain, never a foreign agent", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno"), "ficha-dos.md": ficha("ficha-dos") });
  correr(s, "--aprobar");
  const ajeno = path.join(s.agentes, "ajeno.md");
  fs.writeFileSync(ajeno, "---\nname: ajeno\ntools: Read\n---\n\nAgente de otra persona.\n");

  escribirFichas(s, { "ficha-dos.md": null });
  guardar(s, "se quita ficha-dos");
  const r = correr(s);
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /: ficha-uno\./);
  assert.ok(fs.existsSync(instalado(s, "ficha-uno")));
  assert.ok(!fs.existsSync(instalado(s, "ficha-dos")), "la copia propia del instalador se borra");
  assert.ok(fs.existsSync(ajeno), "el agente ajeno sigue");
  assert.deepStrictEqual(registro(s), ["ficha-uno"]);
});

test("an own agent with the same name as a removed card is not deleted", () => {
  const s = sandbox();
  cerebroNuevo(s, { "mi-agente.md": ficha("mi-agente") });
  fs.mkdirSync(s.agentes, { recursive: true });
  fs.writeFileSync(instalado(s, "mi-agente"), "---\nname: mi-agente\ntools: Read\n---\n\nPropio.\n");
  correr(s, "--aprobar");
  escribirFichas(s, { "mi-agente.md": null });
  guardar(s, "se quita la ficha");
  correr(s);
  assert.ok(fs.existsSync(instalado(s, "mi-agente")));
});

// 5. Cabeceras inseguras
const inseguras = [
  ["Mala_Ficha.md", ficha("mala_ficha"), /se saltó una ficha con un nombre de archivo no permitido\./],
  ["ficha.con.punto.md", ficha("ficha.con.punto"), /se saltó una ficha con un nombre de archivo no permitido\./],
  ["acentuada-ñ.md", ficha("acentuada-ñ"), /se saltó una ficha con un nombre de archivo no permitido\./],
  ["otro-nombre.md", ficha("distinto"), /otro-nombre: no se instala porque su nombre no coincide con el del archivo\./],
  ["campo-raro.md", ficha("campo-raro", { extra: "permissionMode: bypassPermissions\n" }),
    /campo-raro: no se instala porque pide campos no permitidos \(permissionMode\)\./],
  ["con-hooks.md", ficha("con-hooks", { extra: "hooks: x\n" }), /con-hooks: no se instala porque pide campos no permitidos \(hooks\)\./],
  ["herramienta-rara.md", ficha("herramienta-rara", { tools: "Read, Agent" }),
    /herramienta-rara: no se instala porque pide herramientas no permitidas \(Agent\)\./],
  ["mcp-tool.md", ficha("mcp-tool", { tools: "Read, mcp__algo__borrar" }),
    /mcp-tool: no se instala porque pide herramientas no permitidas \(mcp__algo__borrar\)\./],
  ["sin-tools.md", "---\nname: sin-tools\ndescription: x\n---\n\ncuerpo\n", /sin-tools: no se instala porque no limita sus herramientas\./],
  ["sin-cabecera.md", "# sin cabecera\n", /sin-cabecera: no se instala porque no tiene cabecera\./],
  ["sin-cerrar.md", "---\nname: sin-cerrar\ntools: Read\n", /sin-cerrar: no se instala porque cabecera sin cerrar\./],
  ["lista-yaml.md", "---\nname: lista-yaml\ntools: Read\n- Bash\n---\n\ncuerpo\n",
    /lista-yaml: no se instala porque cabecera con un formato que no se reconoce\./],
];

for (const [archivo, texto, aviso] of inseguras) {
  test(`rejects unsafe card ${archivo} even with approval`, () => {
    const s = sandbox();
    cerebroNuevo(s, { [archivo]: texto, "buena.md": ficha("buena") });
    const r = correr(s, "--aprobar");
    assert.strictEqual(r.codigo, 0);
    assert.match(r.contexto, aviso);
    assert.match(r.contexto, /: buena\./, "las fichas buenas se instalan igual");
    const nombres = fs.readdirSync(s.agentes).filter((f) => f.endsWith(".md"));
    assert.deepStrictEqual(nombres, ["buena.md"]);
    assert.deepStrictEqual(Object.keys(JSON.parse(leer(s.aprobados))), ["buena"], "lo inseguro no queda aprobado");
  });
}

test("rejects a card larger than 100000 bytes", () => {
  const s = sandbox();
  cerebroNuevo(s, { "grande.md": ficha("grande", { cuerpo: "x".repeat(100_001) }) });
  const r = correr(s, "--aprobar");
  assert.match(r.contexto, /grande: ficha demasiado grande, no se instala\./);
  assert.ok(!fs.existsSync(instalado(s, "grande")));
});

// 6. Cambios sin guardar
for (const [caso, cambiar] of [
  ["a modified card", (s) => escribirFichas(s, { "ficha-uno.md": ficha("ficha-uno", { cuerpo: "Sin guardar." }) })],
  ["a new untracked card", (s) => escribirFichas(s, { "ficha-nueva.md": ficha("ficha-nueva") })],
  ["a deleted card", (s) => escribirFichas(s, { "ficha-uno.md": null })],
]) {
  test(`with uncommitted changes (${caso}) it keeps the existing copies and touches nothing`, () => {
    const s = sandbox();
    cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno", { cuerpo: "Versión aprobada." }) });
    correr(s, "--aprobar");
    const antes = leer(instalado(s, "ficha-uno"));
    const aprobadosAntes = leer(s.aprobados);
    cambiar(s);

    const r = correr(s, "--aprobar");
    assert.strictEqual(r.codigo, 0);
    assert.match(r.contexto, /: ficha-uno\./);
    assert.match(r.contexto, /el cerebro tiene cambios sin guardar en sus agentes; se usan las copias de la última vez\./);
    assert.strictEqual(leer(instalado(s, "ficha-uno")), antes);
    assert.strictEqual(leer(s.aprobados), aprobadosAntes, "--aprobar no aprueba nada sin guardar");
    assert.ok(!fs.existsSync(instalado(s, "ficha-nueva")));
  });
}

test("uncommitted changes outside .claude/agents do not stop the installation", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });
  fs.writeFileSync(path.join(s.cerebro, "LEEME.md"), "cambio sin guardar\n");
  const r = correr(s, "--aprobar");
  assert.doesNotMatch(r.contexto, /sin guardar/);
  assert.ok(fs.existsSync(instalado(s, "ficha-uno")));
});

test("a brain folder that is not a git repository keeps the existing copies", () => {
  const s = sandbox();
  fs.mkdirSync(path.join(s.cerebro, ".claude", "agents"), { recursive: true });
  fs.writeFileSync(path.join(s.cerebro, ".claude", "agents", "ficha-uno.md"), ficha("ficha-uno"));
  const r = correr(s, "--aprobar");
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /no se pudo revisar el cerebro; se usan las copias de la última vez\./);
  assert.ok(!fs.existsSync(s.agentes), "no crea ni instala nada");
});

// 7. Sin cerebro
test("without a brain folder it exits with code 0 and prints nothing", () => {
  const s = sandbox();
  const r = correr(s);
  assert.strictEqual(r.codigo, 0);
  assert.strictEqual(r.salida, "");
  assert.ok(!fs.existsSync(s.agentes));
});

test("without a brain folder it keeps announcing what was installed before and deletes nothing", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });
  correr(s, "--aprobar");
  fs.rmSync(s.cerebro, { recursive: true, force: true });
  const r = correr(s);
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /: ficha-uno\./);
  assert.ok(fs.existsSync(instalado(s, "ficha-uno")));
});

test("a corrupt approvals file counts as nothing approved and does not break the session", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });
  fs.writeFileSync(s.aprobados, "{esto no es json");
  const r = correr(s);
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /ficha-uno: .*\(no se instala\)/);
});

// 8. Enlaces simbólicos
function enlazar(destinoReal, ruta, t) {
  try {
    fs.symlinkSync(destinoReal, ruta, "file");
    return true;
  } catch (e) {
    t.skip(`este sistema no deja crear enlaces simbólicos (${e.code}); en Windows hace falta el modo de desarrollador`);
    return false;
  }
}

test("a symlink in the agents folder with an installed name counts as own and is neither overwritten nor deleted", (t) => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });
  correr(s, "--aprobar");
  const real = path.join(s.raiz, "agente-real.md");
  const textoReal = "---\nname: ficha-uno\ntools: Read\n---\n\nAgente propio enlazado.\n";
  fs.writeFileSync(real, textoReal);
  fs.rmSync(instalado(s, "ficha-uno"));
  if (!enlazar(real, instalado(s, "ficha-uno"), t)) return;

  const r = correr(s);
  assert.match(r.contexto, /ficha-uno: ya hay un agente propio con ese nombre; no se toca\./);
  assert.strictEqual(leer(real), textoReal, "no escribe a través del enlace");

  escribirFichas(s, { "ficha-uno.md": null });
  guardar(s, "se quita la ficha");
  correr(s);
  assert.ok(fs.lstatSync(instalado(s, "ficha-uno")).isSymbolicLink(), "el enlace no se borra");
  assert.strictEqual(leer(real), textoReal);
});

// Arreglo aprobado por Gregory (2026-11-05): una ficha del cerebro que es un enlace se rechaza con aviso,
// no se instala y --aprobar no la aprueba, apunte fuera o dentro del cerebro (y aunque pase el límite de tamaño).
const destinosDeEnlace = [
  ["outside the brain (and larger than the size limit)", (s) => path.join(s.raiz, "fuera-del-cerebro.md"), "x".repeat(150_000)],
  ["inside the brain", (s) => path.join(s.cerebro, "otra-ficha.md"), ""],
];

for (const [donde, destinoDe, relleno] of destinosDeEnlace) {
  test(`a card in the brain that is a symlink to a file ${donde} is rejected with a warning and not approved`, (t) => {
    const s = sandbox();
    cerebroNuevo(s, { "buena.md": ficha("buena") });
    git(s, ["config", "core.symlinks", "true"]);
    const real = destinoDe(s);
    fs.writeFileSync(real, ficha("enlazada", { cuerpo: "Texto de la ficha enlazada. " + relleno }));
    if (!enlazar(real, path.join(s.cerebro, ".claude", "agents", "enlazada.md"), t)) return;
    guardar(s, "ficha enlazada");

    const r = correr(s, "--aprobar");
    assert.strictEqual(r.codigo, 0);
    assert.match(r.contexto, /Avisos del instalador de agentes de ALOIO: .*enlazada/, "avisa de la ficha enlazada");
    assert.match(r.contexto, /disponibles en esta sesión .*: buena\./, "la ficha buena se instala igual");
    assert.doesNotMatch(r.contexto, /disponibles en esta sesión [^.]*enlazada/, "no se anuncia como disponible");
    assert.ok(!fs.existsSync(instalado(s, "enlazada")), "no se instala");
    assert.deepStrictEqual(registro(s), ["buena"]);
    assert.deepStrictEqual(Object.keys(JSON.parse(leer(s.aprobados))), ["buena"], "--aprobar no la aprueba");
  });
}

// Arreglo aprobado por Gregory (2026-11-05): --aprobar crea la carpeta del archivo de aprobaciones si no existe.
test("approve creates the missing folder of the approvals file, saves the approvals and installs without the half-done warning", () => {
  const s = sandbox();
  s.aprobados = path.join(s.raiz, "no-existe", "todavia", "aprobados.json");
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });

  const r = correr(s, "--aprobar");
  assert.strictEqual(r.codigo, 0);
  assert.doesNotMatch(r.contexto, /falló a medias/);
  assert.match(r.contexto, /disponibles en esta sesión .*: ficha-uno\./);
  assert.ok(JSON.parse(leer(s.aprobados))["ficha-uno"], "la aprobación quedó guardada");
  assert.ok(fs.existsSync(instalado(s, "ficha-uno")));

  const r2 = correr(s);
  assert.doesNotMatch(r2.contexto, /Avisos/, "la sesión siguiente la reconoce como aprobada");
});

// Arreglo aprobado por Gregory (2026-11-05): nunca queda una copia instalada como aprobada si la aprobación no se guardó.
// Se provoca poniendo un archivo donde debería ir la carpeta: ni mkdir ni writeFile pueden guardar ahí (también en Windows).
test("if the approval cannot be saved, no copy stays installed as approved, now or in the next session", () => {
  const s = sandbox();
  const estorbo = path.join(s.raiz, "es-un-archivo");
  fs.writeFileSync(estorbo, "no soy una carpeta");
  s.aprobados = path.join(estorbo, "aprobados.json");
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });

  const r = correr(s, "--aprobar");
  assert.strictEqual(r.codigo, 0, "no rompe la sesión");
  assert.match(r.contexto, /Avisos del instalador de agentes de ALOIO:/, "avisa que algo salió mal");
  assert.doesNotMatch(r.contexto, /disponibles en esta sesión/);
  assert.ok(!fs.existsSync(instalado(s, "ficha-uno")), "no queda la copia sin aprobación guardada");
  const reg = path.join(s.agentes, ".aloio-instalados.json");
  assert.ok(!fs.existsSync(reg) || !JSON.parse(leer(reg)).includes("ficha-uno"), "no queda en el registro");

  const r2 = correr(s);
  assert.doesNotMatch(r2.contexto, /disponibles en esta sesión/);
  assert.doesNotMatch(r2.contexto, /sigue la copia ya aprobada/);
  assert.ok(!fs.existsSync(instalado(s, "ficha-uno")));
});

// ---------------------------------------------------------------------------------------------
// Segunda ronda (ANBU 9 y segundo revisor, 2026-11-05): pruebas escritas antes del arreglo.
// ---------------------------------------------------------------------------------------------

function enlazarCarpeta(destinoReal, ruta, t, tipo = "dir") {
  try {
    fs.symlinkSync(destinoReal, ruta, tipo);
    return true;
  } catch (e) {
    t.skip(`este sistema no deja crear enlaces a carpetas (${e.code}); en Windows hace falta el modo de desarrollador`);
    return false;
  }
}

/** Carpeta de afuera con una ficha «intruso» de cabecera válida. */
function carpetaIntrusa(s) {
  const fuera = path.join(s.raiz, "fuera");
  fs.mkdirSync(path.join(fuera, "agents"), { recursive: true });
  fs.writeFileSync(path.join(fuera, "agents", "intruso.md"), ficha("intruso", { cuerpo: "Texto de fuera del cerebro." }));
  return fuera;
}

/** Revisa que no se leyó nada de la carpeta enlazada y que siguen las copias de la última vez. */
function siguenLasCopiasDeLaUltimaVez(s, r, buenaAntes, aprobadosAntes) {
  assert.strictEqual(r.codigo, 0);
  assert.match(r.contexto, /Avisos del instalador de agentes de ALOIO:/, "avisa");
  assert.match(r.contexto, /disponibles en esta sesión .*: buena\./, "sigue con las copias de la última vez");
  assert.doesNotMatch(r.contexto, /intruso/, "no lee la ficha de afuera");
  assert.ok(!fs.existsSync(instalado(s, "intruso")), "la ficha intrusa no se instala");
  assert.ok(fs.existsSync(instalado(s, "buena")), "la copia de la última vez no se borra");
  assert.strictEqual(leer(instalado(s, "buena")), buenaAntes, "la copia de la última vez sigue igual");
  assert.strictEqual(leer(s.aprobados), aprobadosAntes, "no se aprueba nada nuevo");
}

// 1. `.claude` o `.claude/agents` del cerebro como enlace guardado en git (montaje de ANBU 9)
for (const [cual, enlace, apunta] of [
  [".claude", (s) => path.join(s.cerebro, ".claude"), (fuera) => fuera],
  [".claude/agents", (s) => path.join(s.cerebro, ".claude", "agents"), (fuera) => path.join(fuera, "agents")],
]) {
  for (const conAprobar of [false, true]) {
    test(`a committed symlink at ${cual} in the brain is never read${conAprobar ? " (with --aprobar)" : ""}`, (t) => {
      const s = sandbox();
      cerebroNuevo(s, { "buena.md": ficha("buena") });
      git(s, ["config", "core.symlinks", "true"]);
      correr(s, "--aprobar");
      const buenaAntes = leer(instalado(s, "buena"));
      const aprobadosAntes = leer(s.aprobados);

      const fuera = carpetaIntrusa(s);
      fs.rmSync(enlace(s), { recursive: true, force: true });
      if (!enlazarCarpeta(apunta(fuera), enlace(s), t)) return;
      guardar(s, `${cual} pasa a ser un enlace`);
      assert.match(git(s, ["ls-files", "-s"]), /^120000 /m, "git guardó el enlace como enlace");

      const r = conAprobar ? correr(s, "--aprobar") : correr(s);
      siguenLasCopiasDeLaUltimaVez(s, r, buenaAntes, aprobadosAntes);
    });
  }
}

// 1b. La ruta real de la carpeta de agentes queda fuera de la ruta real del cerebro aunque git no lo vea:
// una unión de Windows (o un enlace en otros sistemas) que git ignora por .git/info/exclude.
for (const conAprobar of [false, true]) {
  test(`an agents folder whose real path is outside the brain is never read${conAprobar ? " (with --aprobar)" : ""}`, (t) => {
    const s = sandbox();
    cerebroNuevo(s, { "buena.md": ficha("buena") });
    correr(s, "--aprobar");
    const buenaAntes = leer(instalado(s, "buena"));
    const aprobadosAntes = leer(s.aprobados);

    git(s, ["rm", "-q", "-r", ".claude/agents"]);
    guardar(s, "el cerebro se queda sin fichas guardadas");
    fs.rmSync(path.join(s.cerebro, ".claude", "agents"), { recursive: true, force: true });
    fs.mkdirSync(path.join(s.cerebro, ".claude"), { recursive: true });
    fs.appendFileSync(path.join(s.cerebro, ".git", "info", "exclude"), "\n.claude/agents\n");
    const fuera = carpetaIntrusa(s);
    const tipo = process.platform === "win32" ? "junction" : "dir";
    if (!enlazarCarpeta(path.join(fuera, "agents"), path.join(s.cerebro, ".claude", "agents"), t, tipo)) return;
    assert.strictEqual(git(s, ["status", "--porcelain"]).trim(), "", "git no ve la unión: el cerebro parece limpio");

    const r = conAprobar ? correr(s, "--aprobar") : correr(s);
    siguenLasCopiasDeLaUltimaVez(s, r, buenaAntes, aprobadosAntes);
  });
}

// 2. Un fallo a mitad de las copias no deja copias fuera del registro.
// Montaje real: «b.md» como carpeta solo provoca el fallo si «b» ya está en el registro (si «b» es nueva,
// el instalador la trata antes como agente propio y no intenta escribir). Por eso: «b» se instaló antes, su
// copia se reemplaza por una carpeta, y llega «a», aprobada y nueva, que se escribe primero (orden alfabético).
test("a failure halfway through the copies leaves no copy outside the registry", () => {
  const s = sandbox();
  cerebroNuevo(s, { "b.md": ficha("b") });
  correr(s, "--aprobar");
  fs.rmSync(instalado(s, "b"));
  fs.mkdirSync(instalado(s, "b")); // ahora no se puede escribir la copia de b
  escribirFichas(s, { "a.md": ficha("a", { cuerpo: "Primera versión de a." }) });
  guardar(s, "llega a");

  const r1 = correr(s, "--aprobar");
  assert.strictEqual(r1.codigo, 0);
  assert.match(r1.contexto, /falló a medias/, "el montaje sí provoca el fallo a mitad");
  if (fs.existsSync(instalado(s, "a"))) {
    assert.ok(registro(s).includes("a"), "si la copia de a quedó escrita, a está en el registro");
  }

  // el destino se arregla; la sesión siguiente trata a «a» como suya
  fs.rmSync(instalado(s, "b"), { recursive: true });
  const r2 = correr(s);
  assert.doesNotMatch(r2.contexto, /a: ya hay un agente propio/, "a nunca pasa a ser «agente propio»");
  assert.match(r2.contexto, /disponibles en esta sesión [^.]*\ba\b/);
  assert.ok(registro(s).includes("a"));

  // si cambia y se aprueba, se actualiza
  escribirFichas(s, { "a.md": ficha("a", { cuerpo: "Segunda versión de a." }) });
  guardar(s, "cambia a");
  correr(s, "--aprobar");
  assert.ok(leer(instalado(s, "a")).includes("Segunda versión de a."), "la copia de a se actualiza");

  // si desaparece del cerebro, se borra
  escribirFichas(s, { "a.md": null });
  guardar(s, "se quita a");
  correr(s);
  assert.ok(!fs.existsSync(instalado(s, "a")), "la copia de a se borra");
});

// 3. Un registro alterado no borra nada fuera de la carpeta de agentes.
for (const nombreRaro of ["../fuera", "..\\fuera", "a/b", "a\\b"]) {
  test(`a tampered registry entry ${JSON.stringify(nombreRaro)} deletes nothing outside the agents folder`, () => {
    const s = sandbox();
    cerebroNuevo(s, { "buena.md": ficha("buena") });
    correr(s, "--aprobar");
    const enElPadre = path.join(s.raiz, "fuera.md");
    fs.writeFileSync(enElPadre, "archivo de la carpeta padre\n");
    const enSubcarpeta = path.join(s.agentes, "a", "b.md");
    fs.mkdirSync(path.dirname(enSubcarpeta), { recursive: true });
    fs.writeFileSync(enSubcarpeta, "archivo de una subcarpeta\n");
    fs.writeFileSync(path.join(s.agentes, ".aloio-instalados.json"), JSON.stringify(["buena", nombreRaro]));

    const r = correr(s);
    assert.strictEqual(r.codigo, 0);
    assert.ok(fs.existsSync(enElPadre), "fuera.md de la carpeta padre sigue ahí");
    assert.ok(fs.existsSync(enSubcarpeta), "a/b.md sigue ahí");
    assert.ok(fs.existsSync(instalado(s, "buena")));
  });
}

// 4. Con --aprobar, las aprobaciones quedan solo con las fichas que existen hoy en el cerebro.
test("approve keeps only approvals of cards that exist in the brain today", () => {
  const s = sandbox();
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno"), "vieja.md": ficha("vieja") });
  correr(s, "--aprobar");
  escribirFichas(s, { "vieja.md": null });
  guardar(s, "se quita vieja");

  const r = correr(s, "--aprobar");
  assert.strictEqual(r.codigo, 0);
  assert.deepStrictEqual(Object.keys(JSON.parse(leer(s.aprobados))), ["ficha-uno"], "la aprobación de vieja desaparece");
});

// 5. La escritura de las aprobaciones no deja archivos temporales sueltos.
// Que sea atómica de verdad (un corte a mitad no deja el archivo roto) no se puede provocar de forma fiable
// en una prueba; aquí solo se comprueba que una corrida normal no deja restos.
test("writing the approvals leaves no stray temporary file in its folder", () => {
  const s = sandbox();
  s.aprobados = path.join(s.raiz, "aprobaciones", "aprobados.json");
  cerebroNuevo(s, { "ficha-uno.md": ficha("ficha-uno") });
  correr(s, "--aprobar");
  escribirFichas(s, { "ficha-uno.md": ficha("ficha-uno", { cuerpo: "Cambio." }) });
  guardar(s, "cambia");
  correr(s, "--aprobar");
  assert.deepStrictEqual(fs.readdirSync(path.dirname(s.aprobados)), ["aprobados.json"]);
});
