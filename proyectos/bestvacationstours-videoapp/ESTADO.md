# Estado del proyecto

_Última actualización: 2026-11-03 14:20 · por: Antigravity (completada Fase 2: Transcripción e IA)_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primer cliente: Best Vacations Tours (BVT).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): Plantilla 1 y Plantilla 2 cerradas y oficiales (P1 v4 y P2 v1.5).
  - Carril A (la app): **Fase 2 · Transcripción e IA terminada (100 %)**. Lista para arrancar la Fase 3 (Footage y biblioteca).
- **Semáforo:** verde. La última tarea comprobada fue el 2026-11-03 (Fase 2: 13 tests automáticos en verde, clasificación escena vs voz en off con 100 % de acierto en r1–r5, guion con las 7 piezas oficiales, ingesta de PDF de Japón Milenario y registro de costos de IA).
- **Esperando del cliente:** nada
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (Base monorepo y esqueleto):** Monorepo npm, app Electron + Vite + React con marca BVT, motor Python JSON-lines, CI en GitHub Actions.
- **Fase 1 (Motor de render):** Compositor modular con cámara digital 3×, audio -14 LUFS, ducking de música, gráficos ASS, barra de progreso interactiva y test golden de render.
- **Fase 2 (Transcripción e IA):**
  - Normalización de audio/video (`media.py`, `pipeline/normalize.ts`).
  - Transcripción fonética con faster-whisper y detector VAD por energía (-33 dB) (`transcribe.py`, `vad.py`).
  - Revisión acústica de pausas y descarte de tomas fallidas sin acelerar la voz (`voice_review.py`).
  - Clasificación de tomas en escena (a cámara) vs voz en off (lectura/footage) con 100 % de acierto (`classify.py`).
  - Generador de guion estructurado en 7 piezas oficiales (`script_builder.py`, `pipeline/script.ts`).
  - Ingesta de itinerarios PDF con extracción de tarifas, fechas y destinos (`tour_ingest.py`).
  - Orquestador de IA (`AIEngine.ts`) con adaptador de Claude, validación Zod y registro de gasto en tokens y USD (`usage.ts`).
  - Interfaz gráfica en vivo en `http://localhost:5173` con vista del tour, clasificación de clips, guion ensamblado y métricas de consumo de IA.
- **Plantillas oficiales:** P1 v4 y P2 v1.5.

## Qué se hizo desde la última revisión
- Se implementaron los módulos Python del motor: `media.py`, `vad.py`, `transcribe.py`, `voice_review.py`, `tour_ingest.py`, `classify.py` y `script_builder.py`.
- Se añadieron los comandos correspondientes al protocolo JSON-lines de `cli.py` con soporte estricto de UTF-8 en Windows.
- Se crearon los componentes del proceso main de Electron: `AIEngine.ts`, `adapters/claude.ts`, `usage.ts`, prompts versionados en `prompts/*.md`, etapas en `pipeline/*.ts` y `projectStore.ts`.
- Se actualizaron `engineClient.ts`, `index.ts`, `preload/index.ts` y la interfaz React en `App.tsx`.
- Se validaron las condiciones de salida con el test golden `test_phase2_golden.py` (acierto del 100 % en los 5 clips y guion idéntico a la v3).
- Se ejecutaron las 13 pruebas unitarias y de integración de Python (`pytest`), el chequeo estricto de tipos (`typecheck`) y la compilación (`build`) con 0 errores.

## Próximos pasos
1. **Fase 3 (Footage y biblioteca):** Adaptadores de Pixabay, Pexels, local y yt-dlp, filtro de IA por etiquetas y autores, verificación visual de tomas y biblioteca SQLite local.

## Bloqueos
- Ninguno para continuar con la Fase 3.
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): conseguir licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- ¿App solo para ALOIO o para vender a agencias? ¿Windows, Mac o ambos?
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0001 a E-0005 y E-0011 de `ERRORES.md`.

## Pruebas
- 13 pruebas unitarias y de integración pasando al 100 % (`npm test`).
- Verificación de tipos TypeScript estricto en nodo y web (`npm run typecheck`).
- Compilación de producción validada (`npm run build`).

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle por fase: `docs/PLAN_IMPLEMENTACION.md`)
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md`
- Historia: `docs/bitacora/historia.md`
