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
- [x] Ajustes y claves con `safeStorage` (`settings.ts`, `secrets.ts`) (2026-11-03). Desde el 2026-11-06, lista cerrada de claves con tope de tamaño (D-0049), con pruebas y APROBADO por ANBU 9 y por dos revisores en revisión doble
- [x] CI en GitHub Actions (lint + tests de TS y Python) (2026-11-03)

**Terminado significa**: `npm run dev` abre la app; el botón «Probar motor» devuelve la versión del motor y de ffmpeg (con libass); la CI está en verde. (Completado y verificado el 2026-11-03).

### Fase 1 · Motor de render
- [x] Esquemas de plantilla, EDL, proyecto y marca (zod + pydantic) (2026-11-03)
- [x] Piezas, tomas, cámara (zoom a 3×, sin tmix) y audio (-14 LUFS por frase, música con ducking, efectos) · 2026-11-03 (P1; probado con el test golden real)
- [ ] Gráficos ASS de la P1, P2 y P3 y los efectos compartidos · P1 y P2 hechas y probadas el 2026-11-03 (D-0030); falta la P3
- [x] Marca desde `brand.json` (colores, fuentes y reglas del logo) · 2026-11-04 (D-0032): las plantillas nombran la marca con «marca:<token>», sin datos de BVT en el motor; 7 sabotajes vistos fallar y prueba del logo en la imagen (E-0021); APROBADO por Kakashi. Área de reserva del logo (D3) hecha el 2026-11-10: unidad B medida (137 px en el PNG) y comprobada antes de renderizar (ANBU 4: pruebas y sabotajes; ANBU 5: APROBADO con avisos, aplicados)
- [x] Test golden de render · 2026-11-03: P1 (referencia/plantilla-1-v4) y P2 (referencia/plantilla-2-v1.5/japon, Japón v6). Comparan fotogramas, subtítulos, volumen por pieza o tramo, audio restado del aprobado, cortes y fuentes. Se comprobó que fallan con cada sabotaje (E-0017); APROBADO por Kakashi
- [x] App sin fallas silenciosas (hallazgos de los exámenes del cerebro, D-0176) · 2026-11-04 a 2026-11-10: hecho el proyecto dañado que ya no se pisa, guardado atómico, `sandbox`, filtro de enlaces y navegación fuera de la app bloqueada (E-0023; 36 pruebas de la app con `node --test`, APROBADO por ANBU 7, ANBU 9 y Kakashi). Resuelto también todo lo que encontró ANBU 10:
  - ~~crítico: motor que se cae, se cuelga o falta sin aviso (`engineClient.ts`)~~ · hecho 2026-11-04 (E-0025, Kakashi). ~~«no está» frente a «lo bloquea el antivirus o los permisos»~~ y ~~cerrar el árbol de procesos (`taskkill /T` por su ruta completa en Windows, grupo en Mac)~~ · hechos 2026-11-06 con pruebas. ~~comprobar con un render real en Windows que al detener el motor no quedan vivos el lanzador del `.venv` ni ffmpeg~~ · hecho 2026-11-06 por Gregory con la app abierta (P1 detenida a los 29 s: 0 procesos vivos, cola «Interrumpido»). La prueba destapó E-0035 (video a medias en `out/` con nombre de terminado), arreglado en cuatro vueltas y aprobado el 2026-11-10 por ANBU 5, 7, 9 y 10 (D-0050);
  - ~~alto: destino no reconocido recibe en silencio el sello de Japón (`titleStyle.ts`); `secrets.ts` dice «guardado» aunque falle y pisa el archivo si está dañado; el 100 % se avisa antes de terminar (`pipelineRunner.ts`)~~ · hechos 2026-11-06 (E-0033);
  - ~~medio y bajo: progreso sin escucha, líneas rotas del motor, entradas sin comprobar antes de empezar, plan de tomas vacío dado por bueno, datos viejos de etapas posteriores al relanzar (en `project.json`), envío a una ventana cerrada (ya lo comprobaban `index.ts:70` y `:463`)~~ · hechos 2026-11-04 y 2026-11-06. **Para la fase 2:** al relanzar una etapa, borrar o apartar también `work/edl.json`, `work/transcripts/` y `out/` (hoy ningún camino de la app relanza etapas);
  - ~~`npm run format` falla en casi todo~~ · resuelto 2026-11-10 (D-0051, decisión de Gregory): solo la regla para lo nuevo (`.prettierrc`, `.prettierignore`, `.gitattributes` con LF) y `npm run format` revisa solo lo que cambia respecto a `main` (`scripts/formatoNuevo.mjs`); los archivos viejos no se reformatean de una vez.
