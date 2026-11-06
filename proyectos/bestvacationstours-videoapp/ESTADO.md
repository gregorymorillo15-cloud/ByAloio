# Estado del proyecto

_Última actualización: 2026-11-06 11:58 · por: cierre de sesión de Claude Code_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primero para Cristian, de Best Vacations Tours (BVT); después se estandariza para venderla a otras agencias. Windows y Mac (D-0036).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~95 %.** Hechos:
      - P1 y P2 iguales a las aprobadas (test golden);
      - marca desde `brand.json` (D-0032);
      - botón de render probado por Gregory con P1 y P2;
      - app sin las fallas graves de los exámenes (E-0023);
      - **fallos que no avisan arreglados y aprobados (E-0033, 2026-11-06)**.

      Faltan:
      - la prueba de Gregory con un render real detenido a mitad (que no quede ffmpeg vivo);
      - `npm run format` (`.gitattributes` y `.prettierignore`);
      - los textos fijos de las recetas (B3 de ANBU 5);
      - el área de reserva del logo (D3);
      - la P3, que espera los clips de Cristian.
    - **Fase 2 (IA): reabierta** (E-0015).
    - **Fase 4 (interfaz): en construcción** (D-0037, D-0040, D-0041; plan en 12 pasos en `docs/planes/2026-11-04-interfaz-react.md`). **Pasos 1 a 7 completados y unidos a `main`** (el 7, aprobado por ANBU 7, 9 y 10 y Kakashi el 2026-11-06, D-0046; armazón de los bocetos con la marca desde `brand.json`, carpeta de trabajo en Documentos, ajustes atómicos con lista cerrada, lectura de videos en disco, núcleo de la cola nocturna con `cola.json`, conexión a Electron con `etapas.ts`, `creadorNoDisponible` y `powerSaveBlocker`, y pantallas Nuevo video, Cola y Videos listos con lectura de plantillas desde `templates/*/template.json` y copia segura de material).
- **Semáforo:** amarillo.
  - Bien: el motor y la app tienen pruebas reales (134 + 325), los pasos 1 a 7 de la interfaz están en `main` y la app vuelve a compilar (E-0030 resuelto).
  - Falta: la IA (fase 2) sigue por rehacer (E-0015), y Electron y Vite tienen avisos de seguridad que hay que subir antes de entregar la app (D-0048).
- **Esperando del cliente:** clips de una asesora entrevistada para la P3 (Cristian está de viaje; se pedirán a su vuelta, 2026-11-06)
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI (motor, tipos y pruebas de la app). Compila sin errores.
- **Fase 1, P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden la compara con `referencia/plantilla-1-v4/` (fotogramas, subtítulos idénticos, LUFS por pieza ±0,5, cortes ±1, logo igual al aprobado). Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan. Las golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **Fase 1, marca (D-0032):** colores, fuentes, textos y logo de BVT salen de `brand.json`; las plantillas los piden con «marca:<token>».
- **App (E-0018, E-0023, E-0025):** el botón de render pide la carpeta del video. Un `project.json` dañado ya no se pisa; guardado atómico; ventana con `sandbox: true`, enlaces filtrados y navegación fuera de la app bloqueada. `engineClient.ts` rechaza caídas, cuelgues y motor ausente con mensajes claros en español. Desde el 2026-11-06 (E-0033):
  - distingue «no está» de «lo bloquea el antivirus»;
  - cierra también ffmpeg al detener el motor;
  - las claves y los ajustes no dicen «guardado» si falló y no pisan archivos dañados;
  - la app abre aunque el antivirus bloquee esos archivos.
