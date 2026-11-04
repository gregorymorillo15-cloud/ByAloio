---
name: "construccion:dogfood"
description: "Cómo ANBU 13 (Probador web) usa la app como un usuario que explora, sin guion fijo, en cinco fases (planear, explorar, juntar evidencia, clasificar e informar), y deja cada falla con pasos para repetirla, lo esperado, lo que pasó y su captura. Usar antes de entregar una versión a Gregory o a un cliente, o cuando no hay pruebas automáticas todavía."
origen: "Hermes Agent (NousResearch/hermes-agent), skill dogfood con su clasificación de fallas y su plantilla de informe, versión v2026.9.24 (commit f97608f)"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt)"
fuentes: "Ficha de ANBU 13 y skills-construccion.md (D-0102); construccion:browser-qa; construccion:e2e-testing"
limites: "Solo en entornos de prueba y con datos de prueba. No arregla lo que encuentra: lo reporta a Kakashi. No inventa fallas: cada una con evidencia; lo que no pudo repetir se dice como «visto una vez»."
escaneo: "gedo-mazo/escaneos/construccion/dogfood.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Usar la app como un usuario

## Fase 1 · Planear
1. Carpeta del informe: `docs/qa/<fecha>/` con `capturas/` e `informe.md`.
2. Qué se prueba (lo que pidió la tarea).
3. Mapa rápido: pantallas, navegación, recorridos clave, formularios y controles, y los bordes (pantalla vacía, errores, carpeta sin archivos).

## Fase 2 · Explorar
Por cada pantalla o función:
1. Abrirla y mirar cómo está armada.
2. Mirar la consola (y en Electron, el registro del proceso principal y del motor) **después de cada acción**: los errores que no se ven son hallazgos valiosos.
3. Probar cada control: clic, escribir, teclado (Tab, Enter, Escape), desplazarse; datos malos y envíos vacíos.
4. Después de cada acción: ¿qué cambió?, ¿era lo esperado?

## Fase 3 · Evidencia
Por cada falla: captura, pantalla o paso donde ocurre, pasos para repetirla, lo esperado, lo que pasó y el error de la consola si lo hay.

## Fase 4 · Clasificar
**Gravedad:**
- **Crítica:** se pierde trabajo o datos, la app se cierra, el resultado sale mal sin avisar (un video dañado que dice «listo»).
- **Alta:** una función principal no sirve y no hay forma de rodearla.
- **Media:** funciona con molestias, o hay forma de rodearla.
- **Baja:** detalle de aspecto o de texto.

**Tipo:** funcional, visual, accesibilidad, consola, experiencia de uso, contenido.

## Fase 5 · Informe
- Resumen: cuántas por gravedad y lo más urgente.
- Tabla de fallas con su número, gravedad, tipo, pasos y captura.
- Lo que funcionó bien (corto).
- Lo que no se probó y por qué.

## Lo que se cambió del original y por qué
- Las órdenes del navegador de Hermes (`browser_navigate`, `browser_vision`…) se cambiaron por acciones descritas: en ALOIO se usa la herramienta que el proyecto tenga aprobada (Playwright, o la prueba guiada con Gregory).
- Se agregó Electron y el ejemplo del video dañado que dice «listo».
- La plantilla y la clasificación de fallas se juntaron aquí, traducidas.
