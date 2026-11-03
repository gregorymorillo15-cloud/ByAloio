#!/usr/bin/env node
// Context window gauge for the ALOIO method (D-0153 (WEB)).
//   node scripts/contexto.js barra  -> status line: prints "Contexto: 37 %" and saves the value
//   node scripts/contexto.js aviso  -> UserPromptSubmit hook: from 350k tokens (or 50 % of a small
//                                      window) tells the agent to recommend closing the session,
//                                      saying how full the real window is (D-0169 (WEB))
// The number is computed by code, never by the model. It never blocks: on any error it stays quiet.
"use strict";
const fs = require("fs");
const os = require("os");
const path = require("path");

const UMBRAL = Number(process.env.ALOIO_UMBRAL_CONTEXTO) || 50; // percent, for small windows
const UMBRAL_TOKENS = 350000; // D-0169 (WEB)
const PASO = 10; // after the first warning, repeat every tenth of the threshold
const VENTANA_POR_DEFECTO = 200000;

const carpeta = () => path.join(os.tmpdir(), "aloio-contexto");
const archivoDe = (sesion) =>
  path.join(carpeta(), String(sesion || "sin-sesion").replace(/[^A-Za-z0-9_-]/g, "_") + ".json");

function leerEstado(sesion) {
  try {
    return JSON.parse(fs.readFileSync(archivoDe(sesion), "utf8"));
  } catch {
    return {};
  }
}

function guardarEstado(sesion, estado) {
  try {
    fs.mkdirSync(carpeta(), { recursive: true });
    fs.writeFileSync(archivoDe(sesion), JSON.stringify(estado));
  } catch {
    /* best effort */
  }
}

// Window size, best source first: what Claude Code reported to the status line, the
// ALOIO_VENTANA_CONTEXTO variable, a "[1m]" model, what was learned before for this model
// (a model that ever went past 200k tokens has the 1M window), else 200k.
// The VS Code panel never runs the status line, so there the fallback is what counts.
const VENTANA_GRANDE = 1000000;
const archivoVentanas = () => path.join(carpeta(), "ventanas.json");

function leerVentanas() {
  try {
    return JSON.parse(fs.readFileSync(archivoVentanas(), "utf8"));
  } catch {
    return {};
  }
}

function aprenderVentana(modelo, tokens) {
  if (!modelo || !(tokens > VENTANA_POR_DEFECTO)) return;
  const ventanas = leerVentanas();
  if (ventanas[modelo] === VENTANA_GRANDE) return;
  ventanas[modelo] = VENTANA_GRANDE;
  try {
    fs.mkdirSync(carpeta(), { recursive: true });
    fs.writeFileSync(archivoVentanas(), JSON.stringify(ventanas));
  } catch {
    /* best effort */
  }
}

function tamanoVentana(entrada, estado, modeloDelTranscript) {
  const dado = entrada?.context_window?.context_window_size || estado.ventana;
  if (dado) return dado;
  const variable = Number(process.env.ALOIO_VENTANA_CONTEXTO);
  if (variable > 0) return variable;
  const modelo = String(entrada?.model?.id || estado.modelo || modeloDelTranscript || "");
  if (/\[1m\]/i.test(modelo)) return VENTANA_GRANDE;
  return leerVentanas()[modelo] || VENTANA_POR_DEFECTO;
}

// Fallback: what the last model reply re-read, counted like Claude Code does
// (input + cache writes + cache reads; output tokens are not counted).
function ultimoUsoDelTranscript(ruta) {
  if (!ruta) return null;
  let lineas;
  try {
    lineas = fs.readFileSync(ruta, "utf8").trim().split("\n");
  } catch {
    return null;
  }
  for (let i = lineas.length - 1; i >= 0; i--) {
    let fila;
    try {
      fila = JSON.parse(lineas[i]);
    } catch {
      continue;
    }
    const u = fila?.message?.usage;
    if (fila?.isSidechain || !u) continue;
    const tokens =
      (u.input_tokens || 0) + (u.cache_creation_input_tokens || 0) + (u.cache_read_input_tokens || 0);
    return { tokens, modelo: fila?.message?.model || "" };
  }
  return null;
}

const tokensDelTranscript = (ruta) => ultimoUsoDelTranscript(ruta)?.tokens ?? null;

