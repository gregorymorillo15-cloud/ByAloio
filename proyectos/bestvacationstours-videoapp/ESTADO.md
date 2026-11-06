# Estado del proyecto

_Última actualización: 2026-11-05 16:30 · por: cierre de sesión de Claude Code_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primero para Cristian, de Best Vacations Tours (BVT); después se estandariza para venderla a otras agencias. Windows y Mac (D-0036).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~92 %.** Hechos: P1 y P2 iguales a las aprobadas (test golden), marca desde `brand.json` (D-0032), botón probado por Gregory con P1 y P2, app sin las fallas graves de los exámenes (E-0023) y motor sin esperas eternas en `engineClient.ts` (E-0025). Faltan la P3 y el área de reserva del logo (D3).
    - **Fase 2 (IA): reabierta** (E-0015).
    - **Fase 4 (interfaz): en construcción** (D-0037, D-0040, D-0041; plan en 12 pasos en `docs/planes/2026-11-04-interfaz-react.md`). **Pasos 1 a 7 completados; el 7, revisado y aprobado por ANBU 7, 9 y 10 el 2026-11-06 (D-0046), se une a `main` con el «sí» de Kakashi** (armazón de los bocetos con la marca desde `brand.json`, carpeta de trabajo en Documentos, ajustes atómicos con lista cerrada, lectura de videos en disco, núcleo de la cola nocturna con `cola.json`, conexión a Electron con `etapas.ts`, `creadorNoDisponible` y `powerSaveBlocker`, y pantallas Nuevo video, Cola y Videos listos con lectura de plantillas desde `templates/*/template.json` y copia segura de material).
- **Semáforo:** amarillo · el motor y la app tienen pruebas reales (134 + 298), los pasos 1 a 7 de la interfaz están revisados; la compilación de la app falla en esta PC por una pieza que falta (E-0030) y la IA (fase 2) sigue por rehacer (E-0015).
- **Esperando del cliente:** clips de una asesora entrevistada para la P3 (Cristian está de viaje; se pedirán a su vuelta, 2026-11-06)
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI (motor, tipos y pruebas de la app). Compila sin errores.
- **Fase 1, P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden la compara con `referencia/plantilla-1-v4/` (fotogramas, subtítulos idénticos, LUFS por pieza ±0,5, cortes ±1, logo igual al aprobado). Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan. Las golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **Fase 1, marca (D-0032):** colores, fuentes, textos y logo de BVT salen de `brand.json`; las plantillas los piden con «marca:<token>».
- **App (E-0018, E-0023, E-0025):** el botón de render pide la carpeta del video. Un `project.json` dañado ya no se pisa; guardado atómico; ventana con `sandbox: true`, enlaces filtrados y navegación fuera de la app bloqueada. `engineClient.ts` rechaza caídas, cuelgues y motor ausente con mensajes claros en español.
- **Fase 4, Pasos 1 a 5 construidos y aprobados (D-0042, D-0043):** armazón de los bocetos con colores, letra y logo leídos de `brand.json`; carpeta de trabajo en `Documentos/<NOMBRE_APP>` con `Videos/`, `Música/` y carpetas por destino; ajustes con guardado atómico que no pisan archivos dañados y solo aceptan una lista cerrada de claves; lectura de videos en disco validada con Zod e importación de videos ya preparados; cola nocturna (`cola.ts`) que procesa un video a la vez, sigue con el siguiente si uno falla, guarda `cola.json` tras cada cambio sin pisar dañados, retoma tras cortes o cierres según D-0042 y mantiene la PC despierta con `powerSaveBlocker` (`prevent-app-suspension`); etapas reales (`etapas.ts`), hueco honesto de la IA (`creadorNoDisponible`), lectura de plantillas desde `templates/*/template.json` (`plantillas.ts`), copia segura de material (`nuevoVideoDisco.ts`) y pantallas `NuevoVideo.tsx`, `Cola.tsx` y `VideosListos.tsx`. 241 pruebas con `node --test`. **Probado por Gregory con la app abierta:** P2 (2026-11-03), P1 (2026-11-04) y el nuevo armazón de la interfaz (2026-11-05).
- **Interfaz aprobada (D-0033, D-0034, D-0037, D-0040, D-0041):** `docs/bocetos/2026-11-04-interfaz/boceto-c.html` (ronda 3) y los bocetos de Plantillas, Inicio, Proyectos (cola y videos listos), Nuevo video, Material, Música, Marca y Ajustes. Plan en 12 pasos: `docs/planes/2026-11-04-interfaz-react.md`.
- **Mapa de la app (ANBU 2):** `docs/diagramas/mapa-de-la-app.html`, con el recorrido de la asesora, las 10 áreas y el estado de cada función.
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión; 15 aprobados en esta PC.
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. Clasificación, guion, lectura del PDF y `AIEngine` por rehacer (E-0015).
- **Plantillas oficiales:** P1 v1.5 (Japón v4; dos tomas provisionales: «hoteles top» y «guías») y P2 v1.5.
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-11-05, 15:44–16:30 (Claude Code). Agentes: ninguno.
  - Se encontró sin cerrar la sesión de las 11:01 (E-0031) y se reconstruyó su diario: unió los pasos 3 a 6 a `main` (`3efea26`) y escribió el paso 7 sin guardarlo.
  - Paso 7 (D-0045): lectura del plan del video sin perder campos (`src/shared/edl/leerEdl.ts`), vista para la línea de tiempo, la lista y la ficha de tomas (`vista.ts`), revisiones de calidad de las reglas 2, 3, 11 y 12 (`revisiones.ts`) y condición de ANBU 9 cumplida (las carpetas las elige el proceso principal). Sabotajes vistos fallar. Se quitó una función repetida en `index.ts`.
  - E-0030: `npm run build` falla por una pieza de rollup que falta en `node_modules` (no es del código).
