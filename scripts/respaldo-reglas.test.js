// Pruebas del respaldo de las reglas personales de Gregory (D-0181; scripts/respaldo-reglas.js).
// Uso (desde la raíz de ByAloio): node --test scripts/*.test.js
// Cada prueba corre el programa como proceso aparte, con ALOIO_CLAUDE_DIR y ALOIO_RESPALDO_DIR apuntando a
// carpetas temporales nuevas (y HOME y USERPROFILE también), así que nunca toca ~/.claude real ni la carpeta
// estudio/metodo-aloio/pc/claude-global/ del cerebro. Al final se comprueba que ambas siguen igual.
// Todas las llaves de estas pruebas son inventadas y se ven falsas a propósito.
const { test, after } = require("node:test");
const assert = require("node:assert");
const { spawnSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const PROGRAMA = path.join(__dirname, "respaldo-reglas.js");
const OCULTO = "<oculto>";
const USUARIO = "<usuario>";
const AL_DIA = "Reglas personales: respaldo al día";
const actualizado = (...nombres) => `Reglas personales: se actualizó el respaldo (${nombres.join(", ")})`;

// Fotografía de lo real: ~/.claude (CLAUDE.md y settings.json) y el destino por omisión del cerebro.
const reales = [
  path.join(os.homedir(), ".claude", "CLAUDE.md"),
  path.join(os.homedir(), ".claude", "settings.json"),
  path.join(__dirname, "..", "estudio", "metodo-aloio", "pc", "claude-global"),
];
const fotoReal = (p) => {
  if (!fs.existsSync(p)) return "no existe";
  const st = fs.statSync(p);
  if (st.isDirectory()) return `dir:${fotoCarpeta(p)}`;
  return `${st.mtimeMs}:${fs.readFileSync(p).toString("base64")}`;
};
// Lista recursiva de una carpeta: ruta relativa, fecha de cambio y contenido.
function fotoCarpeta(dir) {
  const salida = [];
  const recorrer = (d) => {
    for (const nombre of fs.readdirSync(d).sort()) {
      const p = path.join(d, nombre);
      const st = fs.lstatSync(p);
      const rel = path.relative(dir, p);
      if (st.isDirectory()) {
        salida.push(`${rel}/`);
        recorrer(p);
      } else {
        salida.push(`${rel}:${st.mtimeMs}:${fs.readFileSync(p).toString("base64")}`);
      }
    }
  };
  recorrer(dir);
  return salida.join("|");
}
const fotoRealAntes = reales.map(fotoReal);

const temporales = [];
after(() => {
  for (const d of temporales) fs.rmSync(d, { recursive: true, force: true });
  assert.deepStrictEqual(reales.map(fotoReal), fotoRealAntes, "~/.claude real o el respaldo real del cerebro cambiaron");
});

// Caja de arena: origen (como ~/.claude), destino dentro de una carpeta padre propia, y una casa falsa.
function sandbox() {
  const raiz = fs.mkdtempSync(path.join(os.tmpdir(), "aloio-respaldo-"));
  temporales.push(raiz);
  const s = {
    raiz,
    origen: path.join(raiz, "claude"),
    padre: path.join(raiz, "cerebro"),
    destino: path.join(raiz, "cerebro", "claude-global"),
    casa: path.join(raiz, "casa"),
  };
  fs.mkdirSync(s.origen);
  fs.mkdirSync(s.padre);
  fs.mkdirSync(s.casa);
  return s;
}

function correr(s) {
  const r = spawnSync(process.execPath, [PROGRAMA], {
    encoding: "utf8",
    env: {
      ...process.env,
      ALOIO_CLAUDE_DIR: s.origen,
      ALOIO_RESPALDO_DIR: s.destino,
      HOME: s.casa,
      USERPROFILE: s.casa,
    },
  });
  return { codigo: r.status, salida: (r.stdout || "").trim(), error: (r.stderr || "").trim(), todo: `${r.stdout}\n${r.stderr}` };
}

const leer = (p) => fs.readFileSync(p, "utf8");
const escribirOrigen = (s, nombre, contenido) => fs.writeFileSync(path.join(s.origen, nombre), contenido);
const enDestino = (s, nombre) => path.join(s.destino, nombre);
const settingsDestino = (s) => JSON.parse(leer(enDestino(s, "settings.json")));

// Reglas con tildes, eñes y saltos de línea de Windows: la copia debe ser idéntica byte a byte.
const CLAUDE_MD = "# Reglas globales de Gregory\r\n\r\n- Hablar siempre en español, tuteando («tú»).\r\n- Año, niño, acción.\n";
const SETTINGS_SIMPLE = { model: "opus", permissions: { allow: ["Bash(npm test)"] } };

function origenCompleto(s, settings = SETTINGS_SIMPLE) {
  escribirOrigen(s, "CLAUDE.md", CLAUDE_MD);
  escribirOrigen(s, "settings.json", JSON.stringify(settings, null, 2));
}

// Fecha antigua fija, para notar si el programa reescribe un archivo.
const FECHA_VIEJA = new Date("2026-01-15T10:00:00Z");
function envejecer(p) {
  fs.utimesSync(p, FECHA_VIEJA, FECHA_VIEJA);
  return fs.statSync(p).mtimeMs;
}

// ---------- 1. CLAUDE.md ----------

test("copies CLAUDE.md byte for byte when the backup is missing, creating the destination folder", () => {
  const s = sandbox();
  origenCompleto(s);
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.ok(fs.readFileSync(enDestino(s, "CLAUDE.md")).equals(Buffer.from(CLAUDE_MD, "utf8")), "la copia no es idéntica");
});

test("overwrites the CLAUDE.md backup when the source changed, and names only CLAUDE.md", () => {
  const s = sandbox();
  origenCompleto(s);
  correr(s);
  const nuevo = `${CLAUDE_MD}- (11-05) Respaldar las reglas personales.\r\n`;
  escribirOrigen(s, "CLAUDE.md", nuevo);
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.ok(fs.readFileSync(enDestino(s, "CLAUDE.md")).equals(Buffer.from(nuevo, "utf8")));
  assert.strictEqual(r.salida, actualizado("CLAUDE.md"));
});

test("does not rewrite CLAUDE.md when the backup is identical (modification time stays)", () => {
  const s = sandbox();
  origenCompleto(s);
  correr(s);
  const antes = envejecer(enDestino(s, "CLAUDE.md"));
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.strictEqual(fs.statSync(enDestino(s, "CLAUDE.md")).mtimeMs, antes, "CLAUDE.md se reescribió sin cambios");
});

test("treats a backup that differs only in line endings as different (byte comparison)", () => {
  const s = sandbox();
  origenCompleto(s);
  correr(s);
  fs.writeFileSync(enDestino(s, "CLAUDE.md"), CLAUDE_MD.replace(/\r\n/g, "\n"));
  const r = correr(s);
  assert.ok(fs.readFileSync(enDestino(s, "CLAUDE.md")).equals(Buffer.from(CLAUDE_MD, "utf8")));
  assert.strictEqual(r.salida, actualizado("CLAUDE.md"));
});

// ---------- 2. settings.json limpio ----------

test("replaces Windows user paths with <usuario>, with forward slashes and escaped backslashes, any user name", () => {
  const s = sandbox();
  const settings = {
    hooks: {
      SessionStart: [{ hooks: [{ type: "command", command: "node C:/Users/fulano/.claude/hooks/x.mjs" }] }],
      Stop: [{ hooks: [{ type: "command", command: "node C:\\Users\\maria.lopez\\.claude\\hooks\\y.mjs" }] }],
    },
    permissions: { allow: ["Read(C:/Users/Otro_Nombre/Documents/**)"] },
  };
  origenCompleto(s, settings);
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  const texto = leer(enDestino(s, "settings.json"));
  for (const nombre of ["fulano", "maria.lopez", "Otro_Nombre", "Users"]) {
    assert.ok(!texto.includes(nombre), `quedó «${nombre}» en el respaldo`);
  }
  const limpio = JSON.parse(texto);
  assert.match(limpio.hooks.SessionStart[0].hooks[0].command, /^node <usuario>\/?\.claude\/hooks\/x\.mjs$/);
  assert.match(limpio.hooks.Stop[0].hooks[0].command, /^node <usuario>\\?\.claude\\hooks\\y\.mjs$/);
  assert.match(limpio.permissions.allow[0], /^Read\(<usuario>\/?Documents\/\*\*\)$/);
});

test("hides env values whose name looks secret (KEY, TOKEN, SECRET, PASS, AUTH, CRED, any case) and keeps the rest", () => {
  const s = sandbox();
  const env = {
    NVIDIA_API_KEY: "valor-corto-1",
    GH_TOKEN: "valor-corto-2",
    my_secret: "valor-corto-3",
    DB_PASSWORD: "valor-corto-4",
    ANTHROPIC_AUTH_HEADER: "valor-corto-5",
    awsCredentials: "valor-corto-6",
    apiKey: "valor-corto-7",
    DO_NOT_TRACK: "1",
    DISABLE_TELEMETRY: "1",
    EDITOR: "code",
  };
  origenCompleto(s, { env });
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.deepStrictEqual(settingsDestino(s).env, {
    NVIDIA_API_KEY: OCULTO,
    GH_TOKEN: OCULTO,
    my_secret: OCULTO,
    DB_PASSWORD: OCULTO,
    ANTHROPIC_AUTH_HEADER: OCULTO,
    awsCredentials: OCULTO,
    apiKey: OCULTO,
    DO_NOT_TRACK: "1",
    DISABLE_TELEMETRY: "1",
    EDITOR: "code",
  });
});

test("hides any text value anywhere that looks like a key, and keeps ordinary text, numbers and booleans", () => {
  const s = sandbox();
  const alnum32 = "FALSA0000FALSA0000FALSA0000FALSA"; // justo 32 letras y cifras
  const alnum31 = alnum32.slice(0, 31); // un carácter menos: no cuenta como llave
  assert.strictEqual(alnum32.length, 32);
  const settings = {
    env: { NORMAL: "sk-falsa-de-prueba-0000" },
    apiKeyHelper: "ghp_FALSA0000000000000000000000000000",
    mcpServers: {
      uno: { headers: { "X-Algo": "github_pat_FALSA_0000_PRUEBA" } },
      dos: { args: ["--llave", "nvapi-FALSA-0000-PRUEBA", alnum32, alnum31] },
    },
    texto: "una frase normal con espacios que es bastante larga para nada",
    orden: "Bash(npm test)",
    numero: 42,
    activo: true,
    nada: null,
  };
  origenCompleto(s, settings);
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  const limpio = settingsDestino(s);
  assert.strictEqual(limpio.env.NORMAL, OCULTO);
  assert.strictEqual(limpio.apiKeyHelper, OCULTO);
  assert.strictEqual(limpio.mcpServers.uno.headers["X-Algo"], OCULTO);
  assert.deepStrictEqual(limpio.mcpServers.dos.args, ["--llave", OCULTO, OCULTO, alnum31]);
  assert.strictEqual(limpio.texto, settings.texto);
  assert.strictEqual(limpio.orden, settings.orden);
  assert.strictEqual(limpio.numero, 42);
  assert.strictEqual(limpio.activo, true);
  assert.strictEqual(limpio.nada, null);
});

test("writes valid JSON with two-space indentation, original key order and a final newline", () => {
  const s = sandbox();
  const settings = { zeta: 1, alfa: { b: [1, 2], a: "texto" }, model: "opus" };
  // El origen viene con otra sangría y sin salto final: el respaldo se normaliza.
  escribirOrigen(s, "CLAUDE.md", CLAUDE_MD);
  escribirOrigen(s, "settings.json", JSON.stringify(settings, null, 4));
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.strictEqual(leer(enDestino(s, "settings.json")), `${JSON.stringify(settings, null, 2)}\n`);
});

test("does not write settings.json and warns when the source is not valid JSON; an older backup stays intact", () => {
  const s = sandbox();
  origenCompleto(s);
  correr(s);
  const previo = fs.readFileSync(enDestino(s, "settings.json"));
  const fecha = envejecer(enDestino(s, "settings.json"));
  escribirOrigen(s, "settings.json", '{ "model": "opus", ');
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.ok(fs.readFileSync(enDestino(s, "settings.json")).equals(previo), "el respaldo anterior cambió");
  assert.strictEqual(fs.statSync(enDestino(s, "settings.json")).mtimeMs, fecha);
  assert.match(r.todo, /settings\.json/, "no avisó del settings.json dañado");
  assert.ok(!r.salida.includes(AL_DIA), "dijo «al día» con el origen dañado");
});

test("does not create settings.json in the backup when the very first source is not valid JSON", () => {
  const s = sandbox();
  escribirOrigen(s, "CLAUDE.md", CLAUDE_MD);
  escribirOrigen(s, "settings.json", "esto no es JSON");
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.ok(!fs.existsSync(enDestino(s, "settings.json")));
  assert.match(r.todo, /settings\.json/);
});

test("does not rewrite settings.json when the cleaned result is the same (modification time stays)", () => {
  const s = sandbox();
  origenCompleto(s, { env: { NVIDIA_API_KEY: "nvapi-FALSA-0000" }, model: "opus" });
  correr(s);
  const fecha = envejecer(enDestino(s, "settings.json"));
  const r = correr(s);
  assert.strictEqual(fs.statSync(enDestino(s, "settings.json")).mtimeMs, fecha, "settings.json se reescribió sin cambios");
  assert.strictEqual(r.salida, AL_DIA);
});

// ---------- 3. Origen incompleto ----------

for (const falta of ["CLAUDE.md", "settings.json"]) {
  test(`keeps the existing backup and warns when ${falta} is missing at the source`, () => {
    const s = sandbox();
    origenCompleto(s);
    correr(s);
    const previo = fs.readFileSync(enDestino(s, falta));
    fs.rmSync(path.join(s.origen, falta));
    const r = correr(s);
    assert.strictEqual(r.codigo, 0, r.todo);
    assert.ok(fs.existsSync(enDestino(s, falta)), `se borró la copia de ${falta}`);
    assert.ok(fs.readFileSync(enDestino(s, falta)).equals(previo));
    assert.ok(r.todo.includes(falta), `no avisó que falta ${falta}`);
  });
}

test("exits with code 0 and warns when the whole source folder does not exist", () => {
  const s = sandbox();
  fs.rmSync(s.origen, { recursive: true });
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.ok(r.todo.includes("CLAUDE.md") && r.todo.includes("settings.json"), "no avisó de lo que falta");
});

// ---------- 4. Mensaje y código de salida ----------

test("first run says both files were updated, in one line, exit code 0", () => {
  const s = sandbox();
  origenCompleto(s);
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.strictEqual(r.salida, actualizado("CLAUDE.md", "settings.json"));
});

test("second run with no changes says the backup is up to date", () => {
  const s = sandbox();
  origenCompleto(s);
  correr(s);
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  assert.strictEqual(r.salida, AL_DIA);
});

test("names only settings.json when only settings.json changed", () => {
  const s = sandbox();
  origenCompleto(s);
  correr(s);
  escribirOrigen(s, "settings.json", JSON.stringify({ ...SETTINGS_SIMPLE, model: "sonnet" }, null, 2));
  const r = correr(s);
  assert.strictEqual(r.salida, actualizado("settings.json"));
  assert.strictEqual(settingsDestino(s).model, "sonnet");
});

// ---------- 5. Nunca escribe fuera del destino ----------

test("writes nothing in the source folder nor in the parent of the destination", () => {
  const s = sandbox();
  origenCompleto(s);
  fs.writeFileSync(path.join(s.padre, "otro.md"), "no tocar\n");
  const origenAntes = fotoCarpeta(s.origen);
  const casaAntes = fotoCarpeta(s.casa);
  correr(s);
  escribirOrigen(s, "settings.json", "dañado"); // también por el camino del aviso
  const origenMedio = fotoCarpeta(s.origen);
  correr(s);
  assert.notStrictEqual(origenAntes, origenMedio); // control: la foto sí nota cambios
  assert.strictEqual(fotoCarpeta(s.origen), origenMedio, "el programa escribió en el origen");
  assert.strictEqual(fotoCarpeta(s.casa), casaAntes, "el programa escribió en la casa del usuario");
  const enPadre = fs.readdirSync(s.padre).sort();
  assert.deepStrictEqual(enPadre, ["claude-global", "otro.md"], "apareció algo nuevo junto al destino");
  assert.strictEqual(leer(path.join(s.padre, "otro.md")), "no tocar\n");
  assert.deepStrictEqual(fs.readdirSync(s.destino).sort(), ["CLAUDE.md", "settings.json"]);
});

// ---------- 6. El respaldo nunca lleva la ruta real ni secretos ----------

test("the backup of the example settings has no real user path and no secret value", () => {
  const s = sandbox();
  const llave = "nvapi-abc123FALSAdePRUEBA000000000000";
  const settings = {
    env: { NVIDIA_API_KEY: llave, DO_NOT_TRACK: "1" },
    hooks: {
      SessionStart: [{ hooks: [{ type: "command", command: "node C:/Users/fulano/.claude/hooks/x.mjs" }] }],
      PreToolUse: [{ matcher: "Bash", hooks: [{ type: "command", command: "node C:\\Users\\fulano\\.claude\\hooks\\x.mjs" }] }],
    },
  };
  origenCompleto(s, settings);
  const r = correr(s);
  assert.strictEqual(r.codigo, 0, r.todo);
  for (const nombre of fs.readdirSync(s.destino)) {
    const texto = leer(path.join(s.destino, nombre));
    for (const prohibido of ["fulano", "nvapi-", "abc123FALSA", llave]) {
      assert.ok(!texto.includes(prohibido), `${nombre} contiene «${prohibido}»`);
    }
  }
  const limpio = settingsDestino(s);
  assert.deepStrictEqual(limpio.env, { NVIDIA_API_KEY: OCULTO, DO_NOT_TRACK: "1" });
  assert.ok(limpio.hooks.SessionStart[0].hooks[0].command.includes(USUARIO));
  assert.ok(limpio.hooks.PreToolUse[0].hooks[0].command.includes(USUARIO));
  // Lo que el programa muestra en pantalla tampoco lleva la llave.
  assert.ok(!r.todo.includes(llave), "la salida del programa muestra la llave");
});
