---
name: "construccion:node-inspect-debugger"
description: "Cómo ANBU 12 (Resolvedor de errores) mira por dentro un programa en Node o TypeScript que falla (la app Electron de Reels Studio, ADJUDICADO, J-ROD): primero las opciones de Node que no piden interacción (rastros de errores y avisos, mapas de código, perfiles), después el inspector con el depurador de VS Code junto a Gregory, y en Electron, el proceso principal y la pantalla por separado. Usar cuando el error de Node no alcanza para ver la causa."
origen: "Hermes Agent (NousResearch/hermes-agent), skill node-inspect-debugger, versión v2026.9.24 (commit f97608f)"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt)"
fuentes: "Documentación oficial de Node.js (nodejs.org: --inspect, --inspect-brk, --enable-source-maps, --trace-uncaught, --trace-warnings, --cpu-prof, --heap-prof) y de Electron (depurar el proceso principal con --inspect); construccion:systematic-debugging"
limites: "No instala paquetes de npm para depurar (nivel 1, regla de oro). No abre el inspector en un puerto que se vea desde fuera de la PC (solo 127.0.0.1) ni en un proceso de producción. No deja `debugger;` ni registros de depuración en el código entregado."
escaneo: "gedo-mazo/escaneos/construccion/node-inspect-debugger.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write, Edit"
---

# Mirar por dentro un programa en Node

## 1. Sin interacción (primero esto)
- `node --enable-source-maps …`: los errores señalan la línea de TypeScript, no la del código armado.
- `node --trace-uncaught --trace-warnings …`: de dónde salió un error no atrapado o un aviso.
- Promesa rechazada sin manejar: `--unhandled-rejections=strict` la convierte en un error visible.
- Lento o se cuelga: `--cpu-prof` deja un perfil de uso del procesador; `--heap-prof`, uno de memoria. Se abren después en las herramientas de desarrollo.
- Pruebas: correr solo la que falla con la orden de pruebas del proyecto (por ejemplo `npm test -- ruta -t "nombre"`) y su salida completa.

## 2. Paso a paso, con Gregory
- `node --inspect=127.0.0.1:9229 …` (o `--inspect-brk` para parar en la primera línea) y conectar el depurador de VS Code («Attach to Node Process») o las herramientas de desarrollo.
- **Siempre en 127.0.0.1:** el inspector da control total del programa; nunca en `0.0.0.0`.
- ANBU 12 le escribe a Gregory los pasos en orden, uno a la vez, con lo que debe ver.

## 3. Electron (Reels Studio)
- **Proceso principal:** arrancar con `--inspect=127.0.0.1:9229` (electron-vite lo permite en su orden de desarrollo) y conectar VS Code.
- **Pantalla:** las herramientas de desarrollo de la ventana (Ctrl+Shift+I en desarrollo): consola, red y fuentes.
- **El motor en Python** es otro proceso: su error está en su registro (ver `construccion:python-debugpy`).
- Un error del puente `preload` aparece en la consola de la pantalla, no en la terminal.

## Errores comunes
- Mirar el código armado en vez del fuente: activar los mapas de código.
- La variable `ELECTRON_RUN_AS_NODE` encendida hace que Electron arranque como Node (Reels Studio la vacía en sus órdenes).
- Dejar `debugger;` en el código: se busca antes de entregar.

## Lista
- [ ] Se intentó primero sin interacción.
- [ ] La causa está probada (ver `construccion:systematic-debugging`).
- [ ] No quedó `debugger;` ni registro de depuración.

## Lo que se cambió del original y por qué
- Se quitó la instalación de `chrome-remote-interface` con npm en una carpeta de caché (el aviso de SkillSpector): instalar es nivel 1.
- Se quitó todo lo propio de la interfaz de Hermes.
- Se agregó Electron y la regla de abrir el inspector solo en 127.0.0.1.
