// Arma el piloto del cerebro que se puede operar (girar, acercar, abrir documentos, buscar).
// Uso (desde la raíz de ByAloio): node central/oficina/cerebro/construir-operable.js
// Igual que construir.js, pero además mete el texto de cada documento y la fecha de su último
// cambio en Git, para que al hacer clic en un punto se pueda leer. Escribe cerebro-operable.html.
// La página lleva dentro el texto de todo el cerebro: es solo para el panel privado de Gregory.
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");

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

// fecha del último cambio de cada archivo según Git (vacía si Git no está o el archivo es nuevo)
function ultimoCambio(f) {
  try {
    return execFileSync("git", ["log", "-1", "--format=%cs", "--", f], { cwd: raiz, encoding: "utf8" }).trim();
  } catch {
    return "";
  }
}

const docs = archivos.map((f, i) => ({
  p: f,
  c: carpetaDe(f),
  f: (textos[i].match(/FALTA/g) || []).length,
  l: textos[i].split("\n").length,
  t: textos[i],
  u: ultimoCambio(f),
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
// el texto va dentro de una etiqueta <script>: se evita que algún documento la cierre antes de tiempo
const json = JSON.stringify(datos).replace(/</g, "\\u003c");
const plantilla = fs.readFileSync(path.join(aqui, "plantilla-operable.html"), "utf8").replace("/*DATOS*/null", () => json);
fs.writeFileSync(path.join(aqui, "cerebro-operable.html"), plantilla);

const falta = docs.reduce((s, d) => s + d.f, 0);
console.log(`Listo: ${docs.length} documentos, ${links.length} enlaces, ${falta} marcas FALTA, última decisión ${ultimaDecision}.`);
