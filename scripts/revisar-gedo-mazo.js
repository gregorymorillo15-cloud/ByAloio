// Revisión automática de Gedo Mazo: la aduana comprobada por código (D-0094, D-0096).
// Uso (desde la raíz de ByAloio): node scripts/revisar-gedo-mazo.js
// Para cada skill de gedo-mazo/skills/<departamento>/<skill>/SKILL.md comprueba que tenga encabezado con
// name, description, origen, licencia, fuentes, limites y escaneo, cada valor entre comillas (E-0011);
// que se llame departamento:skill como su carpeta; que exista su informe de escaneo; y que esté una sola vez
// en la tabla «Skills que ya entraron» de CATALOGO.md. Si algo falla, lo dice y termina con error.
const fs = require("fs");
const path = require("path");

const CAMPOS = ["name", "description", "origen", "licencia", "fuentes", "limites", "escaneo"];
const DEPARTAMENTOS = ["ego", "comercial-y-marca", "clientes-y-entrega", "construccion", "finanzas", "legal-y-registro", "estudio-y-metodo", "seguridad-y-auditoria", "desmonte"];

const carpetas = dir => (fs.existsSync(dir) ? fs.readdirSync(dir).filter(n => fs.statSync(path.join(dir, n)).isDirectory()).sort() : []);

// Lee el encabezado entre las dos líneas «---»; devuelve null si no hay.
function encabezado(texto) {
  const lineas = texto.replace(/\r/g, "").split("\n");
  if (lineas[0] !== "---") return null;
  const fin = lineas.indexOf("---", 1);
  if (fin < 0) return null;
  const campos = {};
  for (const l of lineas.slice(1, fin)) {
    const m = l.match(/^([a-z]+):\s*(.*)$/);
    if (m) campos[m[1]] = m[2].trim();
  }
  return campos;
}

function revisar(raiz) {
  const avisos = [];
  const gedo = path.join(raiz, "gedo-mazo");
  const existentes = new Set();

  for (const dep of carpetas(path.join(gedo, "skills"))) {
    if (!DEPARTAMENTOS.includes(dep)) avisos.push(`skills/${dep}: el departamento «${dep}» no existe (ver CATALOGO.md)`);
    for (const skill of carpetas(path.join(gedo, "skills", dep))) {
      const donde = `skills/${dep}/${skill}`;
      const archivo = path.join(gedo, "skills", dep, skill, "SKILL.md");
      if (!fs.existsSync(archivo)) {
        avisos.push(`${donde}: carpeta sin SKILL.md`);
        continue;
      }
      const nombre = `${dep}:${skill}`;
      existentes.add(nombre);
      const campos = encabezado(fs.readFileSync(archivo, "utf8"));
      if (!campos) {
        avisos.push(`${donde}: SKILL.md sin encabezado`);
        continue;
      }
      for (const c of CAMPOS) {
        const v = campos[c];
        if (v === undefined) avisos.push(`${donde}: falta «${c}» en el encabezado`);
        else if (!/^".*"$/.test(v)) avisos.push(`${donde}: «${c}» sin comillas (E-0011)`);
        else if (!v.slice(1, -1).trim()) avisos.push(`${donde}: «${c}» vacío`);
      }
      const valor = c => (campos[c] || "").replace(/^"|"$/g, "");
      if (campos.name !== undefined && valor("name") !== nombre) avisos.push(`${donde}: se llama «${valor("name")}» y debería llamarse «${nombre}»`);
      const informe = valor("escaneo").split(/\s/)[0];
      if (campos.escaneo !== undefined && informe && !fs.existsSync(path.join(raiz, informe))) avisos.push(`${donde}: no existe el informe de escaneo ${informe}`);
    }
  }

  // La tabla «Skills que ya entraron» del catálogo: cada skill una vez, y ninguna que no exista.
  const catalogo = fs.existsSync(path.join(gedo, "CATALOGO.md")) ? fs.readFileSync(path.join(gedo, "CATALOGO.md"), "utf8") : "";
  const seccion = (catalogo.split(/^## Skills que ya entraron\s*$/m)[1] || "").split(/^## /m)[0];
  const enTabla = [...seccion.matchAll(/^\|\s*`([a-z0-9-]+:[a-z0-9-]+)`/gm)].map(m => m[1]);
  const vistas = new Set();
  for (const n of enTabla) {
    if (vistas.has(n)) avisos.push(`CATALOGO.md: «${n}» está repetida en la tabla`);
    vistas.add(n);
    if (!existentes.has(n)) avisos.push(`CATALOGO.md: «${n}» está en la tabla pero su skill no existe en skills/`);
  }
  for (const n of existentes) if (!vistas.has(n)) avisos.push(`CATALOGO.md: «${n}» no está en la tabla «Skills que ya entraron»`);

  return avisos;
}

if (require.main === module) {
  const avisos = revisar(path.resolve(__dirname, ".."));
  if (avisos.length) {
    console.log(`AVISO: Gedo Mazo tiene ${avisos.length} problema(s):`);
    for (const a of avisos) console.log(`- ${a}`);
    process.exitCode = 1;
  } else console.log("Gedo Mazo revisado: todo en orden.");
}

module.exports = { revisar };
