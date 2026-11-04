# Estado del proyecto

_Última actualización: 2026-11-04 14:35 · por: cierre de sesión (iniciada en Claude Code y cerrada en Antigravity / Gemini)_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primer cliente: Best Vacations Tours (BVT).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render y seguridad base): ~88 %.** Hechos: la P1 y la P2 renderizan de verdad y salen iguales a las aprobadas (test golden); la marca sale de `brand.json` (D-0032); el botón de la app está probado por Gregory con la P1 y la P2; guardado atómico de proyectos, sin pisar proyectos dañados, ventana con `sandbox`, filtro de enlaces y bloqueo de navegación fuera de la app con 36 pruebas automáticas (E-0023). Faltan los pendientes de ANBU 10, la P3 y el área de reserva del logo (D3).
    - **Fase 2 (IA): reabierta** (E-0015).
    - **Fase 4 (interfaz tipo editor): en boceto base elegido** (D-0028, D-0033).
- **Semáforo:** amarillo · la fase 1 avanza con pruebas reales (90 del motor + 36 de la app) y ya hay boceto base elegido para la interfaz (`boceto-c.html`, ronda 2); la fase 2 (IA) sigue por rehacer (E-0015).
- **Esperando del cliente:** nada
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI. Compila sin errores.
- **Fase 1 (motor de render), P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden lo compara con `referencia/plantilla-1-v4/`:
  - fotogramas;
  - subtítulos idénticos;
  - LUFS por pieza ±0,5;
  - cortes ±1;
  - logo igual al aprobado (E-0021).

  Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** el motor renderiza la P2 y Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan del video. Las dos golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **Fase 1, marca (D-0032):** los colores, las fuentes, los textos y el logo de BVT salen del perfil `brand.json` (con sus `video_tokens`), no del motor. Las plantillas los piden con «marca:<token>». El perfil se valida y no admite rutas que salgan de su carpeta. Nombres de archivo seguros en la P1.
- **App y seguridad (E-0018, E-0023):** el botón de render pide la carpeta del video; se quitó una simulación de éxito falsa. `ProjectStore` guarda de forma atómica y no pisa un `project.json` dañado o vacío; la ventana corre con `sandbox: true`, filtra enlaces externos (`abrirEnlaceExterno`) y bloquea la navegación fuera de la app (`esNavegacionPropia`). **Probado por Gregory con la app abierta:** la P2 (2026-11-03) y la P1 (2026-11-04, antes y después de `sandbox: true`) salen idénticas a las aprobadas (SSIM 1,0).
- **Bocetos de la interfaz tipo editor (D-0028, D-0033):** 3 bocetos navegables en `docs/bocetos/2026-11-04-interfaz/` (`index.html`, `boceto-a.html`, `boceto-b.html`, `boceto-c.html`) con los datos y las 20 miniaturas reales de Japón Milenario (P1 v4). Gregory eligió primero el B y después el **Boceto C**, que Claude rehízo en dos rondas con la revisión de ANBU 7 (la versión de Gemini queda en `boceto-c-gemini.html`).
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión, en cualquier proyecto (`~/.claude/hooks/aloio-agentes.mjs`). Desde el 2026-11-04, 15 agentes aprobados en esta PC.
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. La clasificación, el guion, la lectura del PDF y `AIEngine` están por rehacer (E-0015).
- **Plantillas oficiales:**
  - **P1 v1.5:** Japón v4, aprobada por Gregory. Quedan dos tomas provisionales: «hoteles top» y «guías».
  - **P2 v1.5.**
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, con modelos con visión. Autorizada solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-11-04, 11:46–14:35 (primera mitad con Claude Code; segunda mitad continuada con Antigravity / Gemini; agentes: ANBU 4 pruebas primero y sabotajes; ANBU 10 auditoría; ANBU 7 APROBADO; ANBU 9 APROBADO; Kakashi APROBADO):
  - arreglo de `E-0023`: `ProjectStore` ya no pisa proyectos dañados, guardado atómico con `.tmp` + `fsync` y reintentos, ventana con `sandbox: true`, enlaces externos filtrados con `abrirEnlaceExterno`, navegación fuera de la app bloqueada con `esNavegacionPropia`, `format` con `--check` y primeras 36 pruebas automáticas de la app con `node --test` (también en CI);
  - Gregory abrió la app de verdad tras activar `sandbox: true` y comprobó que abre normal y el botón de render sigue funcionando con la P1;
  - extracción de datos reales, onda de voz y 20 miniaturas de Japón P1 v4 en `docs/bocetos/2026-11-04-interfaz/` (`datos.js`, `img/`) y guía `framed-sheet` en `.taste-skill/`;
  - construcción de los 3 bocetos interactivos (`boceto-a.html`, `boceto-b.html`, `boceto-c.html`) y el comparador (`index.html`) con la marca oficial de BVT;
  - Gregory revisó los 3 bocetos en el navegador y eligió el B y, al verlos de nuevo, el **Boceto C** («se nota a leguas que fue hecho con IA»): Claude lo rehízo en dos rondas, con ANBU 7 DEVUELTO en la primera y sus 9 arreglos aplicados (`D-0033`).

