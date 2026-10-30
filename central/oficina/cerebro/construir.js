// Arma la página del cerebro con la araña a partir del repositorio tal como está hoy.
// Uso (desde la raíz de ByAloio): node central/oficina/cerebro/construir.js
// Lee todos los .md, cuenta líneas y marcas FALTA, saca los enlaces entre documentos
// (rutas citadas entre comillas invertidas) y la última decisión, y escribe cerebro-arana.html.
const fs = require("fs");
const path = require("path");

const raiz = path.resolve(__dirname, "../../..");
const aqui = __dirname;

const archivos = [];
(function recorrer(dir) {
  for (const nombre of fs.readdirSync(dir)) {
    if ([".git", "node_modules", ".venv", ".superpowers", "__pycache__", ".mypy_cache", ".ruff_cache", ".pytest_cache"].includes(nombre)) continue; // herramientas y temporales (E-0015)
    const ruta = path.join(dir, nombre);
    if (fs.statSync(ruta).isDirectory()) recorrer(ruta);
    else if (nombre.endsWith(".md")) archivos.push(path.relative(raiz, ruta).split(path.sep).join("/"));
  }
})(raiz);
archivos.sort();

const indice = new Map(archivos.map((f, i) => [f, i]));
const textos = archivos.map(f => fs.readFileSync(path.join(raiz, f), "utf8"));
const carpetaDe = f => {
  if (!f.includes("/")) return "raiz";
  const c = f.split("/")[0];
  return c === ".claude" ? "comandos" : c;
};

const docs = archivos.map((f, i) => ({
  p: f,
  c: carpetaDe(f),
  f: (textos[i].match(/FALTA/g) || []).length,
  l: textos[i].split("\n").length,
}));

const links = [];
archivos.forEach((f, i) => {
  const citados = new Set([...textos[i].matchAll(/`([^`]+\.md)`/g)].map(m => m[1]));
  citados.forEach(r => { if (indice.has(r) && r !== f) links.push([i, indice.get(r)]); });
});

const decisiones = fs.readFileSync(path.join(raiz, "docs/bitacora/DECISIONES.md"), "utf8");
const numeros = [...decisiones.matchAll(/D-(\d{4})/g)].map(m => Number(m[1]));
const ultimaDecision = "D-" + String(Math.max(...numeros)).padStart(4, "0");

const datos = { fecha: new Date().toISOString().slice(0, 10), docs, links, ultimaDecision };
const plantilla = fs.readFileSync(path.join(aqui, "plantilla.html"), "utf8").replace("/*DATOS*/null", JSON.stringify(datos));
// dos versiones: la araña del video de referencia y la araña 3D de alambre
fs.writeFileSync(path.join(aqui, "cerebro-arana.html"), plantilla);
fs.writeFileSync(path.join(aqui, "cerebro-arana-alambre.html"), plantilla.replace('/*ESTILO*/"reel"', '/*ESTILO*/"alambre"'));

const falta = docs.reduce((s, d) => s + d.f, 0);
console.log(`Listo: ${docs.length} documentos, ${links.length} enlaces, ${falta} marcas FALTA, última decisión ${ultimaDecision}.`);
