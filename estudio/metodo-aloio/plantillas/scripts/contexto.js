#!/usr/bin/env node
// Context window gauge for the ALOIO method (D-0153 (WEB)).
//   node scripts/contexto.js barra  -> status line: prints "Contexto: 37 %" and saves the value
//   node scripts/contexto.js aviso  -> UserPromptSubmit hook: from 50 % on, tells the agent to
//                                      recommend closing the session, saying how full it is
// The number is computed by code, never by the model. It never blocks: on any error it stays quiet.
"use strict";
const fs = require("fs");
const os = require("os");
const path = require("path");

const UMBRAL = Number(process.env.ALOIO_UMBRAL_CONTEXTO) || 50; // percent
const PASO = 10; // repeat the warning every 10 points above the threshold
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

// Window size: what Claude Code reported, else 1M for "[1m]" models, else 200k.
function tamanoVentana(entrada, estado) {
  const dado = entrada?.context_window?.context_window_size || estado.ventana;
  if (dado) return dado;
  const modelo = String(entrada?.model?.id || estado.modelo || "");
  return /\[1m\]/i.test(modelo) ? 1000000 : VENTANA_POR_DEFECTO;
}

// Fallback: tokens of the last model reply in the transcript (what the next call re-reads).
function tokensDelTranscript(ruta) {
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
    return (
      (u.input_tokens || 0) +
      (u.cache_creation_input_tokens || 0) +
      (u.cache_read_input_tokens || 0) +
      (u.output_tokens || 0)
    );
  }
  return null;
}

// Percent used (0-100, integer) or null if unknown.
function porcentaje(entrada, estado = {}) {
  const directo = entrada?.context_window?.used_percentage;
  if (typeof directo === "number") return Math.round(directo);
  const tokens = tokensDelTranscript(entrada?.transcript_path);
  if (tokens == null) return null;
  return Math.min(100, Math.round((tokens / tamanoVentana(entrada, estado)) * 100));
}

function barra(entrada) {
  const sesion = entrada?.session_id;
  const estado = leerEstado(sesion);
  const pct = porcentaje(entrada, estado);
  guardarEstado(sesion, {
    ...estado,
    pct,
    ventana: entrada?.context_window?.context_window_size || estado.ventana,
    modelo: entrada?.model?.id || estado.modelo,
    hora: Date.now(),
  });
  const modelo = entrada?.model?.display_name ? entrada.model.display_name + " · " : "";
  if (pct == null) return modelo + "Contexto: —";
  const marca = pct >= UMBRAL ? " · conviene cerrar la sesión" : "";
  return `${modelo}Contexto: ${pct} %${marca}`;
}

// Returns the text to inject for the agent, or "" when no warning is due.
function aviso(entrada) {
  const sesion = entrada?.session_id;
  const estado = leerEstado(sesion);
  const recienteDeLaBarra = estado.hora && Date.now() - estado.hora < 10 * 60 * 1000;
  const pct = recienteDeLaBarra && typeof estado.pct === "number" ? estado.pct : porcentaje(entrada, estado);
  if (pct == null || pct < UMBRAL) return "";
  const nivel = UMBRAL + Math.floor((pct - UMBRAL) / PASO) * PASO; // 50, 60, 70...
  if ((estado.avisado || 0) >= nivel) return "";
  guardarEstado(sesion, { ...estado, avisado: nivel });
  return (
    `[Método ALOIO, D-0153 (WEB)] La ventana de contexto de esta sesión va en ${pct} %. ` +
    `Antes de responder lo que Gregory pidió, avísale en español, en una línea: ` +
    `«La sesión va en ${pct} % de contexto; te recomiendo cerrarla con /cerrar-sesion y seguir en una nueva.» ` +
    `Después responde normalmente. Si él decide seguir, no insistas hasta el próximo aviso.`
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

module.exports = { porcentaje, barra, aviso, tokensDelTranscript, archivoDe, UMBRAL };
