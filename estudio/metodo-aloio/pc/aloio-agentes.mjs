// Método ALOIO (D-0031): al abrir cualquier sesión, instala en Claude Code los agentes ya construidos en el cerebro.
// Copia ~/.aloio/cerebro/.claude/agents/*.md a ~/.claude/agents/ con un aviso de dónde están sus fichas y skills.
// Revisado por ANBU 9: solo instala fichas con cabecera segura, nunca pisa ni borra agentes propios de Gregory
// (lleva un registro de lo que instaló) y, si el cerebro tiene cambios sin guardar, sigue con las copias que ya hay.
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, lstatSync, mkdirSync, readdirSync, readFileSync, realpathSync, renameSync, unlinkSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join, sep } from "node:path";

const cerebro = process.env.ALOIO_CEREBRO || join(homedir(), ".aloio", "cerebro"); // variables solo para probarlo
const destino = process.env.ALOIO_AGENTES || join(homedir(), ".claude", "agents");
const origen = join(cerebro, ".claude", "agents");
const registro = join(destino, ".aloio-instalados.json");
const MARCA = "<!-- aloio-agentes: copia automática del cerebro; no editar aquí -->";
const CAMPOS = new Set(["name", "description", "tools", "model"]);
const HERRAMIENTAS = new Set(["Read", "Grep", "Glob", "Bash", "Write", "Edit", "WebFetch", "WebSearch"]);
const NOMBRE = /^[a-z0-9-]{1,64}$/;
// huella de cada ficha que Gregory aprobó (fuera del cerebro: lo que llegue por git no se aprueba solo)
const aprobadosRuta = process.env.ALOIO_APROBADOS || join(homedir(), ".aloio", "agentes-aprobados.json");
const aprobar = process.argv.includes("--aprobar"); // solo con el «sí» de Gregory: aprueba las fichas actuales
const avisos = [];
let aprobados = {};
try {
  aprobados = JSON.parse(readFileSync(aprobadosRuta, "utf8"));
} catch {
  /* aún no hay ninguna aprobada */
}

function salir(instalados) {
  const partes = [];
  if (instalados.length) {
    partes.push(`Agentes de ALOIO disponibles en esta sesión (instalados desde el cerebro): ${instalados.join(", ")}. ` +
      "Úsalos con la herramienta Agent (subagent_type con su nombre) para las tareas de su ficha (D-0136).");
  }
  if (avisos.length) partes.push(`Avisos del instalador de agentes de ALOIO: ${avisos.join(" ")}`);
  if (partes.length) {
    process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: "SessionStart", additionalContext: partes.join(" ") } }));
  }
  process.exit(0);
}

/** Escribe y renombra: un corte nunca deja el archivo a medias (segundo revisor, 2026-11-05). */
function guardar(ruta, datos) {
  writeFileSync(ruta + ".tmp", JSON.stringify(datos, null, 1));
  renameSync(ruta + ".tmp", ruta);
}

