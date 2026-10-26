# J-ROD · reglas del proyecto

App de estadísticas de baloncesto en vivo con overlays para transmisión (OBS). Hecha por ALOIO.

## Idioma
Todo se le escribe a Gregory en español llano. La interfaz y los textos de la app van en español.

## Stack
React, Vite, TypeScript, Dexie (IndexedDB), Zustand, Tailwind y Electron. Solo local: la app no depende de un servidor propio.

## Reglas
1. Revisar fallos conocidos de cualquier librería antes de instalarla y avisar a Gregory.
2. Nunca subir certificados, claves ni `.env` (`cert.pfx` está fuera de git).
3. Cambios en la base local (Dexie) siempre con migración versionada; nunca perder datos de partidos.
4. Respetar los respaldos `.jrod`: todo cambio de formato debe poder leer los respaldos anteriores.
5. No usar `prettier --write` (no hay configuración y reformatea archivos enteros).
6. Confirmar con Gregory antes de generar instaladores o tocar la publicación en Instagram.
7. Mostrar lo visual dibujado antes de construirlo.

## Memoria
Al iniciar leer `docs/bitacora/ESTADO.md`; al cerrar actualizarlo y registrar errores y decisiones.
