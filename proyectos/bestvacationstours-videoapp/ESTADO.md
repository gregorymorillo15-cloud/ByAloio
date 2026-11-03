# Estado del proyecto

_Última actualización: 2026-11-03 15:20 · por: cierre de sesión de Claude Code_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primer cliente: Best Vacations Tours (BVT).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~50 %.** La P1 renderiza de verdad y pasa el test golden; faltan la P2 en el motor, el botón de la app y la marca desde `brand.json`.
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

## Próximos pasos
1. **Gregory elige el orden:**
   - **P2 en el motor:** fixture de un video de la P2 del carril B que salga igual a su prueba. Cierra el «Terminado significa» de la fase 1.
   - **Interfaz tipo editor** (D-0028): capturas de Drift como referencia y 2 o 3 bocetos con la marca de BVT para elegir.
2. Fase 1: comprobar el botón «Render de prueba» abriendo la app (`npm run dev`) y la marca desde `brand.json`.
3. Fase 2:
   - adaptador de NVIDIA (con visión) en `AIEngine`;
   - clasificación, guion y lectura del PDF hechos por la IA;
   - quitar del código los datos de Japón (`classify.py`, `script_builder.py`, `tour_ingest.py`, `App.tsx` e `index.ts`);
   - cambiar el modelo retirado;
   - probar con un tour distinto al de Japón;
   - la prueba final, con Claude.
4. P1 v4: cambiar las tomas provisionales cuando Gregory baje de Envato la habitación de ryokan («Room in traditional Japanese hotel…», BlackBoxGuild).

## Bloqueos
- Para cerrar la fase 2: la clave de Anthropic (las pruebas intermedias van con NVIDIA).
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- Orden de la próxima sesión: P2 en el motor o bocetos de la interfaz.
- Borrar las ramas viejas `trabajo/2026-11-03-1240` y `trabajo/2026-11-03-1325`, que ya están unidas.
- Carpeta `.vscode/`: ¿fuera de GitHub para siempre?
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): conseguir licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- ¿App solo para ALOIO o para vender a agencias? ¿Windows, Mac o ambos?
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0015 (fases 1 y 2): avanzado; falta la P2 en el motor y toda la IA real.
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest`: 16 pruebas en verde (2026-11-03 15:18), incluido el golden de render de la P1. Tarda ~55 s porque renderiza el video completo. En GitHub se salta porque no tiene el material del cliente, y lo dice.
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan, pero no comprueban la IA (E-0015). Se rehacen con la fase 2.
- `ruff`, `npm run typecheck` y `npm run build`: sin errores.

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle por fase: `docs/PLAN_IMPLEMENTACION.md`)
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md`
- Referencias del test golden: `referencia/plantilla-1-v4/`
- Historia: `docs/bitacora/historia.md`