function git(args) {
  return execFileSync("git", ["-C", cerebro, ...args], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"], timeout: 8000 }).trim();
}

/** Cabecera segura: solo campos permitidos, `tools` obligatorio y dentro de la lista, `name` igual al archivo. */
function cabeceraSegura(texto, nombre) {
  if (!texto.startsWith("---")) return "no tiene cabecera";
  const fin = texto.indexOf("\n---", 3);
  if (fin < 0) return "cabecera sin cerrar";
  const campos = {};
  for (const ln of texto.slice(3, fin).split("\n")) {
    const m = ln.match(/^([A-Za-z][\w-]*):\s*(.*)$/);
    if (m) campos[m[1]] = m[2].trim();
    else if (/^\S/.test(ln)) return "cabecera con un formato que no se reconoce";
  }
  const raros = Object.keys(campos).filter((c) => !CAMPOS.has(c));
  if (raros.length) return `pide campos no permitidos (${raros.join(", ")})`;
  if (campos.name !== nombre) return "su nombre no coincide con el del archivo";
  if (!campos.tools) return "no limita sus herramientas";
  const fuera = campos.tools.split(",").map((t) => t.trim()).filter((t) => !HERRAMIENTAS.has(t));
  if (fuera.length) return `pide herramientas no permitidas (${fuera.join(", ")})`;
  return null;
}

let instaladosAntes = [];
try {
  // solo nombres válidos: un registro alterado («../fuera») nunca lleva a borrar fuera de la carpeta (ANBU 4, 2026-11-05)
  instaladosAntes = JSON.parse(readFileSync(registro, "utf8")).filter((n) => typeof n === "string" && NOMBRE.test(n));
} catch {
  // sin registro (primera vez con esta versión): son suyas solo las copias con la marca justo tras la cabecera
  if (existsSync(destino)) {
    for (const f of readdirSync(destino).filter((x) => x.endsWith(".md"))) {
      const t = readFileSync(join(destino, f), "utf8");
      const fin = t.startsWith("---") ? t.indexOf("\n---", 3) : -1;
      if (fin >= 0 && t.slice(t.indexOf("\n", fin + 1) + 1).replace(/^\n/, "").startsWith(MARCA)) {
        instaladosAntes.push(f.slice(0, -3).toLowerCase());
      }
    }
  }
}

if (!existsSync(origen)) salir(instaladosAntes);

// la carpeta de agentes tiene que estar de verdad dentro del cerebro: un enlace guardado en git deja `git status`
// limpio y llevaría a leer (y a aprobar a ciegas) fichas de otra carpeta (ANBU 9, 2026-11-05)
try {
  const enlace = [join(cerebro, ".claude"), origen].some((ruta) => lstatSync(ruta).isSymbolicLink());
  if (enlace || !realpathSync.native(origen).startsWith(realpathSync.native(cerebro) + sep)) {
    avisos.push("la carpeta de agentes del cerebro es un enlace o queda fuera del cerebro; se usan las copias de la última vez.");
    salir(instaladosAntes);
  }
} catch {
  avisos.push("no se pudo revisar la carpeta de agentes del cerebro; se usan las copias de la última vez.");
  salir(instaladosAntes);
}

// sin red: el cerebro lo trae al día scripts/cerebro.sh de cada proyecto (D-0079), con la rama que fija el cerebro.
// Solo se instala desde una copia limpia; con cambios sin guardar en sus agentes se quedan las copias ya instaladas.
try {
  if (git(["status", "--porcelain", "--", ".claude/agents"])) {
    avisos.push("el cerebro tiene cambios sin guardar en sus agentes; se usan las copias de la última vez.");
    salir(instaladosAntes);
  }
} catch {
  avisos.push("no se pudo revisar el cerebro; se usan las copias de la última vez.");
  salir(instaladosAntes);
}

try {
  mkdirSync(destino, { recursive: true });
  const previos = new Set(instaladosAntes.map((n) => n.toLowerCase()));
  const instalados = [];
  if (aprobar) aprobados = {}; // con --aprobar quedan aprobadas solo las fichas que hoy están en el cerebro
  const escrituras = []; // [destino, contenido]: se escriben solo después de guardar la aprobación
  for (const archivo of readdirSync(origen).filter((f) => f.endsWith(".md"))) {
    const nombre = archivo.slice(0, -3).toLowerCase();
    if (!NOMBRE.test(nombre)) {
      avisos.push("se saltó una ficha con un nombre de archivo no permitido.");
      continue;
    }
    const ruta = join(origen, archivo);
    const info = lstatSync(ruta);
    if (!info.isFile()) {
      // un enlace llevaría a leer (y a aprobar) un texto que no está en el cerebro (ANBU 4, 2026-11-05)
      avisos.push(`${nombre}: la ficha es un enlace o no es un archivo normal; no se instala.`);
      continue;
    }
    if (info.size > 100_000) {
      avisos.push(`${nombre}: ficha demasiado grande, no se instala.`);
      continue;
    }
    const texto = readFileSync(ruta, "utf8").replace(/\r\n/g, "\n"); // fichas guardadas con finales de Windows
    const problema = cabeceraSegura(texto, nombre);
    if (problema) {
      avisos.push(`${nombre}: no se instala porque ${problema}.`);
      continue;
    }
    const dst = join(destino, `${nombre}.md`);
    if (existsSync(dst) && (lstatSync(dst).isSymbolicLink() || !previos.has(nombre))) {
      avisos.push(`${nombre}: ya hay un agente propio con ese nombre; no se toca.`);
      continue;
    }
    const huella = createHash("sha256").update(texto).digest("hex");
    if (aprobar) aprobados[nombre] = huella;
    if (aprobados[nombre] !== huella) {
      avisos.push(`${nombre}: hay una versión nueva o sin aprobar en el cerebro; espera el «sí» de Gregory` +
        (previos.has(nombre) ? " (sigue la copia ya aprobada)." : " (no se instala)."));
      if (previos.has(nombre)) instalados.push(nombre); // la copia aprobada se queda y no se borra
      continue;
    }
    const corte = texto.indexOf("\n", texto.indexOf("\n---", 3) + 1) + 1;
    const aviso = `${MARCA}
> **Instalado desde el cerebro de ALOIO** (\`${cerebro.replaceAll("\\", "/")}\`). Las rutas que nombra esta ficha (\`gedo-mazo/\`,
> \`estudio/\`, \`central/\`, \`docs/\`, \`scripts/\`) están dentro de esa carpeta: léelas desde ahí. En cada proyecto mandan su
> \`CLAUDE.md\` y sus reglas: donde la ficha diga \`central/CLAUDE.md\`, lee el \`CLAUDE.md\` del proyecto en el que trabajas.
`;
    escrituras.push([dst, texto.slice(0, corte) + "\n" + aviso + texto.slice(corte)]);
    instalados.push(nombre);
  }
  // la aprobación se guarda antes de instalar: si no se puede guardar, no se instala nada (ANBU 4, 2026-11-05)
  if (aprobar) {
    mkdirSync(dirname(aprobadosRuta), { recursive: true });
    guardar(aprobadosRuta, aprobados);
  }
  // el registro se guarda antes de las copias: si una falla a mitad, las ya escritas siguen siendo suyas
  guardar(registro, [...new Set([...previos, ...instalados])]);
  for (const [dst, contenido] of escrituras) writeFileSync(dst, contenido);
  // borra solo lo que este programa instaló antes y ya no está en el cerebro
  for (const nombre of previos) {
    const dst = join(destino, `${nombre}.md`);
    if (!instalados.includes(nombre) && existsSync(dst) && !lstatSync(dst).isSymbolicLink()) unlinkSync(dst);
  }
  guardar(registro, instalados);
  salir(instalados);
} catch {
  avisos.push("la instalación de agentes falló a medias; revisar en la próxima sesión.");
  salir(instaladosAntes);
}