- **Fase 4, Pasos 1 a 5 construidos y aprobados (D-0042, D-0043):** armazón de los bocetos con colores, letra y logo leídos de `brand.json`; carpeta de trabajo en `Documentos/<NOMBRE_APP>` con `Videos/`, `Música/` y carpetas por destino; ajustes con guardado atómico que no pisan archivos dañados y solo aceptan una lista cerrada de claves; lectura de videos en disco validada con Zod e importación de videos ya preparados; cola nocturna (`cola.ts`) que procesa un video a la vez, sigue con el siguiente si uno falla, guarda `cola.json` tras cada cambio sin pisar dañados, retoma tras cortes o cierres según D-0042 y mantiene la PC despierta con `powerSaveBlocker` (`prevent-app-suspension`); etapas reales (`etapas.ts`), hueco honesto de la IA (`creadorNoDisponible`), lectura de plantillas desde `templates/*/template.json` (`plantillas.ts`), copia segura de material (`nuevoVideoDisco.ts`) y pantallas `NuevoVideo.tsx`, `Cola.tsx` y `VideosListos.tsx`. 241 pruebas con `node --test`. **Probado por Gregory con la app abierta:** P2 (2026-11-03), P1 (2026-11-04) y el nuevo armazón de la interfaz (2026-11-05).
- **Interfaz aprobada (D-0033, D-0034, D-0037, D-0040, D-0041):** `docs/bocetos/2026-11-04-interfaz/boceto-c.html` (ronda 3) y los bocetos de Plantillas, Inicio, Proyectos (cola y videos listos), Nuevo video, Material, Música, Marca y Ajustes. Plan en 12 pasos: `docs/planes/2026-11-04-interfaz-react.md`.
- **Mapa de la app (ANBU 2):** `docs/diagramas/mapa-de-la-app.html`, con el recorrido de la asesora, las 10 áreas y el estado de cada función.
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión; 15 aprobados en esta PC.
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. Clasificación, guion, lectura del PDF y `AIEngine` por rehacer (E-0015).
- **Plantillas oficiales:** P1 v1.5 (Japón v4; dos tomas provisionales: «hoteles top» y «guías») y P2 v1.5.
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-11-06, 10:29–11:58 (Claude Code). Agentes: ANBU 7 APROBADO con avisos; ANBU 9 DEVUELTO y APROBADO (paso 7) y APROBADO con avisos y APROBADO (fase 1); ANBU 10 DEVUELTO y APROBADO (paso 7) y DEVUELTO, DEVUELTO y APROBADO (fase 1); Kakashi DEVUELTO (bitácora) y APROBADO (paso 7) y APROBADO (rama de la fase 1).
  - Paso 7 revisado, arreglado (E-0032, D-0046) y unido a `main`. Kakashi confirmó la unión de los pasos 3 a 6 (`3efea26`).
  - Método ALOIO v5 aplicado (D-0047).
  - E-0030 resuelto: `npm ci` con las mismas versiones; subir Electron y Vite antes del instalador (D-0048).
  - Fase 1: fallos que no avisan arreglados en tres vueltas (E-0033); unido a `main`.
  - La P3 espera a Cristian (de viaje). El mensaje con los clips que hay que pedirle se le dio a Gregory.
- 2026-11-05, 15:44–16:30 (Claude Code). Agentes: ninguno.
  - Se encontró sin cerrar la sesión de las 11:01 (E-0031) y se reconstruyó su diario: unió los pasos 3 a 6 a `main` (`3efea26`) y escribió el paso 7 sin guardarlo.
  - Paso 7 (D-0045): lectura del plan del video sin perder campos (`src/shared/edl/leerEdl.ts`), vista para la línea de tiempo, la lista y la ficha de tomas (`vista.ts`), revisiones de calidad de las reglas 2, 3, 11 y 12 (`revisiones.ts`) y condición de ANBU 9 cumplida (las carpetas las elige el proceso principal). Sabotajes vistos fallar. Se quitó una función repetida en `index.ts`.
  - E-0030: `npm run build` falla por una pieza de rollup que falta en `node_modules` (no es del código).
- 2026-11-05, 10:10–10:55 (Claude Code). Agentes: ANBU 5 DEVUELTO (1 alto, 5 medios) y APROBADO con 2 avisos (corregidos); ANBU 9 DEVUELTO (2 altos, 2 medios) y APROBADO; Kakashi: revisión bloqueada por un permiso.
  - E-0028: la app abierta desde el día anterior no tenía los botones del paso 5; se reinició y funcionan.
  - Paso 6 (D-0044): el motor toma el footage de la carpeta del destino, acepta música por video en la P1 y saca miniaturas; todo archivo del plan, dentro de su carpeta (E-0029). Motor 134 de 134, golden idénticas.

