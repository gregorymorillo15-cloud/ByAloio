// Comprueba que al acortar ESTADO.md no se perdió ninguna línea (D-0192 (WEB), punto 1.3).
// Uso (desde la raíz del proyecto):
//   node scripts/comprobar-estado.js [--viejo <archivo>] [--nuevo <archivo>] [--detalle <archivo>] [--correcciones <archivo>]
// Por omisión: viejo = `git show HEAD:docs/bitacora/ESTADO.md`, nuevo = docs/bitacora/ESTADO.md,
// detalle = docs/bitacora/estado-detalle.md, correcciones = ninguno (el diario de la sesión, si se corrigió algo).
// Cada línea vieja con texto debe estar en el ESTADO nuevo, en el detalle o dentro de una línea de correcciones.
// Sale con 0 si no se perdió nada, 1 si se perdió algo y 2 si falta un archivo indicado.
const fs = require("fs");
const { execFileSync } = require("child_process");

const SEPARADOR = /^[-*=_|:\s]+$/;
const MARCADOR = /^(?:[-*+]|\d+\.)\s+/;

function normalizar(linea) {
  const t = String(linea).replace(/\r$/, "").replace(/[ \t]+/g, " ").trim();
  if (t === "" || SEPARADOR.test(t)) return "";
  return t.replace(MARCADOR, "").trim();
}

const lineas = (texto) => String(texto || "").split(/\r?\n/).map(normalizar).filter((l) => l !== "");

function comprobar({ viejo, nuevo, detalle, correcciones }) {
  const enNuevo = new Set(lineas(nuevo));
  const enDet = new Set(lineas(detalle));
  const corr = lineas(correcciones);
  const r = { total: 0, enEstado: 0, enDetalle: 0, corregidas: 0, perdidas: [] };
  for (const l of lineas(viejo)) {
    r.total++;
    if (enNuevo.has(l)) r.enEstado++;
    else if (enDet.has(l)) r.enDetalle++;
    else if (corr.some((c) => c.includes(l))) r.corregidas++;
    else r.perdidas.push(l);
  }
  return r;
}

const resumen = (r) =>
  `${r.total} líneas: ${r.enEstado} en ESTADO, ${r.enDetalle} en el detalle, ${r.corregidas} corregidas, ${r.perdidas.length} perdidas`;

function leer(ruta) {
  if (!fs.existsSync(ruta)) {
    console.error(`El archivo ${ruta} no existe.`);
    process.exit(2);
  }
  return fs.readFileSync(ruta, "utf8");
}

function consola(args) {
  const op = {};
  for (let i = 0; i < args.length; i += 2) {
    const clave = args[i].replace(/^--/, "");
    if (!["viejo", "nuevo", "detalle", "correcciones"].includes(clave) || args[i + 1] === undefined) {
      console.error(`Opción no reconocida o sin archivo: ${args[i]}`);
      process.exit(2);
    }
    op[clave] = args[i + 1];
  }
  const viejo = op.viejo
    ? leer(op.viejo)
    : execFileSync("git", ["show", "HEAD:docs/bitacora/ESTADO.md"], { encoding: "utf8" });
  const r = comprobar({
    viejo,
    nuevo: leer(op.nuevo || "docs/bitacora/ESTADO.md"),
    detalle: leer(op.detalle || "docs/bitacora/estado-detalle.md"),
    correcciones: op.correcciones ? leer(op.correcciones) : "",
  });
  console.log(resumen(r));
  for (const p of r.perdidas) console.log(`PERDIDA: ${p}`);
  process.exit(r.perdidas.length ? 1 : 0);
}

module.exports = { normalizar, comprobar, resumen };
if (require.main === module) consola(process.argv.slice(2));
