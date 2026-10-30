// Índice del cerebro: el mapa que la araña recorre.
// Uso (desde la raíz de ByAloio): node scripts/indice-cerebro.js          → reescribe INDICE.md
//                                 node scripts/indice-cerebro.js --revisar → solo dice si INDICE.md está al día
// Para cada documento: título, de qué trata (su primera línea con contenido), con qué documentos se enlaza
// (rutas citadas entre comillas invertidas) y cuántos lo citan. Así un agente lee primero este índice
// y abre solo los documentos que su pregunta necesita, en vez de leer todo el cerebro (D-0083).
const fs = require("fs");
const path = require("path");

const raiz = path.resolve(__dirname, "..");
const archivos = [];
(function recorrer(dir) {
  for (const nombre of fs.readdirSync(dir)) {
    // Herramientas y temporales, nunca parte del cerebro (el entorno de Ego, registros de trabajo, cachés).
    if ([".git", "node_modules", ".venv", ".superpowers", "__pycache__", ".mypy_cache", ".ruff_cache", ".pytest_cache"].includes(nombre)) continue;
    const ruta = path.join(dir, nombre);
    if (fs.statSync(ruta).isDirectory()) recorrer(ruta);
    else if (nombre.endsWith(".md") && nombre !== "INDICE.md") archivos.push(path.relative(raiz, ruta).split(path.sep).join("/"));
  }
})(raiz);
archivos.sort();

const textos = Object.fromEntries(archivos.map(f => [f, fs.readFileSync(path.join(raiz, f), "utf8")]));
const limpiar = s => s.replace(/[*_`>#|]/g, "").replace(/\[([^\]]+)\]\([^)]+\)/g, "$1").replace(/\s+/g, " ").trim();
const corto = (s, n) => (s.length > n ? s.slice(0, n - 1).trimEnd() + "…" : s);

const info = {};
for (const f of archivos) {
  const lineas = textos[f].split("\n");
  const titulo = limpiar((lineas.find(l => /^#\s/.test(l)) || path.basename(f, ".md")).replace(/^#\s+/, ""));
  const desc = lineas.map(l => l.trim()).find(l => l && !/^(#|---|\||<|!\[|```)/.test(l) && limpiar(l).length > 15) || "";
  const enlaza = [...new Set([...textos[f].matchAll(/`([^`\s]+\.md)`/g)].map(m => m[1]))].filter(r => r !== f && textos[r] !== undefined);
  info[f] = { titulo: corto(titulo, 80), desc: corto(limpiar(desc), 160), enlaza, citado: 0, faltas: (textos[f].match(/FALTA/g) || []).length };
}
for (const f of archivos) for (const r of info[f].enlaza) info[r].citado++;

const carpeta = f => (f.includes("/") ? f.split("/").slice(0, f.startsWith("estudio/") || f.startsWith("docs/") ? 2 : 1).join("/") : "(raíz)");
const grupos = {};
for (const f of archivos) (grupos[carpeta(f)] ||= []).push(f);

let out = `# Índice del cerebro de ALOIO

Mapa de todo el cerebro, rehecho por \`scripts/indice-cerebro.js\` (no se edita a mano; D-0083).
**Cómo se usa (agentes y personas):** lee este índice, elige los documentos que tu pregunta necesita, ábrelos y sigue sus enlaces solo si hace falta. No leas el cerebro entero. El estado de cada proyecto, al momento, está en la rama \`estado-vivo\` (\`proyectos/<proyecto>/ESTADO.md\`, D-0079).

${archivos.length} documentos. Entre paréntesis: cuántos documentos lo citan; «FALTA» cuenta los datos por completar.
`;
for (const g of Object.keys(grupos).sort()) {
  out += `\n## ${g}\n`;
  for (const f of grupos[g]) {
    const d = info[f];
    out += `- \`${f}\` (${d.citado})${d.faltas ? ` · FALTA ${d.faltas}` : ""} · **${d.titulo}**${d.desc ? ` · ${d.desc}` : ""}`;
    if (d.enlaza.length) out += `\n  → ${d.enlaza.map(r => "`" + r + "`").join(", ")}`;
    out += "\n";
  }
}

const destino = path.join(raiz, "INDICE.md");
if (process.argv.includes("--revisar")) {
  const actual = fs.existsSync(destino) ? fs.readFileSync(destino, "utf8") : "";
  // En Windows, Git guarda el archivo con saltos de línea CRLF: no cuenta como cambio.
  const sinCR = (t) => t.replace(/\r\n/g, "\n");
  if (sinCR(actual) === sinCR(out)) console.log("Índice del cerebro: al día.");
  else { console.log("AVISO: el índice del cerebro no está al día. Rehacerlo: node scripts/indice-cerebro.js"); process.exitCode = 1; }
} else {
  fs.writeFileSync(destino, out);
  console.log(`Índice del cerebro: ${archivos.length} documentos.`);
}
