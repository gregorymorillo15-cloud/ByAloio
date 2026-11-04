# Estado del proyecto

_Última actualización: 2026-11-04 15:30 · por: cierre de sesión de Claude Code_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primero para Cristian, de Best Vacations Tours (BVT); después se estandariza para venderla a otras agencias. Windows y Mac (D-0036).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~88 %.** Hechos: P1 y P2 iguales a las aprobadas (test golden), marca desde `brand.json` (D-0032), botón probado por Gregory con P1 y P2, app sin las fallas graves de los exámenes (E-0023). Faltan los hallazgos de ANBU 10 (dos críticos en `engineClient.ts`), la P3 y el área de reserva del logo (D3).
    - **Fase 2 (IA): reabierta** (E-0015).
    - **Fase 4 (interfaz): aspecto aprobado por Gregory** (boceto C, ronda 3, D-0037). Falta construirla en React.
- **Semáforo:** amarillo · el motor y la app tienen pruebas reales (90 + 36) y el aspecto de la interfaz está aprobado; la IA (fase 2) sigue por rehacer (E-0015).
- **Esperando del cliente:** nada
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI (motor, tipos y pruebas de la app). Compila sin errores.
- **Fase 1, P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden la compara con `referencia/plantilla-1-v4/` (fotogramas, subtítulos idénticos, LUFS por pieza ±0,5, cortes ±1, logo igual al aprobado). Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan. Las golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **Fase 1, marca (D-0032):** colores, fuentes, textos y logo de BVT salen de `brand.json`; las plantillas los piden con «marca:<token>».
- **App (E-0018, E-0023):** el botón de render pide la carpeta del video. Un `project.json` dañado ya no se pisa; guardado atómico; ventana con `sandbox: true`, enlaces filtrados y navegación fuera de la app bloqueada. 36 pruebas con `node --test`. **Probado por Gregory con la app abierta:** P2 (2026-11-03) y P1 (2026-11-04, antes y después de `sandbox`), idénticas a las aprobadas.
- **Interfaz aprobada (D-0033, D-0034, D-0037):** `docs/bocetos/2026-11-04-interfaz/boceto-c.html` (ronda 3), a semejanza de la referencia `docs/referencias/interfaz/2026-11-04-editor-referencia.png` con los colores de BVT y datos reales de Japón P1. Los bocetos A, B y la versión de Gemini del C quedan como referencia.
- **Mapa de la app (ANBU 2):** `docs/diagramas/mapa-de-la-app.html`, con el recorrido de la asesora, las 10 áreas y el estado de cada función.
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión; 15 aprobados en esta PC.
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. Clasificación, guion, lectura del PDF y `AIEngine` por rehacer (E-0015).
- **Plantillas oficiales:** P1 v1.5 (Japón v4; dos tomas provisionales: «hoteles top» y «guías») y P2 v1.5.
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-11-04, 11:46–15:30 (Claude Code; de 12:41 a 14:35 Gregory siguió con Gemini). Agentes: ANBU 4 pruebas primero; ANBU 10 auditoría (15 hallazgos); ANBU 7 APROBADO (código) y DEVUELTO (boceto, ronda 1); ANBU 9 APROBADO; Kakashi APROBADO; Ging APROBADO con condiciones; ANBU 2 mapa de la app.
  - E-0023: proyecto dañado que ya no se pisa, guardado atómico, `sandbox`, enlaces y navegación protegidos, primeras pruebas de la app, también en CI.
  - Interfaz: Gemini hizo 3 bocetos; Gregory eligió el C y Claude lo rehízo en tres rondas hasta la aprobación (D-0037).
  - Respuestas de Gregory: siempre video, nunca fotos (D-0035); para quién, plataformas, clave de IA, carpeta de trabajo, permisos de la asesora y crear plantillas en la app (D-0036).
  - E-0024: la compilación falló en el cierre por un archivo borrado en `node_modules`; restaurado.