// Measure: tokens in the window, window size and percent (0-100), or null if unknown.
function medir(entrada, estado = {}) {
  const cw = entrada?.context_window;
  if (typeof cw?.used_percentage === "number") {
    const ventana = tamanoVentana(entrada, estado);
    return { pct: Math.round(cw.used_percentage), ventana, tokens: Math.round((cw.used_percentage / 100) * ventana) };
  }
  const uso = ultimoUsoDelTranscript(entrada?.transcript_path);
  if (uso == null) return null;
  aprenderVentana(entrada?.model?.id || uso.modelo, uso.tokens);
  const ventana = tamanoVentana(entrada, estado, uso.modelo);
  return { pct: Math.min(100, Math.round((uso.tokens / ventana) * 100)), ventana, tokens: uso.tokens };
}

const porcentaje = (entrada, estado = {}) => medir(entrada, estado)?.pct ?? null;

// When to recommend closing (D-0169 (WEB)): at 350k tokens (ALOIO_UMBRAL_TOKENS), or at
// 50 % (ALOIO_UMBRAL_CONTEXTO) if the window is so small that 350k would never be reached.
function umbralTokens(ventana) {
  const fijo = Number(process.env.ALOIO_UMBRAL_TOKENS) || UMBRAL_TOKENS;
  return Math.min(fijo, Math.round((ventana * UMBRAL) / 100));
}

// 350000 -> "350 mil", 1000000 -> "1 millón", 1500000 -> "1,5 millones"
function cantidad(n) {
  if (n >= 1000000) {
    const m = Math.round(n / 100000) / 10;
    return `${String(m).replace(".", ",")} ${m === 1 ? "millón" : "millones"}`;
  }
  return `${Math.round(n / 1000)} mil`;
}

function barra(entrada) {
  const sesion = entrada?.session_id;
  const estado = leerEstado(sesion);
  const m = medir(entrada, estado);
  guardarEstado(sesion, {
    ...estado,
    medida: m,
    ventana: entrada?.context_window?.context_window_size || estado.ventana,
    modelo: entrada?.model?.id || estado.modelo,
    hora: Date.now(),
  });
  const modelo = entrada?.model?.display_name ? entrada.model.display_name + " · " : "";
  if (m == null) return modelo + "Contexto: —";
  const marca = m.tokens >= umbralTokens(m.ventana) ? " · conviene cerrar la sesión" : "";
  return `${modelo}Contexto: ${m.pct} % (${cantidad(m.tokens)} de ${cantidad(m.ventana)})${marca}`;
}

// Returns the text to inject for the agent, or "" when no warning is due.
// Repeats once per extra tenth of the threshold's distance (every 35k tokens at 350k).
function aviso(entrada) {
  const sesion = entrada?.session_id;
  const estado = leerEstado(sesion);
  const recienteDeLaBarra = estado.hora && Date.now() - estado.hora < 10 * 60 * 1000;
  const m = recienteDeLaBarra && estado.medida ? estado.medida : medir(entrada, estado);
  if (m == null) return "";
  const umbral = umbralTokens(m.ventana);
  if (m.tokens < umbral) return "";
  const nivel = 1 + Math.floor((m.tokens - umbral) / Math.max(1, Math.round(umbral / PASO)));
  if ((estado.avisado || 0) >= nivel) return "";
  guardarEstado(sesion, { ...estado, avisado: nivel });
  const texto =
    `La sesión lleva ${cantidad(m.tokens)}${m.tokens >= 1000000 ? " de" : ""} tokens, el ${m.pct} % de su ventana de ${cantidad(m.ventana)}; ` +
    `te recomiendo cerrarla con /cerrar-sesion y seguir en una nueva.`;
  return (
    `[Método ALOIO, D-0169 (WEB)] Antes de responder lo que Gregory pidió, avísale en español, en una línea: ` +
    `«${texto}» Después responde normalmente. Si él decide seguir, no insistas hasta el próximo aviso.`
  );
}

function leerEntrada() {
  try {
    return JSON.parse(fs.readFileSync(0, "utf8") || "{}");
  } catch {
    return {};
  }
}

if (require.main === module) {
  try {
    const modo = process.argv[2];
    const entrada = leerEntrada();
    const salida = modo === "barra" ? barra(entrada) : modo === "aviso" ? aviso(entrada) : "";
    if (salida) process.stdout.write(salida + "\n");
  } catch {
    /* never block the session */
  }
  process.exit(0);
}

module.exports = { porcentaje, medir, umbralTokens, barra, aviso, tokensDelTranscript, archivoDe, archivoVentanas, UMBRAL };