## Próximos pasos
1. **Terminar la fase 1 (motor de render)**, objetivo de Gregory desde el 2026-11-06:
   - **a)** prueba con la app abierta: render real detenido a mitad, comprobando que no queden vivos ni el lanzador del `.venv` ni ffmpeg. Con eso se tacha «App sin fallas silenciosas»;
   - **b)** `npm run format`: `.gitattributes` con un único salto de línea y `.prettierignore` (`out/`, `node_modules/`). Si quedan archivos con otro formato, decir cuántos antes de reformatear;
   - **c)** las recetas de `tools/recetas/` leen de la plantilla los textos fijos y las letras de respaldo (B3 de ANBU 5);
   - **d)** el área de reserva del logo (unidad B del brandbook): medirla, guardarla en `brand.json` y que el motor la compruebe (D3).

   Con cada uno: pruebas primero, sabotaje y revisión de ANBU 5, 7, 9 o 10 según el caso, y el «sí» de Kakashi. La P3 espera los clips de Cristian (de viaje).
2. **Lista cerrada de claves** (si Gregory dice que sí): nombres permitidos y tope de tamaño en `secrets:set` (ANBU 9).
3. **Subir Electron (33 → 45) y Vite (5 → 8)** antes del instalador (D-0048), con revisión de fallos y pruebas.
4. **Después de la fase 1:** footage (fase 3) e interfaz (pasos 8 a 12), según lo dijo Gregory el 2026-11-06. Lo pendiente para los pasos 8 y 9 está en D-0046.
5. **Fase 2 (IA):**
   - adaptador de NVIDIA en `AIEngine`;
   - clasificación, guion y lectura del PDF por la IA;
   - quitar del código los datos de Japón;
   - probar con otro tour y hacer la prueba final con Claude.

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
- ¿Lista cerrada de nombres de clave (Anthropic, NVIDIA, Pexels y Pixabay) con tope de tamaño? (ANBU 9 la recomienda, 2026-11-06).

## Riesgos y errores abiertos
- E-0015 (fases 1 y 2): falta toda la IA real.
- La fase 2 de la app sigue fijada a Japón P1 en `src/main/pipeline/` y `src/main/ai/` (desconectados de la ventana en el paso 1); se rehacen en la fase 2.
- E-0027: fallo suelto sin reproducir en `test_marca.py`.
- D-0048: Electron 33 y Vite 5 tienen 5 avisos de seguridad (3 altos). Son de desarrollo; no se entrega la app hasta subirlos.
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest engine/tests`: 134 en verde, 0 saltadas (2026-11-06), con las golden de P1 y P2 y la prueba del logo.
- `node --test` (`apps/desktop`): 325 en verde, 0 saltadas (2026-11-06; una prueba solo corre en Windows, como la CI).
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan pero no comprueban la IA (E-0015).
- `ruff check engine` y `npm run typecheck`: sin errores. `npm run build`: compila (2026-11-06, E-0030 resuelto). `npm run format`: falla en casi todo (pendiente 1b).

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
- **Lección para el método (2026-11-06):** si una prueba pasa antes de hacer el arreglo, la sospechosa es la prueba. La del árbol de procesos pasaba porque el motor falso era Node, que en Windows cierra solo a sus hijos, y el motor real es Python (E-0033). La regla de «ver fallar la prueba» atrapó un falso verde.
- **Uso real de agentes (2026-11-06):**
  - En el paso 7, ANBU 10 encontró tres revisiones de calidad que daban «bien» sin comprobar: la zona segura sin plantilla, la licencia de Pixabay inventada y la P2 medida con alturas que el motor no usa. ANBU 9 encontró una carpeta de tomas que el motor podía tomar de fuera de la carpeta de trabajo.
  - En la fase 1, ANBU 10 vio que el propio arreglo de las claves podía dejar la app sin ventana. ANBU 9 vio que `taskkill` se buscaba por nombre y que podía cerrar un proceso ajeno.
  - Todo se corrigió con pruebas antes de aprobar (E-0032 y E-0033).
- Historia: `docs/bitacora/historia.md`