## Próximos pasos
1. **Arreglos críticos de ANBU 10** en `apps/desktop/src/main/engine/engineClient.ts`: rechazar las peticiones si el motor se cae o se cuelga (con tiempo límite) y avisar claro si falta el motor en una PC nueva. Pruebas primero (ANBU 4).
2. **Construir la interfaz aprobada en React** (`apps/desktop/`), igual que el boceto C ronda 3, con la carpeta de trabajo de D-0036 (una carpeta por destino, clips de la asesora y música). Plan con ANBU 1; revisión con ANBU 7; prueba de usuario con ANBU 13.
3. **Resto de la fase 1:** demás hallazgos de ANBU 10 (`titleStyle.ts`, `secrets.ts`, `settings.ts`, `pipelineRunner.ts`, `.prettierignore`), la P3, el área de reserva del logo (D3) y los textos fijos de las recetas (aviso B3 de ANBU 5).
4. **Fase 2 (IA):** adaptador de NVIDIA en `AIEngine`; clasificación, guion y lectura del PDF por la IA; quitar del código los datos de Japón, el WhatsApp de BVT y los colores del prompt `titleStyle.md`; cambiar el modelo retirado; probar con otro tour; prueba final con Claude.
5. P1 v4: cambiar las tomas provisionales cuando Gregory baje de Envato la habitación de ryokan.

## Bloqueos
- Para cerrar la fase 2: la clave de Anthropic del cliente (D-0036; las pruebas intermedias van con NVIDIA).
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- Música con licencia: ¿quién arma la biblioteca de música?
- ¿Se juntan en una sola pantalla las pantallas separadas del plan (clips, guion, footage, textos), como en el boceto?
- ¿Se rehace Japón P2 aprobado sin la foto de Arashiyama (D-0035)?
- Carpeta `.vscode/`: ¿fuera de GitHub para siempre?
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Logo en la app: ¿hay versión horizontal en el Drive del cliente? (el brandbook pide 147 × 39 px como mínimo).
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0015 (fases 1 y 2): falta toda la IA real.
- La fase 2 de la app sigue fijada a Japón P1 y escribe en `work/proyectos/japon-fase2` al usarla (E-0015, E-0020); se rehace en la fase 2.
- ANBU 10: si el motor se cae, la app se queda colgada sin aviso (crítico, próximo paso 1).
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest`: 90 en verde, 0 saltadas (cierre 2026-11-04 15:16: 142,7 s), con las golden de P1 y P2 y la prueba del logo.
- `node --test` (`apps/desktop`): 36 en verde. Sabotajes: deshacer los arreglos hace fallar 6 y 3 pruebas.
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan pero no comprueban la IA (E-0015).
- `ruff`, `npm run typecheck` y `npm run build`: sin errores en el cierre (la compilación, tras restaurar la pieza de E-0024).

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle: `docs/PLAN_IMPLEMENTACION.md`; planes de tarea: `docs/planes/`)
- Interfaz aprobada: `docs/bocetos/2026-11-04-interfaz/boceto-c.html` · referencia: `docs/referencias/interfaz/` · mapa: `docs/diagramas/mapa-de-la-app.html`
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md` y `templates/_marca/bvt/brand.json`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
- **Lección para el método (2026-11-04):** `/iniciar-sesion` debe traer el cerebro de GitHub **antes** de mirar el estado de los agentes; en la mañana casi se propuso construir agentes que ya existían (E-0022).
- **Lección para el método (2026-11-04, tarde):** cuando Gregory alterna Claude y Gemini en la misma sesión, la otra herramienta puede dar la sesión por «cerrada» y escribir decisiones que luego cambian (dejó el boceto B elegido y un diario con cifras inexactas). Al retomar, revisar `git status` y lo que cambió en la bitácora antes de seguir.
- **Uso real de agentes (2026-11-04, tarde):** ANBU 9 halló un hueco que nadie buscaba (una página externa dentro de la ventana con acceso a las claves); ANBU 7 devolvió el boceto con 9 arreglos que lo hicieron profesional; ANBU 2 armó el mapa de la app y vio dos contradicciones entre documentos (fotos con zoom y quién descarga de Artlist y Envato); Ging decidió el camino en limpio en un minuto. Gregory preguntó qué agente tiene buenas skills para diseño: hoy no hay un agente que diseñe, solo que revisa (ANBU 7) y prueba (ANBU 13). Valorar si hace falta uno.
- **D-0031 (método):** los agentes del cerebro se instalan solos en `~/.claude/agents/`; falta llevarlo al kit del método y a `/iniciar-sesion`.
- Historia: `docs/bitacora/historia.md`