- 2026-11-05, 10:10–10:55 (Claude Code). Agentes: ANBU 5 DEVUELTO (1 alto, 5 medios) y APROBADO con 2 avisos (corregidos); ANBU 9 DEVUELTO (2 altos, 2 medios) y APROBADO; Kakashi: revisión bloqueada por un permiso.
  - E-0028: la app abierta desde el día anterior no tenía los botones del paso 5; se reinició y funcionan.
  - Paso 6 (D-0044): el motor toma el footage de la carpeta del destino, acepta música por video en la P1 y saca miniaturas; todo archivo del plan, dentro de su carpeta (E-0029). Motor 134 de 134, golden idénticas.
- 2026-11-05, 09:11–10:07 (Antigravity / Gemini). Agentes: ANBU 4 pruebas primero y 2 sabotajes vistos fallar (pasos 3, 4 y 5); ANBU 7 APROBADO con avisos (1.ª vuelta, paso 5) y APROBADO (2.ª vuelta); ANBU 9 DEVUELTO y APROBADO en pasos 3–4 y paso 5; Kakashi DEVUELTO y APROBADO en pasos 3–4 y paso 5.
  - Paso 3 construido y aprobado: `src/shared/cola.ts`, `src/main/cola/cola.ts` y `tests/cola.test.ts` (un video a la vez, sigue con el siguiente si uno falla, guarda `cola.json` tras cada cambio, conserva copias `.danado` sin pisar anteriores incluso en archivos vacíos, reanuda o deja interrumpidos según D-0042 y gestiona el bloqueo de suspensión).
  - Paso 4 construido y aprobado: `src/main/cola/etapas.ts` (`creadorNoDisponible`, validación léxica y `realpathSync` de carpetas en `Videos/`, `work/` y `sources`), `src/main/cola/bloqueoSuspension.ts` (`powerSaveBlocker` con `prevent-app-suspension`), puente IPC `cola:*` en `index.ts` y `preload/index.ts`, exclusión mutua entre render manual, cola y cambio de carpeta.
  - Paso 5 construido y aprobado: `src/shared/nuevoVideo.ts`, `src/main/plantillas/plantillas.ts`, `src/main/carpeta/nuevoVideoDisco.ts`, pantallas `NuevoVideo.tsx`, `Cola.tsx`, `VideosListos.tsx` y `Proyectos.tsx`, resolución de rutas arrastradas con `webUtils.getPathForFile`, campo `material` en `templates/plantilla-1/template.json` y `templates/plantilla-2/template.json`, y pruebas `tests/nuevoVideo.test.ts` y `tests/plantillas.test.ts`. 241 pruebas de la app en verde.

