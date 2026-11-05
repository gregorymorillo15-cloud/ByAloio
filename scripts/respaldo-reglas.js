// Respaldo de las reglas personales de Gregory en el cerebro (D-0181). Lo llama el arranque del cerebro.
// Copia ~/.claude/CLAUDE.md tal cual y ~/.claude/settings.json limpio (sin la ruta del usuario de Windows,
// sin valores secretos) a estudio/metodo-aloio/pc/claude-global/. Solo escribe si algo cambió.
// Nunca rompe el arranque: siempre sale con código 0 y dice en una línea qué hizo.
const fs = require("fs");
const os = require("os");
const path = require("path");

const origen = process.env.ALOIO_CLAUDE_DIR || path.join(os.homedir(), ".claude"); // variables solo para probarlo
const destino =
  process.env.ALOIO_RESPALDO_DIR || path.join(__dirname, "..", "estudio", "metodo-aloio", "pc", "claude-global");

const OCULTO = "<oculto>";
const USUARIO = "<usuario>";
const RUTA_USUARIO = /[A-Za-z]:[\\/]+Users[\\/]+[^\\/"\s)]+/gi;
const NOMBRE_SECRETO = /KEY|TOKEN|SECRET|PASS|AUTH|CRED/i;
const PREFIJO_LLAVE = /(?<![A-Za-z0-9])(?:sk-|ghp_|github_pat_|nvapi-)[A-Za-z0-9_-]*/g;
const LLAVE_LARGA = /(?<![A-Za-z0-9])[A-Za-z0-9]{32,}(?![A-Za-z0-9])/g;

const cambiados = [];
const avisos = [];

function limpiarTexto(texto) {
  return texto.replace(RUTA_USUARIO, USUARIO).replace(PREFIJO_LLAVE, OCULTO).replace(LLAVE_LARGA, OCULTO);
}

function limpiar(valor, enEnv = false) {
  if (typeof valor === "string") return limpiarTexto(valor);
  if (Array.isArray(valor)) return valor.map((v) => limpiar(v));
  if (valor && typeof valor === "object") {
    const fuera = {};
    for (const [clave, v] of Object.entries(valor)) {
      fuera[clave] = enEnv && NOMBRE_SECRETO.test(clave) ? OCULTO : limpiar(v, clave === "env");
    }
    return fuera;
  }
  return valor;
}

function escribirSiCambia(nombre, contenido) {
  const ruta = path.join(destino, nombre);
  if (fs.existsSync(ruta) && Buffer.compare(fs.readFileSync(ruta), contenido) === 0) return;
  fs.mkdirSync(destino, { recursive: true });
  fs.writeFileSync(ruta, contenido);
  cambiados.push(nombre);
}

try {
  const claude = path.join(origen, "CLAUDE.md");
  if (fs.existsSync(claude)) escribirSiCambia("CLAUDE.md", fs.readFileSync(claude));
  else avisos.push("no se encontró CLAUDE.md en la configuración de Claude; se conserva la copia anterior.");

  const ajustes = path.join(origen, "settings.json");
  if (!fs.existsSync(ajustes)) {
    avisos.push("no se encontró settings.json en la configuración de Claude; se conserva la copia anterior.");
  } else {
    let datos;
    try {
      datos = JSON.parse(fs.readFileSync(ajustes, "utf8"));
    } catch {
      avisos.push("settings.json no se pudo leer (no es JSON válido); no se respaldó.");
    }
    if (datos !== undefined) escribirSiCambia("settings.json", Buffer.from(JSON.stringify(limpiar(datos), null, 2) + "\n"));
  }
} catch {
  avisos.push("el respaldo de las reglas personales falló; se revisa en la próxima sesión.");
}

if (cambiados.length) console.log(`Reglas personales: se actualizó el respaldo (${cambiados.join(", ")})`);
else if (!avisos.length) console.log("Reglas personales: respaldo al día");
for (const aviso of avisos) console.log(`AVISO: ${aviso}`);
process.exit(0);
