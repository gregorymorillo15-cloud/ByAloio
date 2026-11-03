# Estado del proyecto

_Última actualización: 2026-11-03 16:01 · por: sesión de Claude Code (P2 en el motor)_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primer cliente: Best Vacations Tours (BVT).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~75 %.** La P1 y la P2 renderizan de verdad y salen iguales a las aprobadas (test golden). Faltan: probar el botón con la app abierta, la marca desde `brand.json` y la P3.
    - **Fase 2 (IA): reabierta** (E-0015).
- **Semáforo:** amarillo · las fases 1 y 2 se habían dado por terminadas sin estarlo (E-0015); la 1 avanza con pruebas reales y la 2 está por rehacer.
- **Esperando del cliente:** nada
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI. Compila sin errores.
- **Fase 1 (motor de render), P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden lo compara con `referencia/plantilla-1-v4/`:
  - fotogramas;
  - subtítulos idénticos;
  - LUFS por pieza ±0,5;
  - cortes ±1.

  Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** el motor renderiza la P2 y Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan del video. Las dos golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **App:** el botón de render pide la carpeta del video; se quitó una simulación de éxito falsa (E-0018). Falta probarlo con la app abierta.
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión, en cualquier proyecto (programa en `~/.claude/hooks/aloio-agentes.mjs`, enganchado por Gregory).
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. La clasificación, el guion, la lectura del PDF y `AIEngine` están por rehacer (E-0015).
- **Plantillas oficiales:**
  - **P1 v1.5:** Japón v4, aprobada por Gregory. Quedan dos tomas provisionales: «hoteles top» y «guías».
  - **P2 v1.5.**
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, con modelos con visión. Autorizada solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- Mañana: método ALOIO v4; clips r1–r5 recuperados (E-0011); P1 v4 de Japón montada con las transiciones y sonidos de la P2.
- Tarde con Gemini/Antigravity: fases 0, 1 y 2 marcadas como terminadas.
- 14:40–15:20 con Claude:
  - revisión: fases 1 y 2 reabiertas (E-0015, D-0026);
  - NVIDIA para pruebas (D-0027);
  - motor de render de la P1 real, con test golden;
  - plantilla 1 a la v1.5 (D-0029);
  - logo sin pérdida de fotogramas (E-0016);
  - decisión de la interfaz tipo editor (D-0028).
- 15:26–16:01 con Claude (agentes: ANBU 5, ANBU 4, Kakashi APROBADO; ANBU 9 devolvió el programa de agentes y se corrigió):
  - P2 en el motor con su golden (D-0030);
  - prueba de audio que sí ve cambios parejos de voz o música (E-0017);
  - botón de render sin datos fijos ni éxito falso (E-0018);
  - agentes del cerebro disponibles en todos los proyectos (D-0031, E-0019);
  - ramas viejas `trabajo/2026-11-03-1240` y `-1325` borradas con el «sí» de Gregory.

## Próximos pasos
1. **Probar el botón con la app abierta** (`npm run dev`): elegir una copia de la carpeta de Japón P2 y otra de la P1, y ver la barra y el video final.
2. **Interfaz tipo editor** (D-0028): capturas de Drift como referencia y 2 o 3 bocetos con la marca de BVT para elegir. Antes, construir ANBU 7 (revisor de pantallas, «en papel»).
3. Fase 1: la marca desde `brand.json` (sacar del código los textos y colores de BVT de `p1_ass.py` y `p2_ass.py`) y nombres de archivo seguros también en la P1.
4. Fase 2:
   - adaptador de NVIDIA (con visión) en `AIEngine`;
   - clasificación, guion y lectura del PDF hechos por la IA;
   - quitar del código los datos de Japón (`classify.py`, `script_builder.py`, `tour_ingest.py`, `App.tsx` e `index.ts`);
   - cambiar el modelo retirado;
   - probar con un tour distinto al de Japón;
   - la prueba final, con Claude.
5. P1 v4: cambiar las tomas provisionales cuando Gregory baje de Envato la habitación de ryokan («Room in traditional Japanese hotel…», BlackBoxGuild).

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
- E-0015 (fases 1 y 2): avanzado; la P2 ya está en el motor; falta toda la IA real.
- E-0019: hecho y corregido tras la revisión de ANBU 9 (D-0031). Gregory decide si los agentes se instalan solo con una versión aprobada.
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest`: 33 pruebas en verde (2026-11-03 15:55), incluidos los golden de render de la P1 y la P2 (~2 min 16 s, porque renderizan los dos videos). En GitHub se saltan porque no tienen el material del cliente, y lo dicen. Sabotajes comprobados: subtítulos, imagen en espejo, un tramo de voz y toda la voz +3 dB.
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan, pero no comprueban la IA (E-0015). Se rehacen con la fase 2.
- `ruff`, `npm run typecheck` y `npm run build`: sin errores.

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle por fase: `docs/PLAN_IMPLEMENTACION.md`)
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
- **D-0031 (método):** los agentes del cerebro se instalan solos en `~/.claude/agents/` al abrir cualquier sesión (`~/.claude/hooks/aloio-agentes.mjs`, enganchado por Gregory en su configuración general). Sustituye la copia por proyecto de D-0038 en lo que toca a los agentes. Hay que llevarlo al kit del método y a `/iniciar-sesion` (paso 6b: usar los agentes de verdad, no solo nombrarlos). Lo pidió Gregory: «así sabremos si nuestros agentes con sus skills son valiosos o no».
- **Uso real de agentes en esta sesión:** ANBU 5 (DEVUELTO, 12 hallazgos útiles), ANBU 4 (encontró una prueba ciega que nadie había visto), Kakashi (APROBADO) y ANBU 9 (DEVOLVIÓ el programa de agentes con 3 fallos reales comprobados; corregidos).
- Historia: `docs/bitacora/historia.md`