- [x] Botón «Render de prueba» con progreso en la app · 2026-11-04: pide la carpeta del video y el motor elige P1 o P2 por el plan; probado por Gregory con la app abierta: P2 (2026-11-03) y P1 (2026-11-04, ya con la marca desde `brand.json`), las dos idénticas a las aprobadas (SSIM 1,0; ASS idéntico)

**Terminado significa**: test golden en verde (cortes ±1 fotograma, subtítulos idénticos, LUFS por pieza ±0,5); un fixture de la P2 del carril B sale igual a su video de prueba; ninguna plantilla genera tarjeta final. (Marcada como completada el 2026-11-03 sin cumplirse; reabierta el mismo día, E-0015).

### Fase 2 · Transcripción e IA
- [x] Normalización (proxies a 30 fps, audio mono de 44,1 kHz) (2026-11-03)
- [ ] Transcripción con faster-whisper + VAD (-33 dB) y segunda pasada por frase · reabierta 2026-11-03: el VAD tiene prueba; la transcripción no (E-0015)
- [ ] `AIEngine` con adaptador de Claude y salida validada · reabierta 2026-11-03: nunca llamó a Claude (respuesta simulada) y usa un modelo retirado (E-0015). ANBU 10 (2026-11-04): sin clave responde simulado sin avisar y anota un gasto falso; la clave de `safeStorage` nunca se usa; reintenta errores de red como si fueran de formato y `fetch` no tiene tiempo límite. **2026-11-13 (D-0052):** rehecha en la rama `trabajo/2026-11-13-0835` (diseño de ANBU 2 aprobado por Kakashi, `docs/planes/2026-11-13-conexion-ia.md`): una sola puerta con NVIDIA provisional solo en la app sin empaquetar, adaptador de Claude listo, sin respuestas simuladas, errores en español, tiempo límite y reintentos acotados, botón `ia:probar`; 594 pruebas en verde. ANBU 9 (×2) y ANBU 7 APROBADO con avisos; ANBU 10 DEVUELTO (1 alto, 3 medios). **2026-11-13 (sesión 09:53):** 2.ª a 4.ª vuelta y sección «IA» de Ajustes (D-0053, D-0054); 710 pruebas; ANBU 9, 7 y 10 y Kakashi APROBADO; **prueba real de Gregory con NVIDIA: «Funciona», 51,1 s**; revisión doble devuelta dos veces (la 2.ª por E-0044, abierto). Sin unir a `main` (D-0055). No se marca hasta probarla con Claude (D-0027). **2026-11-13 (D-0056):** E-0044 y E-0045 arreglados, 3.ª revisión doble y Kakashi APROBADO; unida a `main`. Sin `[x]` hasta probar con Claude.
- [ ] Prompts versionados: clasificar, guion, plan de footage, verificar, comentarios, revisar la voz (3b) y elegir el sello (5b) · reabierta 2026-11-03: sin probar con Claude (E-0015)
- [ ] `project.json` como máquina de estados con caché por etapa · reabierta 2026-11-03: sin prueba (E-0015). Desde 2026-11-04 tiene pruebas de lectura y guardado (E-0023) y desde 2026-11-05 se valida con esquema zod de `ProjectState` conservando campos desconocidos (`src/shared/proyecto.ts`, paso 2); falta borrar los datos de las etapas siguientes al relanzar una (ANBU 10)
- [ ] Lectura del documento del tour (PDF) · reabierta 2026-11-03: precio, fechas y WhatsApp de Japón escritos en el código (E-0015)
- [ ] Registro del costo de IA por video · reabierta 2026-11-03: sin llamadas reales que registrar (E-0015)

**Terminado significa**: con los clips de Japón (r1–r5), el guion propuesto coincide con el de la v3 en piezas y orden, y la clasificación escena / voz en off acierta en los 5 clips. (Marcada como completada el 2026-11-03 sin cumplirse: clasifica por el nombre del archivo y el guion de Japón está escrito en el código; reabierta el mismo día, E-0015).

### Fase 3 · Footage y biblioteca
- [ ] `FootageSource` con Pixabay, Pexels, local y yt-dlp
- [ ] Filtro de IA y renders; caché de 24 h
- [ ] Verificación visual (¿real?, ¿del lugar?, confianza)
- [ ] Biblioteca SQLite con fuente y licencia por toma
- [ ] Plan B: pedir el clip al usuario