## Próximos pasos
1. **Terminar la fase 1 (motor de render)** — objetivo de Gregory del 2026-11-06: demás hallazgos de ANBU 10 (`titleStyle.ts`, `secrets.ts`, `pipelineRunner.ts`), `.prettierignore` y saltos de línea, textos fijos de las recetas (B3 de ANBU 5) y el área de reserva del logo (D3). La P3 espera los clips de Cristian (de viaje).
2. **Arreglar la compilación (E-0030):** con el «sí» de Gregory, `npm ci` (mismas versiones del `package-lock.json`) y `npm run build`.
3. **Pasos 8 a 10:** edición de la asesora, panel de edición en React (boceto C) y exportación. Después, el 11 (resto de pantallas) y el 12 (prueba guiada con Gregory y luego automática).
4. **Resto de la fase 1:** demás hallazgos de ANBU 10 (`titleStyle.ts`, `secrets.ts`, `pipelineRunner.ts`, `.prettierignore`), la P3, el área de reserva del logo (D3) y los textos fijos de las recetas (aviso B3 de ANBU 5).
5. **Fase 2 (IA):** adaptador de NVIDIA en `AIEngine`; clasificación, guion y lectura del PDF por la IA; quitar del código los datos de Japón; probar con otro tour; prueba final con Claude.

## Bloqueos
- Para cerrar la fase 2: la clave de Anthropic del cliente (D-0036; las pruebas intermedias van con NVIDIA).
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- Carpeta `.vscode/`: ¿fuera de GitHub para siempre?
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0015 (fases 1 y 2): falta toda la IA real.
- La fase 2 de la app sigue fijada a Japón P1 en `src/main/pipeline/` y `src/main/ai/` (desconectados de la ventana en el paso 1); se rehacen en la fase 2.
- E-0027: fallo suelto sin reproducir en `test_marca.py`.
- E-0030: `npm run build` falla en esta PC (falta `@rollup/rollup-win32-x64-msvc`).
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest engine/tests`: 134 en verde, 0 saltadas (2026-11-05 tarde), con las golden de P1 y P2 y la prueba del logo.
- `node --test` (`apps/desktop`): 298 en verde, 0 saltadas (2026-11-06).
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan pero no comprueban la IA (E-0015).
- `ruff check engine` y `npm run typecheck`: sin errores. `npm run build`: **falla** (E-0030, no es del código).

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle: `docs/PLAN_IMPLEMENTACION.md`; planes de tarea: `docs/planes/`)
- Interfaz aprobada: `docs/bocetos/2026-11-04-interfaz/boceto-c.html` · referencia: `docs/referencias/interfaz/` · mapa: `docs/diagramas/mapa-de-la-app.html`
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md` y `templates/_marca/bvt/brand.json`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
- **Lección para el método (2026-11-04):** `/iniciar-sesion` debe traer el cerebro de GitHub **antes** de mirar el estado de los agentes; en la mañana casi se propuso construir agentes que ya existían (E-0022).
- **Lección para el método (2026-11-04, tarde):** cuando Gregory alterna Claude y Gemini en la misma sesión, la otra herramienta puede dar la sesión por «cerrada» y escribir decisiones que luego cambian (dejó el boceto B elegido y un diario con cifras inexactas). Al retomar, revisar `git status` y lo que cambió en la bitácora antes de seguir.
- **Uso real de agentes (2026-11-05, mañana):** en los Pasos 3 y 4, ANBU 9 detectó que un `cola.json` vacío de 0 bytes no guardaba `.danado`, que un segundo archivo dañado pisaría el `.danado` anterior y que `validarArchivoDentroDeCarpeta` tocaba el disco antes del chequeo léxico; Kakashi detectó que tras cerrar la app (`detenerPorCierre`), al reabrir con D-0042 (`reanudarAlAbrir: true`), `cargarDesdeDisco` no retomaba los elementos guardados como `'interrumpido'`, además de la carrera entre `engine:render` manual y la cola. Todos quedaron corregidos y probados antes de aprobar.
- **D-0031 (método):** los agentes del cerebro se instalan solos en `~/.claude/agents/`; falta llevarlo al kit del método y a `/iniciar-sesion`.
- Historia: `docs/bitacora/historia.md`
