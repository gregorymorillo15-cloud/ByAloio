# Sesión 2026-11-06 12:08

- **Objetivo acordado con Gregory**: lista cerrada de claves (D-0049) y terminar la fase 1 (motor de render): a) su prueba con un render real detenido a mitad; b) `npm run format`; c) los textos fijos de las recetas (B3 de ANBU 5); d) el área de reserva del logo (D3). Además pidió levantar la app, porque `npm run dev` no abría la ventana.
- **Fase del plan**: fase 1, ítem «App sin fallas silenciosas» (la prueba manual se hizo; falta `npm run format`), y fase 0, ajustes y claves (lista cerrada).
- **Duración aproximada**: 2026-11-06, 12:08–13:20 (se pausó por el límite de uso de la cuenta), y 2026-11-10, 09:00–09:10.

## Hecho
- **E-0034, la app no abría desde la terminal de VS Code:** esa terminal trae `ELECTRON_RUN_AS_NODE`, y dejarla vacía con `cross-env` no la apaga en Windows. Lanzador nuevo `apps/desktop/scripts/sinRunAsNode.mjs`, que la borra; se quitó `cross-env`. Comprobado: la ventana abre.
- **D-0049, lista cerrada de claves con tope de tamaño** (`secrets.ts`):
  - ANBU 9 APROBADO con 2 notas menores, aplicadas;
  - Kakashi pidió revisión doble: dos revisores nuevos, sin ver el trabajo del otro, ambos APROBADO con 4 notas menores cada uno, aplicadas (`644ded2`).
- **Prueba manual de Gregory (1a):** render real de la P1 detenido a los 29 s. Quedaron 0 procesos vivos y la cola en «Interrumpido». Tachado en `docs/PLAN.md`.
- **E-0035, lo destapó esa prueba:** quedó en `out/` un video a medias de 6 MB con nombre de terminado. Se borró a mano con el «sí» de Gregory. Arreglo en cuatro vueltas:
  - 1.ª: el motor escribe en `work/<nombre>.creandose.mp4` y solo pasa a `out/` si terminó bien;
  - 2.ª: video abierto en el reproductor, restos que se limpian, «listo» solo si el video está en `out/` (estado nuevo «Falta el video»);
  - 3.ª: rutas reales (enlaces, unidades de red) y avisos honestos;
  - 4.ª: la ruta guardada en `project.json` nunca toca el disco; una ruta de red filtraría la huella de la contraseña de Windows (D-0050).
  - Las pruebas de la 2.ª a la 4.ª vuelta las escribió ANBU 4. Las de la 1.ª vuelta y las de E-0034 y D-0049 las escribió la sesión principal (ver «Lo que aprendimos»).
- **E-0036:** volvió a faltar la pieza nativa de rollup (se repite E-0030). `npm ci` con las mismas versiones; `npm run build` sale con código 0 y la app abre.
- **Resúmenes para Gregory:**
  - avance ponderado del plan, unos 37 %: F0 5/5, F1 19/20, F2 2,5/25, F3 0/15, F4 10/20, F5 0,4/7 y F6 0,8/8;
  - qué falta para cerrar la fase 1.
- **Pregunta de Gregory, «¿hay agentes que construyen?»:** se le explicó que ningún ANBU escribe el código de la app. ANBU 1, 2, 4, 12, 13 y 15 hacen trabajo; el resto revisa; ANBU 3, 6, 11 y 14 solo existen en papel. Se le reconoció que, hasta la 1.ª vuelta de E-0035, las pruebas las escribió la sesión principal y no ANBU 4.
- **No se hicieron:** b) formato (espera la decisión de Gregory), c) recetas y d) logo.

## Cambios guardados (commits)
- Rama `trabajo/2026-11-06-1208` (9 commits):
  - E-0034 y D-0049: `be77fdb`, `fd0600d` y `644ded2`;
  - E-0035: `455b4c8` (1.ª vuelta), `94bff5b` (2.ª), `e9eb5c8` (3.ª) y `5ba3ea1` (4.ª);
  - bitácora: `4c2cdad` (E-0035 y D-0050) y `71fa273` (E-0036).
- Cierre de sesión 2026-11-10 (lo guarda la sesión principal).

## Verificación (resultado real)
- Pruebas:
  - motor: 156 en verde, con las golden de P1 y P2;
  - app: 367 en verde, 0 saltadas;
  - `npm run build`: código 0, y la app abre.
- Revisión de código / tipos: `ruff check engine` y `npm run typecheck` limpios. **No comprobado:** mypy, porque no está instalado en el `.venv` (lo marcaron ANBU 5 y Kakashi).
- **Agentes:** ANBU 9: APROBADO (claves, 2 notas menores); Revisor doble A (general-purpose, Opus): APROBADO (claves, 4 notas menores); Revisor doble B (general-purpose, Sonnet): APROBADO (claves, 4 notas menores); ANBU 5: APROBADO (E-0035 1.ª vuelta, 6 avisos: 4 medios y 2 menores); ANBU 10: DEVUELTO (E-0035 1.ª vuelta, 5 hallazgos: 1 alto, 2 medios y 2 bajos); ANBU 5: APROBADO (2.ª vuelta, 3 avisos); ANBU 10: APROBADO (2.ª vuelta, 3 notas bajas); ANBU 7: DEVUELTO (2.ª vuelta, 2 hallazgos: 1 alto y 1 medio); ANBU 7: APROBADO (3.ª vuelta, 1 detalle menor); ANBU 9: DEVUELTO (3.ª vuelta, 3 hallazgos: 1 alto, 1 medio y 1 bajo); ANBU 9: APROBADO (4.ª vuelta); Kakashi: APROBADO (`be77fdb`; pidió revisión doble para `fd0600d`); Kakashi: APROBADO (rama entera, unión condicionada a que compile; ya compila); ANBU 4: escribió las pruebas de la 2.ª a la 4.ª vuelta de E-0035 (no revisa); ANBU 15: escribió este cierre de la bitácora (revisado por la sesión principal).

## Errores
- E-0034, E-0035 y E-0036 (resueltos). E-0036 repite E-0030: sube a «Lecciones activas».

## Decisiones
- D-0049 y D-0050.

## Lo que aprendimos de cómo trabaja Gregory
- Prueba él mismo con la app abierta, y esa prueba encontró lo que las automáticas no veían (E-0035).
- Quiere saber quién hace cada cosa: preguntó si hay agentes que construyen y aceptó que se le dijera que las primeras pruebas no las escribió ANBU 4.
- Pide la foto completa antes de seguir: avance ponderado del plan y lista de lo que falta para cerrar la fase.

## Pendiente para la próxima sesión
- **Decisiones de Gregory:** formato (todo de una vez o solo la regla); mover el video anterior a `out/anterior/` al recrearlo; ignorar en git `engine/reels_engine.egg-info/` y `engine/uv.lock`; borrar algún día de `secrets.enc` las entradas viejas fuera de la lista; instalar mypy en el `.venv` (pasa por la regla de oro).
- **Resto de la fase 1:** b) formato, c) textos fijos de las recetas (B3), d) área de reserva del logo (D3) y la P3 (clips de Cristian).
- **Aviso abierto de ANBU 9:** `salida.py` relanza el error original de ffmpeg, que puede llevar rutas con el usuario de Windows. Es anterior a este cambio; va como tarea aparte.
- Subir Electron (33 → 45) y Vite (5 → 8) antes del instalador (D-0048).