**Terminado significa**: 3 videos completos sin ninguna toma generada por IA ni de otra ciudad, y cada toma con su licencia registrada.

### Fase 4 · Interfaz completa
- [ ] Pantallas: proyectos, nuevo video, clips, guion, footage, textos, render y control de calidad, biblioteca y ajustes · 2026-11-04: 3 bocetos navegables en `docs/bocetos/2026-11-04-interfaz/` con datos reales de Japón P1 v4; Gregory eligió el Boceto C como base (primero dijo el B) para hacerle arreglos por rondas antes de construirlo en la app (D-0028, D-0033); rondas 1 a 3 del C hechas el mismo día y **aspecto aprobado por Gregory** (D-0037)
  - 2026-11-04 (tarde): flujo de la asesora con **cola de videos** (D-0038); bocetos de Plantillas (aprobado, D-0040), Inicio, Proyectos, Nuevo video, Material (con la ficha del tour), Música, Marca y Ajustes, **todos aprobados** (D-0041); respuestas al plan (D-0042). Plan de construcción en 12 pasos: `docs/planes/2026-11-04-interfaz-react.md` (ANBU 1).
  - **Paso 1 (cimientos) construido y aprobado** (`trabajo/2026-11-04-1535`): armazón de los bocetos con la marca desde `brand.json` (D-0043), sin datos de cliente en la ventana; 163 pruebas de la app en verde. ANBU 7 APROBADO con avisos, ANBU 9 APROBADO (2.ª vuelta), Kakashi APROBADO (2.ª vuelta, tras E-0026 y ampliar `sinDatosDeCliente`) y aspecto confirmado por Gregory.
  - **Paso 2 (carpeta de trabajo, ajustes y videos en disco) construido y aprobado** (`2026-11-05`): `escrituraAtomica.ts`, `carpetaTrabajo.ts` (`Documentos/<NOMBRE_APP>` con `Videos/`, `Música/` y destinos), `settings.ts` con guardado atómico, sin pisar dañados y con lista cerrada de ajustes, `proyecto.ts` (esquema Zod con `.passthrough()`) y `videos.ts` (lectura de `Videos/` e importación de videos ya preparados). 211 pruebas de la app en verde. ANBU 9 APROBADO (2.ª vuelta) y Kakashi APROBADO (2.ª vuelta).
  - **Pasos 3, 4 y 5 (cola, etapas y pantallas Nuevo video, Cola y Videos listos)** construidos el 2026-11-05 con Antigravity/Gemini y aprobados por ANBU 7, ANBU 9 y Kakashi según la bitácora (rama `trabajo/2026-11-05-0911`).
  - **Paso 6 (motor: footage del destino, música por video en la P1, miniatura)** construido el 2026-11-05 (D-0044, E-0029): motor 134 de 134 con las golden idénticas; ANBU 5 y ANBU 9 DEVUELTO y luego APROBADO. Falta el «sí» de Kakashi para unir la rama a `main` (su revisión quedó bloqueada por un permiso en el cierre).
  - [x] **Paso 7 (del plan del video a la línea de tiempo y revisiones de calidad)** construido el 2026-11-05 en `trabajo/2026-11-05-1101` (D-0045): sabotajes vistos fallar (quitar la conservación de campos: 3 fallan; apagar cada regla 2, 3, 11 y 12: falla su prueba). **Revisado el 2026-11-06** (D-0046, E-0032): ANBU 7 APROBADO con avisos; ANBU 9 y ANBU 10 DEVUELTO y APROBADO en la 2.ª vuelta; 298 pruebas de la app en verde y 3 sabotajes más vistos fallar. Lo que queda para los pasos 8 y 9 está en D-0046.
  - [x] **Paso 8 (los cambios de la asesora), terminado** (D-0056, D-0058 a D-0062): historial de deshacer y rehacer (2026-11-13); `cambios.ts` y `guardarPlan.ts` en cinco vueltas (2026-11-18 a 23, rama `trabajo/2026-11-16-1146`): el guardado solo acepta lo que el panel sabe cambiar, con sus mismas reglas, y el motor revisa los textos del tour al empezar. 1059 pruebas de la app y 261 del motor. Quinta vuelta: ANBU 5, ANBU 9 y ANBU 10 APROBADO; Kakashi APROBADO; **unido a `main` el 2026-11-23** con el «sí» de Gregory. Lo que quedó va al paso 9.
  - [ ] **Paso 9 (el panel de edición), plan aprobado** (2026-11-23, Kakashi en la 2.ª revisión; D-0063, D-0064): 17 tramos pequeños en `docs/planes/2026-11-23-paso9-panel.md`, con los arreglos que dejó el paso 8, el aviso de las salidas y el boceto de las piezas nuevas (tramo B) para Gregory. **2 de 17 tramos unidos a `main`** (D-0065): 1a (precio, fecha y cara de la asesora; 2 vueltas) el 2026-11-23 y 1b (tomas, cortes y topes; 4 vueltas, deshacer igual que en `main`) el 2026-11-24, los dos con ANBU 9, ANBU 10 y Kakashi APROBADO; 1150 pruebas de la app. El 2026-11-24 se unieron además el 1c (el panel y el guardado coinciden), el B (boceto de los añadidos, aprobado por Gregory, D-0066) y el 2a (caracteres y textos, dos vueltas): **5 de 17 tramos en `main`**, 1266 pruebas de la app. Después: 2b (2026-11-27), 3 y 5 (2026-11-30): **8 de 18 tramos en `main`** (se añadió el 3b), 1655 pruebas de la app. Siguen E-0064 y el tramo 4. 2026-12-02: tramo 4 y grupo 3b + 4L (D-0074) unidos a `main`: 10 de 18, más la limpieza 4L. **2026-12-03: tramo 6 (el puente del panel) aprobado por Kakashi** en dos vueltas (D-0076), app 1838 y motor 1458 en verde: 11 de 18 (la sesión principal lo une a `main` al cerrar). Quedan los grupos 7 · 8+9 · 10a+10b · 11 · 12.
