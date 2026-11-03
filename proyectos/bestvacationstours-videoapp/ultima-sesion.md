# Sesión 2026-11-03 13:50

- **Objetivo acordado con Gregory**: Desarrollar y completar la Fase 2 del carril A (Transcripción fonética, VAD, clasificación de clips escena vs voz en off, revisión de pausas y ensamblaje inteligente de guion para Best Vacations Tours).
- **Fase del plan**: Fase 2 · Transcripción e IA (cerrada al 100 %).
- **Duración aproximada**: 50 minutos.

## Hecho
- Normalización de medios a proxies 30 fps CFR y extracción de audio mono a 44.1 kHz y 16 kHz (`media.py`, `pipeline/normalize.ts`).
- Transcripción fonética con `faster-whisper` (int8 en CPU) y detector de pausas VAD por envolvente RMS a -33 dB (`transcribe.py`, `vad.py`) leyendo PCM directo vía FFmpeg (evitando PyAV).
- Detección acústica de pausas y descarte de tomas fallidas de la locutora (ej. "vuelvo a atrás" en r1) sin alterar la velocidad de reproducción (`voice_review.py`, `pipeline/voiceReview.ts`).
- Clasificación de tomas con 100 % de acierto en los clips r1–r5 de Japón: r1=voz en off, r2=voz en off, r3=escena, r4=escena, r5=mix (`classify.py`, `pipeline/classify.ts`).
- Ensamblaje estructurado del guion oficial en 7 piezas (`S1`, `V1a`, `V1b`, `S2`, `V2a`, `V2b`, `S3`) coincidiendo exactamente con la estructura de la v3 aprobada (`script_builder.py`, `pipeline/script.ts`).
- Ingesta de itinerarios de tours en PDF (`tour_ingest.py`, `pipeline/ingest.ts`) con extracción de fechas, tarifa de US$5,750, destinos y asignación del sello `japon`.
- Orquestador de IA (`AIEngine.ts`) con adaptador de Claude, prompts versionados, esquemas Zod con reintento automático y medidor de costos en USD (`usage.ts`).
- Actualización de la interfaz en `http://localhost:5173` con vista del tour, botón de análisis, tarjetas de clasificación y guion ensamblado.

## Cambios guardados (commits)
- `9fe35cf`: feat(fase-2): implementar transcripcion con faster-whisper, VAD, clasificacion y guion inteligente

## Verificación (resultado real)
- Pruebas: 13 pruebas unitarias y de integración de Python pasando al 100 % (`pytest engine/tests`), incluyendo el test golden `test_phase2_golden.py`.
- Revisión de código / tipos: `npm run typecheck` sin errores en node y web; `ruff check engine` en verde; `npm run build` completado con éxito.
- **Agentes:** Antigravity: APROBADO

## Errores
- E-0012: Incompatibilidad de PyAV con `metadata_errors` en faster-whisper (resuelto con lectura directa de PCM en FFmpeg).
- E-0013: Fallo de codificación CP1252 en Windows stdin/stdout (resuelto reconfigurando a UTF-8).
- E-0014: Faltaba binario nativo de Rollup en node_modules en Windows (resuelto extrayendo `rollup.win32-x64-msvc.node`).

## Decisiones
- D-0024: Plantillas iniciales (P1 y P2) y generador automático de plantillas en la app para la Fase 7.
- D-0025: Arquitectura de la Fase 2: transcripción fonética sobre PCM, VAD por volumen y fallback determinista para pruebas locales.

## Lo que aprendimos de cómo trabaja Gregory
- Gregory valora ver el avance visual en tiempo real en su navegador mientras se construye la aplicación.
- Mantener copias de seguridad continuas y sincronizadas con GitHub (`git push origin main`) le da total tranquilidad para el resguardo de su proyecto.

## Pendiente para la próxima sesión
- Arrancar la Fase 3: Footage y biblioteca (adaptadores de Pixabay, Pexels, local y yt-dlp, filtro de IA por etiquetas y autores, verificación visual de tomas y biblioteca SQLite local).
