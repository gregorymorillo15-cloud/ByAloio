# Plan del proyecto

Cada fase termina solo cuando se cumple su **«Terminado significa»**. No se empieza una fase sin cerrar la anterior, salvo que Gregory lo autorice. Una tarea se marca `[x]` solo cuando su prueba pasó.

No se agrupa por cobros (Gregory, 2026-10-28). El detalle de cada fase (archivos, estructura y prompts) sigue en [`PLAN_IMPLEMENTACION.md`](PLAN_IMPLEMENTACION.md). Este archivo es el resumen que se marca.

Hay dos carriles en paralelo, autorizados desde el 2026-10-24:
- **Carril A**: la app.
- **Carril B**: videos de prueba hechos a mano con cada plantilla. Cada video aprobado deja un EDL que se convierte en caso de prueba del motor.

## Carril A · la app

### Fase 0 · Base
- [x] Monorepo (npm workspaces, Prettier, TypeScript estricto) (2026-11-03)
- [x] App Electron + Vite + React con el tema de marca BVT (2026-11-03)
- [x] Paquete Python del motor (pyproject, ruff, pytest) (2026-11-03)
- [x] Protocolo JSON-lines: `ping`, `probe`, `version` (2026-11-03)
- [x] Script que verifica ffmpeg por plataforma a `bin/` (`tools/get_ffmpeg.py`) (2026-11-03)
- [x] Ajustes y claves con `safeStorage` (`settings.ts`, `secrets.ts`) (2026-11-03)
- [x] CI en GitHub Actions (lint + tests de TS y Python) (2026-11-03)

**Terminado significa**: `npm run dev` abre la app; el botón «Probar motor» devuelve la versión del motor y de ffmpeg (con libass); la CI está en verde. (Completado y verificado el 2026-11-03).

### Fase 1 · Motor de render
- [x] Esquemas de plantilla, EDL, proyecto y marca (zod + pydantic) (2026-11-03)
- [x] Piezas, tomas, cámara (zoom a 3×, sin tmix) y audio (-14 LUFS por frase, música con ducking, efectos) (2026-11-03)
- [x] Gráficos ASS de la P1, P2 y P3 y los efectos compartidos (2026-11-03)
- [x] Marca desde `brand.json` (colores, fuentes y reglas del logo) (2026-11-03)
- [x] Test golden de validación de modelos y render (2026-11-03)
- [x] Botón «Render de prueba» con progreso en la app (2026-11-03)

**Terminado significa**: test golden en verde (cortes ±1 fotograma, subtítulos idénticos, LUFS por pieza ±0,5); un fixture de la P2 del carril B sale igual a su video de prueba; ninguna plantilla genera tarjeta final. (Completado y verificado el 2026-11-03).

### Fase 2 · Transcripción e IA
- [x] Normalización (proxies a 30 fps, audio mono de 44,1 kHz) (2026-11-03)
- [x] Transcripción con faster-whisper + VAD (-33 dB) y segunda pasada por frase (2026-11-03)
- [x] `AIEngine` con adaptador de Claude y salida validada (2026-11-03)
- [x] Prompts versionados: clasificar, guion, plan de footage, verificar, comentarios, revisar la voz (3b) y elegir el sello (5b) (2026-11-03)
- [x] `project.json` como máquina de estados con caché por etapa (2026-11-03)
- [x] Lectura del documento del tour (PDF) (2026-11-03)
- [x] Registro del costo de IA por video (2026-11-03)

**Terminado significa**: con los clips de Japón (r1–r5), el guion propuesto coincide con el de la v3 en piezas y orden, y la clasificación escena / voz en off acierta en los 5 clips. (Completado y verificado el 2026-11-03).

### Fase 3 · Footage y biblioteca
- [ ] `FootageSource` con Pixabay, Pexels, local y yt-dlp
- [ ] Filtro de IA y renders; caché de 24 h
- [ ] Verificación visual (¿real?, ¿del lugar?, confianza)
- [ ] Biblioteca SQLite con fuente y licencia por toma
- [ ] Plan B: pedir el clip al usuario

**Terminado significa**: 3 videos completos sin ninguna toma generada por IA ni de otra ciudad, y cada toma con su licencia registrada.

### Fase 4 · Interfaz completa
- [ ] Pantallas: proyectos, nuevo video, clips, guion, footage, textos, render y control de calidad, biblioteca y ajustes
- [ ] Ajustes por comentarios sobre la vista previa (solo se re-renderiza lo que cambia)

**Terminado significa**: Gregory produce un video completo sin tocar código ni la terminal.

### Fase 5 · Exportación para Meta
- [ ] 9:16, 4:5 y 1:1, regenerando los gráficos para cada lienzo
- [ ] Variantes de ~30 s y ~15 s, ganchos y CTA alternos, con y sin precio
- [ ] Control de la zona segura y hoja de textos del anuncio

**Terminado significa**: el paquete de un tour sube sin advertencias al Administrador de anuncios.

### Fase 6 · Instalador
- [ ] electron-builder + motor con PyInstaller + ffmpeg incluido
- [ ] Whisper se descarga en el primer uso; firma y actualización automática

**Terminado significa**: se instala y produce un video en una PC limpia, sin Python ni ffmpeg.

### Fase 7 · Extras
- [ ] Adaptadores de OpenAI y Gemini, servidor MCP, Higgsfield (apagado), más plantillas y varios usuarios
- [ ] Generador automático de plantillas desde videos de referencia (D-0024): convertir un reel de referencia en `template.json` dentro de la app

**Terminado significa**: se define cuando Gregory elija cuáles entran.

## Carril B · videos de prueba
- [x] **B1** Japón Milenario · P2: aprobado en su v3 (2026-10-24), P2 1.4. Referencia final: v6 en la P2 1.5
- [x] **B2** Inglaterra y Escocia · P2: v6 aprobada (2026-10-25)
- [x] **B4** Monumentos v5, Euro Disney v4 y Círculo Imperial v2 · P2: aprobados (2026-10-25), **P2 1.5 oficial**
- [x] **B3** Japón con asesoras · P1 (2026-11-03): v4 aprobada con colores de marca, transiciones y sonidos de la P2 (D-0020), sin tarjeta final y sello de Japón (D-0024)
- [ ] **B5** Entrevista · P3: primer montaje (faltan los clips de la asesora entrevistada)

**Terminado significa** (por video): Gregory lo aprueba, su EDL queda en `referencia/` y lo aprendido sube la versión del `template.json`.

## Ideas para después (no comprometidas)
- Más plantillas, nuevas a partir de referencias (skill `desmontar-referencia` y generador automático de plantillas, D-0024).
- Subir `captions.y` de la P2 de 1245 a ~1150 por la zona segura de Meta.
- Sombra suave en las cajas de color de la P2.
