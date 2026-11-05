# Estado del proyecto

_Última actualización: 2026-11-05 08:55 · por: Antigravity / Gemini_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primero para Cristian, de Best Vacations Tours (BVT); después se estandariza para venderla a otras agencias. Windows y Mac (D-0036).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~92 %.** Hechos: P1 y P2 iguales a las aprobadas (test golden), marca desde `brand.json` (D-0032), botón probado por Gregory con P1 y P2, app sin las fallas graves de los exámenes (E-0023) y motor sin esperas eternas en `engineClient.ts` (E-0025). Faltan la P3 y el área de reserva del logo (D3).
    - **Fase 2 (IA): reabierta** (E-0015).
    - **Fase 4 (interfaz): en construcción** (D-0037, D-0040, D-0041; plan en 12 pasos en `docs/planes/2026-11-04-interfaz-react.md`). **Pasos 1 y 2 completados y aprobados** (armazón de los bocetos con la marca desde `brand.json`, carpeta de trabajo en Documentos, ajustes atómicos con lista cerrada y lectura de videos en disco).
- **Semáforo:** amarillo · el motor y la app tienen pruebas reales (90 + 211), el aspecto de todas las pantallas está aprobado y los pasos 1 y 2 de la interfaz están terminados; la IA (fase 2) sigue por rehacer (E-0015).
- **Esperando del cliente:** nada
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI (motor, tipos y pruebas de la app). Compila sin errores.
- **Fase 1, P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden la compara con `referencia/plantilla-1-v4/` (fotogramas, subtítulos idénticos, LUFS por pieza ±0,5, cortes ±1, logo igual al aprobado). Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan. Las golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **Fase 1, marca (D-0032):** colores, fuentes, textos y logo de BVT salen de `brand.json`; las plantillas los piden con «marca:<token>».
- **App (E-0018, E-0023, E-0025):** el botón de render pide la carpeta del video. Un `project.json` dañado ya no se pisa; guardado atómico; ventana con `sandbox: true`, enlaces filtrados y navegación fuera de la app bloqueada. `engineClient.ts` rechaza caídas, cuelgues y motor ausente con mensajes claros en español.
- **Fase 4, Pasos 1 y 2 construidos y aprobados (D-0043):** armazón de los bocetos con colores, letra y logo leídos de `brand.json` (sin exponer rutas de la PC y con comprobación `realpathSync` del logo); carpeta de trabajo en `Documentos/<NOMBRE_APP>` con `Videos/`, `Música/` y carpetas por destino; ajustes con guardado atómico que no pisan archivos dañados y solo aceptan una lista cerrada de claves; lectura de videos en disco validada con Zod (conservando campos desconocidos) e importación de videos ya preparados. 211 pruebas con `node --test`. **Probado por Gregory con la app abierta:** P2 (2026-11-03), P1 (2026-11-04) y el nuevo armazón de la interfaz (2026-11-05).
- **Interfaz aprobada (D-0033, D-0034, D-0037, D-0040, D-0041):** `docs/bocetos/2026-11-04-interfaz/boceto-c.html` (ronda 3) y los bocetos de Plantillas, Inicio, Proyectos (cola y videos listos), Nuevo video, Material, Música, Marca y Ajustes. Plan en 12 pasos: `docs/planes/2026-11-04-interfaz-react.md`.
- **Mapa de la app (ANBU 2):** `docs/diagramas/mapa-de-la-app.html`, con el recorrido de la asesora, las 10 áreas y el estado de cada función.
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión; 15 aprobados en esta PC.
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. Clasificación, guion, lectura del PDF y `AIEngine` por rehacer (E-0015).
- **Plantillas oficiales:** P1 v1.5 (Japón v4; dos tomas provisionales: «hoteles top» y «guías») y P2 v1.5.
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-11-05, 08:32–08:55 (Antigravity / Gemini). Agentes: Kakashi APROBADO (2.ª vuelta, paso 1); ANBU 4 pruebas primero (paso 2); ANBU 9 DEVUELTO (3 hallazgos, paso 2) y APROBADO (2.ª vuelta, paso 2); Kakashi DEVUELTO (2 hallazgos, paso 2) y APROBADO (2.ª vuelta, paso 2).
  - Cierre del Paso 1: ampliada `sinDatosDeCliente.test.ts` a todo el proceso principal y los términos pedidos por Kakashi; confirmado el aspecto de la app y el logo de la barra por Gregory.
  - Paso 2 construido y aprobado: `escrituraAtomica.ts`, `carpetaTrabajo.ts`, `settings.ts` (atómico, sin pisar dañados, lista cerrada y bloqueo de cambio directo de carpeta desde la ventana), `proyecto.ts` (esquema Zod con `.passthrough()`) y `videos.ts` (lectura de `Videos/` e importación de videos ya preparados). 211 pruebas de la app en verde.