- [ ] **P4 en la app (D-0070):** el motor la renderiza desde `edl.json` + `template.json` con test golden contra `referencia/plantilla-4-v1/` (sin voz, bloque por tour, collage, títulos de destino dibujados sin Chrome ni la skill) y las pantallas la ofrecen y la muestran. Antes de escribir código: plan de ANBU 1 y diseño de ANBU 2
- [ ] Ajustes por comentarios sobre la vista previa (solo se re-renderiza lo que cambia)

**Terminado significa**: Gregory produce un video completo sin tocar código ni la terminal.

### Fase 5 · Exportación para Meta
- [ ] 9:16, 4:5 y 1:1, regenerando los gráficos para cada lienzo
- [ ] Variantes de ~30 s y ~15 s, ganchos y CTA alternos, con y sin precio
- [ ] Control de la zona segura y hoja de textos del anuncio

**Terminado significa**: el paquete de un tour sube sin advertencias al Administrador de anuncios.

### Fase 6 · Instalador
- [ ] electron-builder + motor con PyInstaller + ffmpeg incluido
- [ ] Whisper se descarga en el primer uso; actualización automática
- [ ] Instalación que no deja la app sin motor (D-0039), obligatorio: un solo instalador con todo dentro (nada se descarga aparte, salvo Whisper); el instalador comprueba cada pieza al terminar y no dice «instalado» si falta algo; revisión del motor cada vez que se abre la app, antes de cargar material o una cola; botón «Reparar»; instalación sin permisos de administrador. Incluye lo pendiente de E-0025: mensaje distinto si el antivirus o los permisos bloquean el motor y, en Windows, cerrar el árbol de procesos (ffmpeg) al detener el motor
- [ ] **Subir Electron (33 → 45) y Vite (5 → 8) antes de este instalador (D-0048, obligatorio):** quita los 5 avisos de `npm audit` del 2026-11-06 (integridad del ASAR de Electron, entre otros). Con su propia revisión de fallos conocidos, pruebas y la app abierta por Gregory.
- [ ] Firma de la app (certificado de Windows y notarización de Mac): **opcional por ahora** (D-0039); Gregory lo saca cuando organice su empresa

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
- [x] **B6** Black Friday · P4 (2026-11-30): aprobada por Cristian «por ahora», **P4 1.0 oficial**; planes en `referencia/plantilla-4-v1/` (D-0068, D-0070). Antes de pautar: licencia de la música y de las fuentes, y el gancho «sin visa» del video 3

**Terminado significa** (por video): Gregory lo aprueba, su EDL queda en `referencia/` y lo aprendido sube la versión del `template.json`.

## Ideas para después (no comprometidas)
- Más plantillas, nuevas a partir de referencias (skill `desmontar-referencia` y generador automático de plantillas, D-0024).
- Subir `captions.y` de la P2 de 1245 a ~1150 por la zona segura de Meta.
- Sombra suave en las cajas de color de la P2.