## Próximos pasos
1. **Interfaz tipo editor:** aspecto aprobado (boceto C ronda 3, D-0037). Siguiente: plan de construcción en React (ANBU 1) con la carpeta de trabajo (D-0036), después de los arreglos críticos de ANBU 10 en `engineClient.ts`.
2. **Fase 1:**
   - pendientes de ANBU 10 en `docs/PLAN.md` (`engineClient.ts`, `titleStyle.ts`, `secrets.ts`, `settings.ts`, `pipelineRunner.ts`, `.prettierignore`);
   - la P3;
   - medir el área de reserva del logo (D3);
   - llevar a la plantilla los textos fijos que aún escriben las recetas del carril B (aviso B3 de ANBU 5).
3. **Fase 2:**
   - adaptador de NVIDIA (con visión) en `AIEngine`;
   - clasificación, guion y lectura del PDF hechos por la IA;
   - quitar del código los datos de Japón (`classify.py`, `script_builder.py`, `tour_ingest.py`, `App.tsx` e `index.ts`);
   - quitar del código el WhatsApp de BVT (`engine/reels_engine/tour_ingest.py`, línea 75) y los colores de BVT del prompt `apps/desktop/src/main/ai/prompts/titleStyle.md` (línea 16): que salgan de la marca;
   - cambiar el modelo retirado;
   - probar con un tour distinto al de Japón;
   - la prueba final, con Claude.
4. P1 v4: cambiar las tomas provisionales cuando Gregory baje de Envato la habitación de ryokan («Room in traditional Japanese hotel…», BlackBoxGuild).

## Bloqueos
- Para cerrar la fase 2: la clave de Anthropic (las pruebas intermedias van con NVIDIA).
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- Arreglos a aplicar sobre el Boceto C (`docs/bocetos/2026-11-04-interfaz/boceto-c.html`), ronda 3.
- Carpeta `.vscode/`: ¿fuera de GitHub para siempre?
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): conseguir licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- ¿App solo para ALOIO o para vender a agencias? ¿Windows, Mac o ambos?
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0015 (fases 1 y 2): avanzado; la P1 y la P2 ya están en el motor y la marca salió del código; falta toda la IA real.
- La fase 2 de la app (Gemini) sigue fijada a Japón P1 y escribe en `work/proyectos/japon-fase2` al usarla (E-0015, E-0020); se rehace en la fase 2.
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest`: 90 en verde, 0 saltadas (cierre 2026-11-04 14:32: 147,7 s). Incluye los golden de render de la P1 y la P2 y la prueba del logo.
- `node --test` (`apps/desktop`): 36 en verde, 0 fallidas (guardado atómico y proyectos dañados, filtro de enlaces `abrirEnlaceExterno`, bloqueo de navegación `esNavegacionPropia`, `sandbox: true` y `format --check`).
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan, pero no comprueban la IA (E-0015). Se rehacen con la fase 2.
- `ruff check engine`, `npm run typecheck` y `npm run build`: sin errores en el cierre (2026-11-04 14:32).

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle por fase: `docs/PLAN_IMPLEMENTACION.md`; planes de tarea: `docs/planes/`)
- Bocetos de la interfaz: `docs/bocetos/2026-11-04-interfaz/` (`index.html`, `boceto-a.html`, `boceto-b.html`, `boceto-c.html`)
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md` y `templates/_marca/bvt/brand.json`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
- **Uso real de agentes (2026-11-04, sesión 11:46):**
  - ANBU 4 escribió las pruebas primero y comprobó con sabotajes que 9 pruebas fallan al deshacer los arreglos de `E-0023`.
  - ANBU 9 halló además del filtro de enlaces que la ventana podía navegar a una página externa que recibiría `window.api`; se bloqueó con `will-navigate` y `will-redirect` (`esNavegacionPropia`).
  - ANBU 10 auditó las fallas silenciosas del resto de la app; sus hallazgos quedaron desglosados en `docs/PLAN.md`.
  - ANBU 7, ANBU 9 y Kakashi dieron APROBADO.
- Historia: `docs/bitacora/historia.md`