## Próximos pasos
1. **Paso 3 del plan de la interfaz (`docs/planes/2026-11-04-interfaz-react.md`):** el núcleo de la cola nocturna en `src/main/cola/cola.ts` y `src/shared/cola.ts` (un video a la vez, sigue con el siguiente si uno falla, guarda `cola.json` tras cada cambio, reanuda o marca interrumpidos según D-0042 y maneja el bloqueo de suspensión), probado sin Electron (`tests/cola.test.ts`).
2. **Pasos 4 y 5 del plan de la interfaz:** conectar la cola a Electron (`etapas.ts`, `powerSaveBlocker`) y construir las pantallas Nuevo video, Cola y Videos listos.
3. **Resto de la fase 1:** demás hallazgos de ANBU 10 (`titleStyle.ts`, `secrets.ts`, `pipelineRunner.ts`, `.prettierignore`), la P3, el área de reserva del logo (D3) y los textos fijos de las recetas (aviso B3 de ANBU 5).
4. **Fase 2 (IA):** adaptador de NVIDIA en `AIEngine`; clasificación, guion y lectura del PDF por la IA; quitar del código los datos de Japón, el WhatsApp de BVT y los colores del prompt `titleStyle.md`; cambiar el modelo retirado; probar con otro tour; prueba final con Claude.
5. P1 v4: cambiar las tomas provisionales cuando Gregory baje de Envato la habitación de ryokan.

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
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest`: 90 en verde, 0 saltadas (cierre 2026-11-04: 90 de 90), con las golden de P1 y P2 y la prueba del logo.
- `node --test` (`apps/desktop`): 211 en verde, 0 saltadas.
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan pero no comprueban la IA (E-0015).
- `ruff`, `npm run typecheck` y `npm run build`: sin errores.

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle: `docs/PLAN_IMPLEMENTACION.md`; planes de tarea: `docs/planes/`)
- Interfaz aprobada: `docs/bocetos/2026-11-04-interfaz/boceto-c.html` · referencia: `docs/referencias/interfaz/` · mapa: `docs/diagramas/mapa-de-la-app.html`
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md` y `templates/_marca/bvt/brand.json`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
- **Lección para el método (2026-11-04):** `/iniciar-sesion` debe traer el cerebro de GitHub **antes** de mirar el estado de los agentes; en la mañana casi se propuso construir agentes que ya existían (E-0022).
- **Lección para el método (2026-11-04, tarde):** cuando Gregory alterna Claude y Gemini en la misma sesión, la otra herramienta puede dar la sesión por «cerrada» y escribir decisiones que luego cambian (dejó el boceto B elegido y un diario con cifras inexactas). Al retomar, revisar `git status` y lo que cambió en la bitácora antes de seguir.
- **Uso real de agentes (2026-11-05, mañana):** ANBU 9 detectó en el Paso 2 que `settings:set` permitía cambiar `carpetaTrabajo` desde la ventana sin pasar por el selector nativo y que `carpeta:abrir-en-pc` podía ejecutar un archivo con `shell.openPath` si no se exigía `isDirectory()`; Kakashi vio que un import de tipos en `src/shared/api.ts` apuntaba a `src/main/project/settings.ts`. Ambos se cerraron y probaron antes de aprobar.
- **D-0031 (método):** los agentes del cerebro se instalan solos en `~/.claude/agents/`; falta llevarlo al kit del método y a `/iniciar-sesion`.
- Historia: `docs/bitacora/historia.md`
