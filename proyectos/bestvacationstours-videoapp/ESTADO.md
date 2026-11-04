# Estado del proyecto

_Última actualización: 2026-11-04 11:35 · por: cierre de sesión de Claude Code_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primer cliente: Best Vacations Tours (BVT).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~85 %.** Hechos: la P1 y la P2 renderizan de verdad y salen iguales a las aprobadas (test golden); la marca sale de `brand.json` (D-0032); el botón de la app está probado por Gregory con la P1 y la P2. Faltan la P3 y el área de reserva del logo (D3).
    - **Fase 2 (IA): reabierta** (E-0015).
- **Semáforo:** amarillo · la fase 1 avanza con pruebas reales (P1 y P2 idénticas a las aprobadas, marca fuera del código); la fase 2 (IA) sigue por rehacer (E-0015).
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
- **App:** el botón de render pide la carpeta del video; se quitó una simulación de éxito falsa (E-0018). **Probado por Gregory con la app abierta:** la P2 (2026-11-03) y la P1 (2026-11-04) salen idénticas a las aprobadas (SSIM 1,0).
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión, en cualquier proyecto (programa en `~/.claude/hooks/aloio-agentes.mjs`, enganchado por Gregory). Solo se instala la versión de cada ficha que Gregory aprobó; desde el 2026-11-04, 15 agentes aprobados en esta PC.
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. La clasificación, el guion, la lectura del PDF y `AIEngine` están por rehacer (E-0015).
- **Plantillas oficiales:**
  - **P1 v1.5:** Japón v4, aprobada por Gregory. Quedan dos tomas provisionales: «hoteles top» y «guías».
  - **P2 v1.5.**
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, con modelos con visión. Autorizada solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-11-04, 10:12–11:35 con Claude (agentes: ANBU 1 plan; ANBU 4 pruebas primero y sabotajes, 1 hueco; ANBU 5 APROBADO con 9 avisos; Kakashi APROBADO):
  - los 9 agentes que faltaban ya estaban construidos en el cerebro (D-0176 del cerebro); con el «sí» de Gregory se aprobaron e instalaron en la PC (15 agentes);
  - plan de la marca (`docs/planes/2026-11-04-marca-desde-brand-json.md`), con las respuestas de Gregory: D1-a, D2 sí, D3-b, D4 sí;
  - pruebas escritas antes del cambio: huellas de los subtítulos completos (en verde) y 42 en rojo;
  - la marca sale de `brand.json` (D-0032): tokens de video, «marca:<token>» en las plantillas, textos en la plantilla, kicker obligatorio (añadido al EDL de Japón con el mismo texto), logo desde la marca, copia de `plantilla-1/brand` borrada, `nombre_archivo_seguro` común, recetas adaptadas, esquemas, `BRANDBOOK.md` y `PLANTILLAS.md` al día;
  - avisos de ANBU 5 corregidos con pruebas (M1–M3, B1, B4, B5) y rutas de `brand.json` bloqueadas fuera de su carpeta;
  - 7 sabotajes: ninguna prueba de imagen veía un cambio de logo (E-0021); se añadió `test_logo_igual_al_aprobado`;
  - Gregory probó el botón con la P1 (carpeta `prueba-boton-p1`, fuera del repositorio): idéntico al aprobado (SSIM 1,0).

## Próximos pasos
1. **Interfaz tipo editor (opción A, D-0028):** capturas de Drift como referencia y 2 o 3 bocetos con la marca de BVT para elegir. Los agentes ya están instalados: Ging + Dwun (estructura de Drift en limpio, sin romper su licencia GPL-3), ANBU 7 y ANBU 13.
2. **Fase 1:**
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
- `pytest`: 90 en verde, 0 saltadas, en la revisión de Kakashi (2026-11-04). Cierre (2026-11-04 11:30): 90 en verde, 0 saltadas, 168,7 s. Incluye los golden de render de la P1 y la P2 (renderizan los dos videos) y la nueva prueba del logo. En GitHub se saltan las que necesitan el material del cliente, y lo dicen. Sabotajes comprobados: subtítulos, imagen en espejo, un tramo de voz, toda la voz +3 dB y los 7 de hoy (entre ellos, otro logo: SSIM 0,547).
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan, pero no comprueban la IA (E-0015). Se rehacen con la fase 2.
- `ruff`, `npm run typecheck` y `npm run build`: sin errores en el cierre (2026-11-04 11:30).

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle por fase: `docs/PLAN_IMPLEMENTACION.md`; planes de tarea: `docs/planes/`)
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md` y `templates/_marca/bvt/brand.json`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
- **Lección para el método (2026-11-04):** `/iniciar-sesion` debe traer el cerebro de GitHub **antes** de mirar el estado de los agentes. Hoy el arranque mostró la copia del día anterior y casi se propuso construir agentes que ya existían (D-0176 del cerebro); lo detectó Gregory.
- **Agentes de Reels Studio:** construidos en el cerebro (D-0176) y aprobados en esta PC el 2026-11-04 (15 agentes). Siguen sin hacer falta para Reels Studio ANBU 6 (FastAPI) ni ANBU 14 (SEO).
- **D-0031 (método):** los agentes del cerebro se instalan solos en `~/.claude/agents/` al abrir cualquier sesión (`~/.claude/hooks/aloio-agentes.mjs`, enganchado por Gregory en su configuración general). Sustituye la copia por proyecto de D-0038 en lo que toca a los agentes. Hay que llevarlo al kit del método y a `/iniciar-sesion` (paso 6b: usar los agentes de verdad, no solo nombrarlos). Lo pidió Gregory: «así sabremos si nuestros agentes con sus skills son valiosos o no».
- **Uso real de agentes (2026-11-04):**
  - ANBU 4 encontró un hueco real: ninguna prueba de imagen veía un cambio de logo (E-0021). Lo ejecutó la sesión, no Kakashi.
  - ANBU 5 dio avisos útiles, como el de las rutas «../» que salían de la carpeta de la marca.
  - Kakashi detectó que faltaban el PLAN y el ESTADO al día y que había que mirar los MP4, no solo las pruebas.
- **Uso real de agentes (2026-11-03):** ANBU 5 (DEVUELTO, 12 hallazgos útiles), ANBU 4 (encontró una prueba ciega que nadie había visto), Kakashi (APROBADO) y ANBU 9 (DEVOLVIÓ el programa de agentes con 3 fallos reales comprobados; corregidos).
- Historia: `docs/bitacora/historia.md`
