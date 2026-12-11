# Decisiones del proyecto

Las toma Gregory (o el cliente, en lo suyo). Las nuevas se añaden al final.

De la D-0002 a la D-0019 son decisiones **reconstruidas** el 2026-10-28. Antes estaban repartidas en `CLAUDE.md`, `docs/`, `template.json`, el historial de git y las conversaciones. Llevan la fecha en que se tomaron.

### D-0001 · 2026-10-28 · Método ALOIO v1 aplicado
- **Contexto**: el estado vivía en `CLAUDE.md` y no había bitácora, ni comandos de sesión, ni arranque automático.
- **Decisión**: Gregory aprobó aplicar el kit v1. Se crearon `docs/bitacora/`, `docs/PLAN.md`, `/iniciar-sesion`, `/cerrar-sesion` y el gancho de arranque. El estado salió del `CLAUDE.md`. No hay hitos de cobro («no aplica»). Las conversaciones van limpias al repositorio privado `aloio-historial` (carpeta `bestvacationstours-videoapp/`), igual que en todos los proyectos de Gregory.
- **Alternativas**: seguir con el estado en `CLAUDE.md` y en la memoria de Claude. Se descartó porque Ego no la lee y se pierde entre PCs.
- **Consecuencias**: `PLAN_IMPLEMENTACION.md` queda como detalle por fase y cada sesión se cierra con `/cerrar-sesion`.

### D-0002 · 2026-10-24 · Claude decide, el código ejecuta (reconstruido)
- **Contexto**: había que definir cómo usar la IA sin perder control ni calidad.
- **Decisión**: el modelo solo devuelve JSON (clasificación, guion, plan de footage, verificación) y el motor renderiza de forma determinista desde `edl.json` + `template.json`. No se genera voz ni video con IA, y nada específico de un cliente va en el código. Stack: Electron + React + TypeScript, con un motor en Python que habla por JSON-lines.
- **Alternativas**: edición generada por IA (sin control ni repetibilidad).
- **Consecuencias**: test golden contra los videos aprobados; los prompts se versionan en `apps/desktop/src/main/ai/prompts/`.

### D-0003 · 2026-10-24 · Brandbook de BVT en todo y sin tarjeta final (reconstruido)
- **Contexto**: las referencias venían de otras agencias, con sus colores y fuentes.
- **Decisión**: la interfaz y los gráficos siguen `docs/BRANDBOOK.md` (azul #1368AE, naranja #DA871F, gris #AAABAB, Montserrat y Uni Neue, logo oficial sin alterar). Ninguna plantilla lleva tarjeta final: el video termina en su cierre o en el CTA.
- **Alternativas**: copiar el estilo de las referencias (descartado: de ellas solo se toma la estructura y los efectos).
- **Consecuencias**: commit 9652ca8; reglas 13 y 14 del `CLAUDE.md`.

### D-0004 · 2026-10-24 · Método de plantillas por versiones (reconstruido)
- **Contexto**: hacía falta llegar a plantillas que a Gregory le encanten sin repetir indicaciones.
- **Decisión**: videos de prueba numerados (`-v1`, `-v2`…, sin sobrescribir). Cada ronda cambia solo lo que Gregory pide. Cuando una versión le encanta, se guarda tal cual como método: `template.json` sube de versión y su EDL va a `referencia/`.
- **Alternativas**: diseñar la plantilla en abstracto antes de probarla.
- **Consecuencias**: skill `producir-video-prueba` §9; carril B del plan.

### D-0005 · 2026-10-24 · Hypit solo como herramienta de desarrollo (reconstruido)
- **Contexto**: la licencia de Hypit no permite meterlo en un producto que se vende a terceros sin licencia comercial.
- **Decisión**: se usa para el trabajo de ALOIO y sus clientes, pero no es dependencia de `apps/` ni de `engine/`.
- **Consecuencias**: si la app se vende a agencias, hay que reemplazar lo que haga Hypit o comprar su licencia.

### D-0006 · 2026-10-24 · Higgsfield apagado (reconstruido)
- **Decisión**: el módulo Higgsfield (MCP) queda apagado hasta que Gregory lo indique.

### D-0007 · 2026-10-24 · yt-dlp aprobado; Firecrawl descartado (reconstruido)
- **Contexto**: hay lugares exactos que no están en los bancos de footage.
- **Decisión**: Gregory aprobó yt-dlp para YouTube y Vimeo, con versión fijada y sin `--exec` ni cookies (por los CVE-2023-40581, CVE-2024-22423, CVE-2024-38519 y CVE-2023-35934). Firecrawl queda descartado.
- **Alternativas**: Firecrawl (no descarga video, es AGPL y tiene fallos críticos).
- **Consecuencias**: está pendiente instalarlo y crear `tools/footage_web.py`.

### D-0008 · 2026-10-24 · Efectos de sonido con moderación (reconstruido)
- **Contexto**: en Japón v2 se puso un clic en cada corte y Gregory dijo «te excediste».
- **Decisión**: el clic de cámara va solo con el flash de foto y solo en las 3 primeras transiciones. El título entra con *shine*, no con *pop*. Nada de líneas finas ni destellos borrosos en los títulos.
- **Consecuencias**: Japón v3 aprobado y P2 1.4.

### D-0009 · 2026-10-24 · Footage solo de video (reconstruido)
- **Decisión**: nada de fotos con zoom («así sale mejor»). Si no hay toma, se pide el clip o se busca otra fuente.

### D-0010 · 2026-10-24/25 · Sello de destino obligatorio (reconstruido)
- **Contexto**: el cliente veía el título del inicio «básico».
- **Decisión**: el título de cada video usa una fuente que evoque su destino (región, país o una de sus ciudades). Se busca primero en `FUENTES/lugares exrangeros/`, luego en Google Fonts y luego en sitios gratuitos. Nunca la fuente de una marca.
- **Consecuencias**: catálogo `header.title_styles` (japon, reino_unido, europa, paris, disney, imperial) y etapa 5b `titleStyle` obligatoria en la app.

### D-0011 · 2026-10-25 · Precio en el sello como texto corto (reconstruido)
- **Decisión**: en el estado final del header va el precio bajo la fecha, en texto normal y corto («$5,590 PP»), sin barra azul, sin caja y sin «desde». Gregory lo pidió.

### D-0012 · 2026-10-25 · Fuentes de footage y orden de preferencia (reconstruido)
- **Decisión**:
  1. clips del cliente (base local);
  2. Artlist (cuenta paga, la favorita del cliente);
  3. Envato;
  4. Pixabay y Pexels.

  Las descargas de Artlist y Envato las hace una persona, porque sus condiciones prohíben bots. Siempre se busca el estilo del cliente: celular vertical, calle, gente y vivencias del viajero. El dron es el último recurso.
- **Alternativas**: paisajes aéreos «majestuosos» (rechazados dos veces).
- **Consecuencias**: la fuente `local` de `FootageSource` se consulta primero.

### D-0013 · 2026-10-25 · Inglaterra v3 rechazada: se respeta el ritmo de la plantilla (reconstruido)
- **Contexto**: la v3 metió 59 tomas de ~0,78 s y Gregory dijo «los arreglos dañaron la plantilla».
- **Decisión**: se vuelve a la v2 como base y solo se cambian las tomas, con el mismo ritmo de cortes.

### D-0014 · 2026-10-25 · Nada con marca de agua, nunca (reconstruido)
- **Decisión**: ni siquiera como relleno provisional. Si una toma solo existe con marca de agua, se usa otra y se avisa. Gregory lo pidió dos veces.
- **Consecuencias**: regla 15 del `CLAUDE.md`.

### D-0015 · 2026-10-25 · Gancho icónico y revisión de la voz (reconstruido)
- **Decisión**:
  - El video abre siempre con las tomas más icónicas del tour, nunca con transporte ni con algo genérico.
  - Antes de montar se revisa la voz de la locutora (tartamudeos, repeticiones, correcciones) y se corta la toma mala, sin cambiar la velocidad.
- **Consecuencias**: `tools/revisar_voz_trozos.py` y `recortar_voz.py`; etapa 3b `voiceReview` obligatoria en la app.

### D-0016 · 2026-10-25 · Plantilla 2 oficial v1.5 (reconstruido)
- **Decisión**: «esta plantilla oficialmente es la plantilla 2». La aprobaron 5 tours: Monumentos v5, Euro Disney v4, Círculo Imperial v2, Inglaterra v6 y Japón v6.
- **Consecuencias**: `template.json → metodo_1_5` y `referencia/plantilla-2-v1.5/`.

### D-0017 · 2026-10-25 · Euro Disney: Slinky Dog en lugar del selfi (reconstruido)
- **Contexto**: la toma del selfi venía de un archivo de un posible creador de redes, de origen dudoso.
- **Decisión**: se cambió por la atracción Slinky Dog de Pixabay (v4).
- **Consecuencias**: queda confirmar con el cliente el origen de los otros clips de ese tipo (E-0005).

### D-0018 · 2026-10-24 · Las licencias no frenan el contenido de prueba (reconstruido)
- **Decisión**: las licencias de fuentes y footage se anotan, pero no detienen el trabajo de contenido. Sí hay que resolverlas antes de **pautar**.
- **Consecuencias**: E-0002, E-0003 y E-0004 quedan abiertos hasta la pauta.

### D-0019 · 2026-10-24 · Entorno sin permisos de administrador (reconstruido)
- **Contexto**: la PC tiene bloqueos de Windows.
- **Decisión**: Python con uv en `.venv`, ffmpeg portátil en `bin/win` y `PYTHONUTF8=1`. Se prefieren instalaciones portátiles. La regla de revisar los fallos conocidos antes de instalar sigue vigente.

### D-0020 · 2026-10-28 · La Plantilla 1 lleva las transiciones y sonidos de la Plantilla 2
- **Contexto**: al revisar la v3 de Japón con asesoras (P1 1.4), Gregory vio que le faltan los efectos y sonidos de transición «en la forma que los aplicamos a la Plantilla 2».
- **Decisión**: la v4 de la P1 aplica el método de la P2 1.5, con los mismos archivos de `EFECTOS DE SONIDO/EFECTOS` y volúmenes, y con moderación (D-0008):
  - flash de foto con clic de cámara solo en los 3 primeros cortes;
  - desenfoque radial con sonido de zoom en los cambios de sección (escena ↔ voz en off);
  - flash de exposición con *dramatic zoom* antes del cierre de la asesora;
  - *shine* cuando el título queda nítido;
  - *pop* en la fecha y en el precio.
  Los efectos propios de la P1 (zoom con golpe cuando entra la asesora) se conservan.
- **Alternativas**: dejar los sonidos actuales de la P1 (solo entrada de la asesora y precio). Gregory los ve insuficientes.
- **Consecuencias**: no se toca `templates/plantilla-1/template.json` hasta que Gregory apruebe la v4 (D-0004). Para hacerla faltan los clips r1–r5 de la asesora, que no están en la PC.

### D-0021 · 2026-11-03 · Método ALOIO v2 aplicado (línea de agentes en el diario)
- **Contexto**: llegó de GitHub la actualización del método (cerebro, D-0120).
- **Decisión**: el diario de cada sesión lleva la línea «Agentes» con quién revisó y su resultado, para el resumen de Ego (D-0054).
- **Consecuencias**: cambian `docs/bitacora/sesiones/_PLANTILLA.md` y el paso 5 de `/cerrar-sesion`. Los diarios viejos no se tocan.

### D-0022 · 2026-11-03 · Método ALOIO v3 aplicado (agentes al iniciar, AGENTS.md y GEMINI.md, mapa ISO y medidor de contexto)
- **Contexto**: cerebro, D-0136, D-0141, D-0145 y D-0153 (WEB); D-0152.
- **Decisión**: el inicio de sesión mira qué agente de ALOIO hace cada tarea (paso 6b). Se añaden `docs/cumplimiento-iso.md` y el medidor de contexto (`scripts/contexto.js`, con su barra y su aviso en `.claude/settings.json`). `AGENTS.md` y `GEMINI.md` ya estaban.
- **Consecuencias**: el mapa ISO se pone al día al cerrar cada fase; nunca se escribe «certificado».

### D-0023 · 2026-11-03 · Método ALOIO v4 aplicado (rama de trabajo por sesión, unida a `main` al cerrar si está probada)
- **Contexto**: cerebro, D-0159 y D-0161.
- **Decisión**: cada sesión trabaja en la rama `trabajo/AAAA-MM-DD-HHMM`, que se une a `main` al cerrar solo si las pruebas pasan. `ESTADO.md` usa las líneas fijas «Esperando del cliente» y «Próximo cobro», y las tareas que se marcan `[x]` en `docs/PLAN.md` llevan su fecha.
- **Consecuencias**: este cambio va directo a `main`; la regla de la rama empieza en la próxima sesión.

### D-0024 · 2026-11-03 · Plantillas iniciales (P1 y P2) y generador automático de plantillas en la app
- **Contexto**: Gregory aprueba cerrar las pruebas de la P1 (Japón v4) y la P2 (v1.5) para arrancar la construcción de la app. Pide registrar que no serán las únicas plantillas (se añadirán más en el camino) y que la app terminada debe tener funciones para armar nuevas plantillas automáticamente a partir de referencias.
- **Decisión**:
  1. La app se construye con arquitectura 100 % desacoplada: el motor no sabe qué es P1 o P2, solo interpreta esquemas de `template.json`. P1 y P2 son la base inicial y los casos de prueba de las Fases 0 a 6.
  2. En la Fase 7 (módulo de administración / herramientas avanzadas) se incorpora la función para «armar nuevas plantillas automáticamente», trasladando a la interfaz de la app lo que hoy hace la skill `desmontar-referencia` (análisis fotograma a fotograma, detección de transiciones, capas ASS y ritmos de edición).
- **Consecuencias**: se anota en `docs/PLAN.md` (B3 marcado `[x]` con fecha 2026-11-03 y creador automático en Fase 7) y en `docs/APP_SPEC.md`.

### D-0025 · 2026-11-03 · Arquitectura de la Fase 2: Transcripción fonética, VAD y fallback offline de IA
- **Contexto**: Para completar la Fase 2 del carril A se requería transcribir audio, recortar pausas y clasificar tomas de las asesoras sin acelerar la voz ni depender de APIs de red para los tests unitarios y de CI.
- **Decisión**:
  1. La transcripción fonética y el VAD se ejecutan en local mediante `faster-whisper` (int8 en CPU) y análisis de envolvente RMS (-33 dB), leyendo PCM directo vía FFmpeg sin intermediarios.
  2. La revisión de voz analiza pausas acústicas para descartar tomas fallidas (como arranques en falso o "vuelvo a atrás") y desplaza los tiempos matemáticamente sin tocar la velocidad de reproducción.
  3. El cliente `AIEngine` y el adaptador de Claude soportan esquemas Zod con reintentos automáticos y proveen un fallback determinista inteligente para pruebas locales continuas y de CI sin requerir conexión a internet ni incurrir en gasto de tokens innecesario.
- **Consecuencias**: `engine/reels_engine/` integra `media.py`, `vad.py`, `transcribe.py`, `voice_review.py`, `classify.py`, `script_builder.py` y `tour_ingest.py`. Los tests pasan en 2 segundos en cualquier PC limpia.

### D-0026 · 2026-11-03 · Se reabren las fases 1 y 2 de la app
- **Contexto**: la revisión del trabajo de la tarde encontró que las fases 1 y 2 se marcaron como terminadas sin cumplir su «Terminado significa» (E-0015).
- **Decisión** (Gregory: «procedamos como propones»): se desmarcan las tareas sin prueba real y el semáforo pasa a amarillo. Se conserva lo que sirve (esquemas, normalización, VAD, protocolo del motor, estructura de `AIEngine`). Se rehace: el render del motor con un test golden que renderice y compare con la v3; la clasificación, el guion y la lectura del PDF hechos por Claude, sin datos de ningún cliente en el código. La respuesta simulada solo vale dentro de las pruebas, nunca en la app.
- **Consecuencias**: la fase 3 no empieza hasta cerrar la 1 y la 2. La fase 2 necesita la clave de Anthropic de Gregory. D-0025 queda corregida en su punto 3.

### D-0027 · 2026-11-03 · NVIDIA (plan de prueba) para probar la IA mientras llega la clave de Anthropic
- **Contexto**: la fase 2 necesita un modelo de IA real y aún no hay clave de Anthropic. En la PC ya están las claves de NVIDIA y OmniRoute que usa el examinador de ALOIO (`~/.aloio/`, D-0173 del cerebro). Las condiciones del plan de prueba de NVIDIA lo limitan a pruebas internas y permiten que NVIDIA guarde lo que recibe.
- **Decisión** (Gregory: «estás autorizado a mandar a NVIDIA fotogramas y transcripciones de las asesoras, solo para pruebas»): para desarrollar y probar la fase 2 se usan los modelos de NVIDIA (con visión para clasificar). Se les manda fotogramas, transcripciones y el texto del tour; nunca cuentas bancarias ni claves. Las claves se leen de `~/.aloio/`, nunca se copian al repositorio.
- **Consecuencias**: NVIDIA no va dentro de la app que usa el cliente. La fase 2 se da por terminada cuando sus pruebas pasan también con Claude.

### D-0028 · 2026-11-03 · La interfaz de Reels Studio toma el esqueleto de un editor de video (referencia: Drift), con la marca de BVT
- **Contexto**: un agente revisó el repositorio Drift (CutWire Studios), un editor de video libre al estilo CapCut. Licencia GPL-3: no se puede meter su código en una app que se vende. Trae clonación y síntesis de voz con IA, que van contra la regla de no generar voz ni video con IA.
- **Decisión** (Gregory: «imitar su estética… no 100 % sino la estructura… basado en el brandbook»): la interfaz de la app imita la **estructura** de un editor de video (vista previa al centro, biblioteca de material a un lado, panel de ajustes al otro y línea de tiempo con pistas abajo), dibujando lo que ya está en `edl.json`: piezas, tomas, subtítulos, música y efectos. Sirve para ver y retocar lo que decidió la IA. Todo lo visual sigue el brandbook de BVT (regla 13).
- **Qué NO se toma de Drift**: su código, sus íconos, sus colores ni su aspecto exacto. Se mira como referencia (capturas de su web, sin instalarlo) y se construye desde cero en React.
- **Consecuencias**: antes de construir, 2 o 3 bocetos con la marca de BVT para que Gregory elija. Queda como próximo paso junto con la P2 en el motor; Gregory elige el orden en la próxima sesión.

### D-0029 · 2026-11-03 · Plantilla 1 fijada en la versión 1.5 y referencia oficial en referencia/plantilla-1-v4
- **Contexto**: Gregory aprobó la P1 v4 de Japón (confirmado en esta sesión: «la P1 v4 la aprobé yo»). El método pide pasar lo aprobado a `template.json`.
- **Decisión**: `templates/plantilla-1/template.json` sube a la 1.5 con `metodo_1_5` (transiciones y sonidos de la P2, sello, pop en fecha y precio, subtítulos y logo en la zona segura), `audio.sfx_compartidos` y `title_styles_from: plantilla-2`. La referencia del test golden pasa de la v3 a `referencia/plantilla-1-v4/` (EDL, ASS y medidas en git; video fuera de git). El video aprobado se conserva como `…_aprobado-2026-11-03.mp4`; el de referencia solo añade los 2 fotogramas finales que faltaban (E-0016).
- **Consecuencias**: el motor de la app lee solo la plantilla de la P1. El test golden de la v3 queda sustituido por el de la v4.

### D-0030 · 2026-11-03 · La P2 entra al motor por su camino oficial (v1.5) y el plan del video decide la plantilla
- **Contexto**: cerrar la fase 1 pide que un video de la P2 del carril B salga igual con el motor. La receta manual (`tools/recetas/p2_render.py`) reproduce Japón v6 bit a bit, así que es el modelo.
- **Decisión** (Gregory: «sí, como recomiendas»):
  - Referencia oficial: Japón v6 (D-0016), en `referencia/plantilla-2-v1.5/japon/` (EDL, ASS y medidas en git; el video, fuera).
  - El motor porta solo lo que usa la v1.5: entrada «limpia» del header y sello de destino obligatorio. La entrada con barrido de luz y las opciones de título de las pruebas viejas no se reproducen.
  - El plan de la P2 es estricto: si faltan fechas o ciudad de salida, se para (nunca «None» en pantalla), y un campo desconocido se rechaza (por ejemplo, efectos propios que el motor no hace).
  - El motor elige la plantilla por el campo `template` del plan; el botón de la app pide la carpeta del video.
- **Revisión**: ANBU 5 devolvió con 4 hallazgos altos y 8 medios. Se aplicaron: datos que faltan, campos desconocidos, plantilla comprobada, medida de volumen que no inventa un valor, función de gráficos partida y pruebas rápidas. Quedan para después, con motivo:
  - **Sello común P1/P2:** las dos recetas aprobadas difieren en detalles (fundido, giro y espaciado), y unirlas pide banderas para cada diferencia.
  - **Tipos estrictos en todo el render y menos parámetros:** se hará al entrar la P3, para no cambiar la P1 aprobada a la vez.
  - **Textos y colores de BVT en el código** (RESERVAS ABIERTAS, PP, Montserrat, naranja): son la tarea abierta «marca desde `brand.json`» de la fase 1.
- **Consecuencias**: el test golden de la P2 compara fotogramas, subtítulos, volumen por tramo, audio restado y cortes con el video aprobado.

### D-0031 · 2026-11-03 · Los agentes construidos en el cerebro se instalan solos en cualquier proyecto
- **Contexto**: E-0019. Gregory: «lo que quiero es que el método esté actualizado para que cuando abra un proyecto nuevo, si ya tengo 10 agentes creados, los importe… así sabremos si nuestros agentes con sus skills son valiosos o no».
- **Decisión** (aprobada por Gregory): al iniciar cualquier sesión de Claude Code, un programa (`~/.claude/hooks/aloio-agentes.mjs`):
  - trae el cerebro al día;
  - copia sus agentes a `~/.claude/agents/`, con un aviso de que sus fichas y skills están en `~/.aloio/cerebro` y de que mandan las reglas de cada proyecto;
  - quita las copias de agentes que ya no estén en el cerebro, sin tocar los agentes propios de Gregory.

  Así valen también para proyectos nuevos que todavía no tienen el kit del método.
- **Consecuencias**:
  - Sustituye la copia por proyecto de D-0038 en lo que toca a los agentes.
  - El cerebro debe recogerla en el kit y en `/iniciar-sesion` (paso 6b: usar los agentes, no solo nombrarlos).
  - El enganche al arranque lo añadió Gregory con `/hooks`, en su configuración general.
- **Revisión de ANBU 9 (DEVUELTO, corregido el mismo día):** se probaron un cerebro falso y el real.
  - Solo se instalan fichas con cabecera segura: campos `name`, `description`, `tools` y `model`; `tools` obligatorio y de una lista cerrada; nombre igual al del archivo.
  - Un agente propio de Gregory con el mismo nombre no se pisa, y solo se borra lo que el programa instaló (lleva un registro).
  - Los nombres de archivo raros se saltan y hay un tope de tamaño.
  - Sin red: usa la copia del cerebro que ya mantiene `cerebro.sh`. Arranca en 0,3 s, cuando con `git pull` tardaba de 8 a 17 s.
  - Durante la prueba con el cerebro real, las 7 copias se quitaron por los finales de línea de Windows; se corrigió y se volvieron a instalar.
- **Aprobación por versión (Gregory: «apruebo tu recomendación sobre la aprobación de los agentes»):** solo se instala la versión de cada ficha cuya huella aprobó Gregory, guardada en `~/.aloio/agentes-aprobados.json`, fuera del cerebro. Si una ficha cambia, sigue la copia aprobada y el arranque avisa de que hay una versión esperando su «sí». Con su «sí», se aprueba con `node ~/.claude/hooks/aloio-agentes.mjs --aprobar`. El 2026-11-03 se aprobaron las 7 fichas actuales. El 2026-11-04, con el «sí» de Gregory, se aprobaron las fichas nuevas del cerebro (ANBU 2, 7, 8, 10, 12 y 13, Ging y Dwun, D-0176 del cerebro) y la versión nueva de ANBU 4: 15 agentes instalados.

### D-0032 · 2026-11-04 · Las plantillas nombran la marca («marca:<token>») y el motor la lee de brand.json
- **Contexto**: fase 1, «Marca desde `brand.json`» (reabierta por E-0015; pendiente de D-0030). El motor llevaba escritos colores, fuentes y textos de BVT (naranja del sol, Montserrat, «RESERVAS ABIERTAS», « PP», logo de la carpeta de la P1). Plan: `docs/planes/2026-11-04-marca-desde-brand-json.md` (ANBU 1), aprobado por Gregory.
- **Decisión**:
  - Lo que es **de la marca** (colores, fuentes con su archivo, logo) vive en `templates/_marca/<agencia>/brand.json` → `video_tokens`. Todos los tokens son obligatorios: si falta uno o está mal escrito, el motor se para y lo nombra. Nunca hay un valor por defecto de una marca.
  - Cada plantilla apunta a su perfil con `"brand": "../_marca/bvt/brand.json"` y nombra los datos con `"marca:<token>[.<campo>]"`. El catálogo de sellos de la P2, usado por la P1, se resuelve con la marca **del video**.
  - Lo que es **de la plantilla** (crema de los subtítulos de la P1, sombras negras, tamaños, textos fijos como `price_block.lines`, `strip_state1/2` y `price_line`) sigue en su `template.json`.
  - El logo de video sale del perfil y su ancho no puede bajar de `logo.min_size_screen_px` (147 px).
  - El nombre del archivo final se limpia con la misma función en la P1 y la P2.
  - Se quedan en el código, por no ser de ninguna marca: sombras con su transparencia, el color secundario que nada usa, el estilo `Fx` de la P2 (solo dibuja el sol) y las medidas.
- **Respuestas de Gregory (2026-11-04)**: D1-a, las recetas del carril B leen la marca igual que el motor. D2, se borró la copia idéntica del logo de `templates/plantilla-1/brand/`. D3-b, el área de reserva del logo se mide después. D4, el kicker de la P2 lo trae cada tour; sin él, el motor se para. Al EDL de Japón aprobado se le añadió su kicker, con el mismo texto que ya salía.
- **Consecuencias**: cambio sin efecto visual. Las golden de la P1 y la P2 siguen idénticas y ahora comparan además el archivo ASS completo, estilos incluidos; antes solo comparaban los textos. Quedan fuera: el WhatsApp de BVT en `tour_ingest.py` y los colores del prompt `titleStyle.md` (fase 2), y los colores de la interfaz en `theme.ts` (interfaz tipo editor).

### D-0033 · 2026-11-04 · Boceto C elegido como base de la interfaz tipo editor, para refinarlo por rondas
- **Cambio (2026-11-04, tarde)**: Gregory: «le había dicho que prefiero el boceto B, pero creo que el C me gusta más realmente, aunque hay que hacerle muchísimos arreglos porque se nota a leguas que fue hecho con IA». La base pasa a ser `boceto-c.html`, rehecho en la ronda 1 con la misma estructura (tomas a la izquierda, vista previa, ajustes a la derecha y línea de tiempo abajo). La versión de Gemini queda en `boceto-c-gemini.html`. El texto de abajo es la decisión original, que eligió el B.
- **Contexto**: siguiendo D-0028, se prepararon en `docs/bocetos/2026-11-04-interfaz/` los datos reales y las 20 miniaturas de Japón Milenario (P1 v4) junto con 3 bocetos navegables con la marca de BVT: Boceto A (Estudio Oscuro NLE), Boceto B (Hoja Enmarcada Clara / Framed Sheet, con el guion frase por frase unido a cada miniatura) y Boceto C (Cabina Mixta BVT).
- **Decisión** (Gregory: «por ahora me gusta el boceto B, pero se le harán muchos arreglos»): se toma el Boceto B (`docs/bocetos/2026-11-04-interfaz/boceto-b.html`) como base única y se refina por rondas sobre ese archivo antes de pasarlo a React en `apps/desktop/`.
- **Alternativas**: Boceto A (sala oscura NLE) y Boceto C (contraste mixto con cuadrícula de tomas). Quedan guardados en la misma carpeta como referencia por si se toma alguna pieza puntual de ellos.
- **Consecuencias**: en la próxima sesión se aplican sobre `boceto-b.html` los arreglos que indique Gregory, cambiando en cada ronda solo lo pedido.

### D-0034 · 2026-11-04 · Imagen de referencia del panel del editor: «mientras más se parezca, mejor»
- **Contexto**: Gregory compartió la captura de un editor de video web (un diseño tipo CapCut publicado como muestra, en `cutcut.com`) y pidió guardarla: «mientras más se parezca este panel, mejor». Guardada en `docs/referencias/interfaz/2026-11-04-editor-referencia.png`. Antes, ANBU 2 recordó que la app es para personas que no saben editar.
- **Decisión**: el Boceto C (D-0033) se acerca a esa referencia en organización y sensación:
  - barra de iconos a la izquierda con las secciones de la app;
  - material en cuadrícula de miniaturas con buscador;
  - vista previa grande con el reloj y los controles debajo;
  - panel derecho con pestañas;
  - línea de tiempo con pistas de color redondeadas (efectos, textos, tomas y música), con los textos de los subtítulos dentro y la onda de la música;
  - fondo claro, tarjetas suaves y un botón de exportar oscuro y claro.
- **Qué NO se toma** (reglas del proyecto y Ging, D-0028): el panel «Text to Video» y todo lo que genere video o voz con IA (regla «No se genera voz ni video con IA»); sus colores morado y turquesa (van los de BVT, regla 13); su logo, sus textos y su aspecto pixel a pixel, porque es un diseño ajeno.
- **Consecuencias**: la ronda 3 del boceto C se hace con esta referencia al lado; lo que confunda a alguien que no sabe editar se esconde o se simplifica (lista de ANBU 2 en `docs/diagramas/mapa-de-la-app.html`).

### D-0035 · 2026-11-04 · Siempre video, nunca fotos
- **Contexto**: las reglas decían que, si no hay video real del lugar, se usa una foto real con zoom lento; D-0009 decía lo contrario (ANBU 2 vio el choque).
- **Decisión** (Gregory: «quita esa regla de si no hay video, nada de fotos, siempre videos»): el footage es siempre video. Si no existe, se pide el clip; nunca una foto.
- **Consecuencias**: cambiados CLAUDE.md (regla 6), `docs/APP_SPEC.md`, `docs/PLAN_IMPLEMENTACION.md`, la skill `producir-video-prueba` y `footage_fallback` de `templates/plantilla-1/template.json`. El motor conserva la toma de foto solo para reproducir Japón P2 aprobado (bosque de bambú de Arashiyama) y su test golden; ningún video nuevo la usa. Queda por decidir si ese video aprobado se rehace sin la foto.

### D-0036 · 2026-11-04 · Respuestas de Gregory a las dudas del mapa de la app (ANBU 2)
- **Para quién**: la app es primero para Cristian, de Best Vacations Tours; más adelante se estandariza para venderla a otras agencias. Funciona en **Windows y Mac**.
- **Clave de la IA**: la pone y la paga el cliente cuando la app esté terminada; Gregory se la instala y le enseña cómo.
- **Carpeta de trabajo en la PC**: la app crea una carpeta que usa la asesora. Dentro hay una carpeta por destino (Japón, etc.) con su footage: lo que la app descarga de los bancos y lo que ponga la asesora. También hay una carpeta de música, donde ella puede dejar la que encuentre. Todo ordenado para que se entienda a simple vista. Esto sustituye la idea de una biblioteca escondida en SQLite: la base de datos, si se usa, solo lleva la ficha de cada archivo (fuente, enlace y licencia) y la carpeta es lo que se ve.
- **Permisos de la asesora**: ella prueba y modifica; puede hacer todo lo que se pueda hacer sin dañar la app (precio, fechas, tomas, textos, música).
- **Desmontar referencias dentro de la app**: la app tendrá la función que hoy hace la skill `desmontar-referencia` (convertir un reel de referencia en plantilla nueva; antes D-0024 como extra). Ojo: Hypit no puede ir dentro de la app sin licencia comercial (CLAUDE.md); se hace con nuestros propios scripts.
- **Consecuencias**: el mapa de la app y el plan se ponen al día; la carpeta de trabajo y el desmonte pasan a ser funciones del producto.

### D-0037 · 2026-11-04 · Aprobado el aspecto de la interfaz: boceto C, ronda 3
- **Decisión** (Gregory: «perfecto, me encanta, ahora sí esta versión, como se ve, queda aprobada»): `docs/bocetos/2026-11-04-interfaz/boceto-c.html` (ronda 3, a semejanza de la referencia de D-0034 con la marca BVT) es el aspecto oficial de la pantalla de edición.
- **Consecuencias**: la fase 4 construye esa pantalla en React en `apps/desktop/` igual que el boceto; cualquier cambio de aspecto pasa antes por Gregory. Las demás pantallas (proyectos, carpeta de material, plantillas, marca, ajustes) siguen el mismo estilo.

### D-0038 · 2026-11-04 · Música, logo, Japón P2 y cómo trabaja la asesora: primero la app crea, luego ella corrige (con cola de videos)
- **Música** (Gregory: «la música la consigue la asesora, y debe venir con las que yo le agregue»): la app trae de fábrica la música que agregue Gregory y la asesora suma la suya en su carpeta de música (D-0036). La licencia de lo que ella agrega corre por su cuenta. Resuelve la duda «¿quién arma la biblioteca de música?».
- **Logo horizontal** («en el brand book está todo; si ahí no está, no lo hay»): no hay versión horizontal; se usan solo las versiones de `docs/BRANDBOOK.md`.
- **Japón P2 sin la foto de Arashiyama**: por ahora no se rehace; se sigue con el desarrollo. Cuando la app busque footage y encuentre suficientes videos, la foto no hará falta (D-0035).
- **Flujo de la asesora** (Gregory: «una vez la app genera el video, es cuando la asesora tiene la oportunidad de corregir cualquier cosa, y ahí usa el panel de edición»): primero la app crea el video sola a partir del material; el panel de edición aprobado (D-0037) se usa **después**, para revisar y corregir. Las pantallas separadas del plan (clips, guion, footage, textos) no son pasos por los que ella tenga que pasar antes.
- **Cola de videos** («poner a crear 5 videos de 5 destinos diferentes y dejar la PC trabajando mientras duerme; cuando regrese solo tiene que revisar, editar un poco o aprobarlos y exportarlos»): la app tiene una cola. La asesora carga varios destinos, los deja creándose uno tras otro sin vigilarlos y al volver ve la lista de terminados para revisar, corregir, aprobar y exportar.
- **Consecuencias**: el plan de la interfaz (fase 4) se ordena así: cola de creación → lista de videos listos → panel de edición → exportar. La cola exige que la app no se quede colgada si el motor falla: un video que falla se marca y la cola sigue con el siguiente (por eso van primero los arreglos de `engineClient.ts`). Para que la PC no se duerma a mitad de la cola, la app deberá impedir la suspensión mientras trabaja.

### D-0039 · 2026-11-04 · La instalación no puede dejar la app sin motor; la firma, más adelante
- **Contexto**: al explicar el arreglo de E-0025, Gregory preguntó si se puede evitar que la instalación falle y falte el motor, «porque el motor por sí mismo es la aplicación».
- **Decisión** (Gregory aprobó todo menos la firma): en la fase 6 son obligatorios un solo instalador con todo dentro, la comprobación de cada pieza al instalar, la revisión del motor al abrir la app, el botón «Reparar» e instalar sin permisos de administrador. Firmar la app **no es obligatorio por ahora**: «creo que en este mes organizo mi empresa y saco el certificado».
- **Consecuencias**: `docs/PLAN.md`, fase 6, con esos puntos. Sin firma, Windows puede mostrar el aviso de «editor desconocido» y el antivirus puede bloquear el motor; por eso el mensaje de bloqueo y el botón «Reparar» importan más mientras no haya certificado.

### D-0040 · 2026-11-04 · Aprobada la pantalla «Plantillas»
- **Decisión** (Gregory: «me encanta… esa por ahora la apruebo tal como está»): `docs/bocetos/2026-11-04-interfaz/plantillas.html` es el aspecto oficial del catálogo de plantillas: tarjetas verticales con el video de ejemplo, lo que hay que traer, cómo va el video, lo que pone la app y «Usar con un destino», que manda a la cola (D-0038).
- **Consecuencias**: el resto de pantallas (Inicio, Proyectos con la cola, Nuevo video, Material, Música, Marca y Ajustes) se bocetó con el mismo estilo en `comun.css` y `comun.js`, a la espera de su revisión. Solo se cambiaron los enlaces de la barra lateral de `plantillas.html` para navegar entre bocetos; nada visible.

### D-0041 · 2026-11-04 · Aprobado el aspecto de todas las pantallas
- **Decisión** (Gregory: «en general apruebo cómo se ven las pantallas; sé que faltan muchas cosas que a medida que desarrollemos iremos agregando»): Inicio, Proyectos (cola y videos listos), Nuevo video, Material (con lo que la app lee de la ficha del tour), Música, Marca y Ajustes de `docs/bocetos/2026-11-04-interfaz/` son la guía de aspecto, junto con Plantillas (D-0040) y el panel de edición (D-0037).
- **Recorrido**: Nuevo video (o «Usar con un destino») → cola en Proyectos → clic en un video listo → panel de edición → Exportar.
- **Ficha del tour**: la app muestra lo que leyó (nombre, temporada, fechas, precio, ciudad de salida, escala, itinerario), cada dato se puede corregir y lo que la ficha no dice se marca para completar; mientras falte, el video no lo menciona (nunca se inventa).
- **Consecuencias**: el plan `docs/planes/2026-11-04-interfaz-react.md` construye estas pantallas; lo que falte se agrega durante el desarrollo, pasando por Gregory.

### D-0042 · 2026-11-04 · Respuestas de Gregory al plan de la interfaz
- **Cola tras un corte**: si la app se cerró o se fue la luz con videos a medio crear, al abrirla **la cola sigue sola** (Gregory: «me gustaría que siga sola»). Cambia la recomendación de ANBU 1 (esperar a «Continuar»); en Ajustes el interruptor viene apagado por defecto.
- **Lo que aún no funciona** (4:5, 1:1, versión corta, sin precio, pedir cambios escribiendo): se ve **apagado con la palabra «Pronto»**.
- **Carpeta de trabajo**: en **Documentos**. El nombre de la app **aún no está decidido** y puede cambiar cuando responda el cliente: el nombre de la app y de su carpeta salen de un solo lugar del código, para cambiarlo sin tocar nada más; «Reels Studio» queda como nombre provisional.
- **Marca**: la asesora puede cambiar los datos de contacto; el logo y los colores vienen del brandbook y no se cambian desde la app.
- **Prueba final de la app: las dos** (Gregory: «primero pruebo yo, luego probamos con las herramientas; las pruebas nunca están de más»). Primero una prueba guiada con Gregory al final de cada fase y después la automática (ANBU 13). Las herramientas automáticas se investigan (fallos conocidos, explicación en llano y su «sí») e instalan solo cuando haya pantallas construidas, no antes.

### D-0043 · 2026-11-04 · Cómo la app encuentra la marca de la agencia (técnica, paso 1 de la interfaz)
- **Decisión**: la ventana recibe la marca por `marca:ui` desde `templates/_marca/<perfil>/brand.json`. El perfil es el elegido en ajustes (`perfilMarca`, solo nombres simples) o, si hay uno solo, ese: así el nombre del cliente no se escribe en el código. Colores, letra y nombre salen de `ui_tokens` y `name`; el logo de la interfaz, de `ui_tokens.logo_app` (nuevo: `logo/logo_app.png`, copia exacta del logo del boceto aprobado), siempre dentro de la carpeta del perfil y de menos de 2 MB (ANBU 9). Sin marca válida la app muestra el error y no pinta colores inventados.
- **Consecuencias**: para otra agencia basta con su carpeta de marca. La letra Montserrat (OFL) va dentro de la app porque la ventana no puede pedir letras a internet. Falta que Gregory confirme que `logo_app.png` es la versión del brandbook que quiere en la barra (pregunta de Kakashi).

### D-0044 · 2026-11-05 · El motor busca el material por destino y nunca fuera de sus carpetas (técnica, paso 6)
- **Decisión**: `render` acepta `footage_dir` (carpeta del destino, D-0036) y `musica_dir` (Música de la agencia); sin ellos todo sale igual que antes. La P1 acepta música por video (`musica` en el plan, como la P2). Todo archivo que nombra el plan (tomas, voz, transcripción, música, clips de la asesora) tiene que estar en la carpeta del video, la del destino o la de música, y se rechaza por su texto antes de tocar el disco (E-0029). Comando nuevo `miniatura`: un fotograma en un segundo exacto, siempre en `<video>/work/miniaturas`.
- **Consecuencias**: la golden de la P1 renderiza ahora con el footage en `Destinos/Japon` y sigue idéntica, así que prueba `footage_dir` con el video aprobado. Condición para el paso 7 (ANBU 9): esas carpetas las elige el proceso principal desde la carpeta de trabajo, nunca la ventana.

### D-0045 · 2026-11-05 · El paso 7 lee el plan del video sin perder campos y el proceso principal elige las carpetas (técnica, paso 7)
- **Decisión**: `src/shared/edl/leerEdl.ts` lee P1 y P2 con esquemas que conservan todo campo (conocido o no), así leer y volver a escribir una referencia aprobada da lo mismo. `vista.ts` saca del plan las 5 pistas del boceto C, la lista de tomas con filtros y la ficha de cada toma; `revisiones.ts` revisa en código las reglas 2, 3, 11 y 12, más tomas provisionales y sin fuente. Para cumplir la condición de ANBU 9 del paso 6, `resolverOpcionesRenderSeguras` y `solicitarMiniaturaSegura` (en `cola/etapas.ts`) sacan `footageDir`, `musicaDir` y la carpeta de la miniatura de la carpeta de trabajo y del destino guardado en `project.json`; la ventana solo manda la carpeta del video, que se valida. Se mantiene el trabajo de la sesión de las 11:01 en su rama en vez de rehacerlo (Gregory, «procede»).
- **Consecuencias**: el panel de edición (pasos 8 y 9) parte de estos datos y no de `datos.js`. Revisado el 2026-11-06 (ver D-0046).

### D-0046 · 2026-11-06 · Revisión del paso 7: tiempos del motor, origen completo de cada toma y revisiones honestas (técnica, paso 7)
- **Decisión**:
  1. **Reloj por fotogramas.** La vista cuenta el tiempo por fotogramas, igual que `compose.py`: cada pieza dura `round((out - in) × fps)` y los cortes de toma se cuentan desde el inicio de su pieza. El Japón P1 dura 33,467 s (1004 fotogramas), no 33,46 como decía `datos.js` del boceto.
  2. **Origen de cada toma.** Una toma de footage cuenta como anotada solo si el plan trae **fuente, enlace y licencia** (campo nuevo `enlace`). El nombre «pix_» solo da la pista «Pixabay (sin anotar…)». Con esta regla, las 21 tomas de footage del Japón P1 aprobado salen sin anotar, y es la verdad.
  3. **Zona segura.** Tiene cuatro estados: `ok`, `problemas`, `parcial` y `sin_revisar`. En la P2 queda `parcial`, porque el sello lo coloca el motor según la letra del título (`sello_layout`). Para medirlo de verdad habrá que pedirle esas posiciones al motor.
  4. **Límite de lectura del plan.** El proceso principal no lee un `work/edl.json` de más de **5 MB** ni uno que sea un enlace. **Confirmado por Gregory el 2026-11-06.**
  5. **Carpeta `footage/` del video.** Si es real y tiene videos, se envía ya validada. Si es un enlace o un archivo, el render se para. Si no tiene videos, se usa la del destino, con aviso.
- **Por qué**: ANBU 10 encontró revisiones que daban «bien» sin comprobar, y ANBU 9 una carpeta que el motor podía tomar de fuera (E-0032). CLAUDE.md pide tiempos sin deriva y fuente, enlace y licencia en cada toma.
- **Consecuencias**:
  - **Para el paso 8:** decidir si importa el orden de los campos al guardar el plan, y hacer que los avisos de la vista y del render lleguen a la ventana.
  - **Para el paso 9 (ANBU 9):**
    - limpiar las rutas completas que traen algunos mensajes de error;
    - validar en el proceso principal lo que mande la ventana al escribir el plan, incluidas las rutas raras en `media`, `src` y `sources`;
    - no devolver a la ventana la ruta completa de la miniatura;
    - guardar las miniaturas ya hechas.
  - Los nombres de las piezas deberían salir de `template.json`.

### D-0047 · 2026-11-06 · Método ALOIO v5 aplicado
- **Decisión**: método ALOIO v5 aplicado (el cerebro se trae al día antes de mirar los agentes; revisar la bitácora si se alternó con otra herramienta). Se copió `.claude/commands/iniciar-sesion.md` desde la plantilla del cerebro; las únicas diferencias con el del proyecto eran esos dos cambios. `VERSION` y `KIT-VERSION` pasan a `v5`.
- **Por qué**: lecciones E-0022 y la del 2026-11-04 (Gemini) de este proyecto, llevadas al cerebro como D-0178. Aprobado por Gregory el 2026-11-06.
- **Consecuencias**: ninguna en el código ni en los diarios viejos.

### D-0048 · 2026-11-06 · Librerías: reinstalar con las mismas versiones y subir Electron y Vite antes del instalador
- **Decisión**: se reinstalan las librerías con `npm ci`, con las versiones del `package-lock.json` y sin nada nuevo, para arreglar el empaquetado (E-0030). Subir Electron de la versión 33 a la 45 y Vite de la 5 a la 8 queda como **tarea obligatoria antes del instalador** (fase 6).
- **Por qué**: `npm audit` dio 5 avisos (3 altos y 2 medios), todos en piezas de desarrollo:
  - **Electron:** se puede saltar la integridad del ASAR (GHSA-vmqv-hx8q-j7mg), lo que importa en la app instalada. Tiene además una inyección de AppleScript, solo en Mac y en `moveToApplicationsFolder`, que no usamos.
  - **extract-zip:** se usa al descargar Electron.
  - **Vite, esbuild y launch-editor:** solo actúan con el servidor de desarrollo de esta PC.

  Reinstalar las mismas versiones no añade riesgo. Subirlas son saltos grandes que pueden romper cosas, y van con su propia tarea y sus pruebas. Aprobado por Gregory el 2026-11-06.
- **Consecuencias**: hasta entonces, `npm run dev` solo se usa en esta PC y la app no se entrega a nadie.

### D-0049 · 2026-11-06 · Lista cerrada de claves con tope de tamaño
- **Decisión**: la app solo guarda claves con nombre de una lista cerrada: Anthropic, NVIDIA, Pexels y Pixabay, cada una con un tope de tamaño. Cualquier otro nombre, o una clave más grande que su tope, se rechaza con un aviso en español y no se guarda.
- **Por qué**: lo recomendó ANBU 9 en la revisión de la fase 1. Hoy `secrets:set` acepta cualquier nombre y cualquier tamaño, así que un fallo en la pantalla podría llenar el archivo de claves o guardar nombres extraños. Gregory lo aprobó «como propone el agente» el 2026-11-06.
- **Consecuencias**: añadir otro servicio (por ejemplo, OpenAI o Gemini) obliga a ampliar la lista en el código, con su prueba. Queda pendiente decidir cuándo se suben Electron y Vite (D-0048), que es obligatorio antes de entregarle la app a Cristian.

### D-0050 · 2026-11-10 · La carpeta out/ de un video nunca puede ser un enlace
- **Decisión**: si `out/` de un video es un enlace (junction o symlink) o no es una carpeta de verdad, la app no da el video por listo («Falta el video»). Además, la ruta del video guardada en `project.json` nunca se usa para tocar el disco: solo se toma su nombre de archivo y se busca dentro de `out/` del propio video.
- **Por qué**: hallazgos 1 y 2 de ANBU 9 en la cuarta vuelta de E-0035. Un `project.json` puede venir de fuera (al abrir un video preparado se copia tal cual), y una ruta de red haría que Windows se conectara a otra máquina y entregara la huella de la contraseña sin que nadie hiciera clic. Se tomó la opción segura; ANBU 9 pidió dejarla escrita.
- **Consecuencias**: no se puede apuntar `out/` a otro disco con un enlace. Si algún día hace falta, se cambia la regla con su revisión de seguridad.

### D-0051 · 2026-11-10 · Formato de la app: regla para lo nuevo, sin reformatear lo viejo; git ignora los archivos de instalación del motor
- **Decisión**: los archivos viejos de la app no se reformatean de una vez. Se deja la regla en `apps/desktop/.prettierrc` (comillas simples, sin punto y coma, líneas de hasta 120, sin coma final, LF), `.prettierignore` (`out/`, `dist/`, `node_modules/`) y `.gitattributes` (un solo salto de línea, LF). `npm run format` revisa solo los archivos de la app que cambian respecto a `main` (`scripts/formatoNuevo.mjs`). Además, git ignora `engine/reels_engine.egg-info/` y `engine/uv.lock`.
- **Por qué**: medido el 2026-11-10, con cualquier estilo cambiarían 50 de los 51 archivos de código de la app: un cambio así esconde en el historial lo que de verdad cambió. Los dos archivos del motor los crea su instalación y no son trabajo del proyecto. Gregory aceptó las dos recomendaciones («según tu recomendación», 2026-11-10).
- **Consecuencias**: cada archivo de la app que se toque debe quedar con el formato de la regla (`npx prettier --write <archivo>`); lo viejo se pone parejo poco a poco.

### D-0052 · 2026-11-13 · Conexión con la IA: NVIDIA provisional solo en la versión de pruebas, botón «Probar la conexión» y herramientas antes que IA
- **Contexto**: la fase 2 necesita una conexión real con la IA y el cliente aún no puede activar su clave de Claude. La conexión de hoy simula respuestas sin clave, usa un modelo retirado y no tiene tiempo límite (E-0015, ANBU 10). Diseño de ANBU 2 en `docs/planes/2026-11-13-conexion-ia.md`, APROBADO por Kakashi en la 2.ª vuelta.
- **Decisión** (Gregory, 2026-11-13: «para la conexión con la IA usarás NVIDIA provisionalmente, ya que luego el cliente activará una key de Claude»; «sí a tus dos preguntas»):
  1. Una sola puerta a la IA con proveedor intercambiable: si hay clave de Claude se usa Claude; si no, NVIDIA; si no hay ninguna, se avisa en español y no se simula nada. Si Claude falla, nunca se pasa sola a NVIDIA.
  2. NVIDIA solo funciona en la versión de pruebas (la app sin empaquetar). En la app instalada del cliente nunca se lee la clave de NVIDIA (se mantiene D-0027).
  3. La app tendrá un botón «Probar la conexión» en Ajustes (pasa por ANBU 9 y revisión doble, porque toca claves).
  4. Herramientas primero, IA solo para entender: sacar el texto del PDF (que siempre crea el cliente), transcribir, quitar silencios, el costo, la duración o resolución de las tomas y la tabla destino → sello se hacen sin IA de pago; la IA solo interpreta (clasificar, guion, elegir tomas, comentarios, revisar la voz).
- **Consecuencias**: el adaptador de Claude queda listo, pero las tareas de `AIEngine` con Claude y del costo por video no se marcan en `docs/PLAN.md` hasta probarlas con la clave del cliente. Si algún día NVIDIA tuviera que ir en la app entregada, haría falta un plan comercial de NVIDIA (gasto de nivel 1) y avisar al cliente por escrito.

### D-0053 · 2026-11-13 · Prueba real de la IA con una sección pequeña de Ajustes; mensaje «falta la clave» sin «video en pausa»; antivirus, más tarde
- **Contexto**: la app no tiene pantalla de Ajustes y la prueba real de la conexión (D-0052) necesita pegar la clave de NVIDIA y pulsar «Probar la conexión». ANBU 7 notó que el mensaje de `sin_clave` dice «el video quedó en pausa» también en la prueba, donde no hay video. La pieza nativa de rollup desapareció por tercera vez (E-0038).
- **Decisión** (Gregory, 2026-11-13: eligió «Sección pequeña de IA (Recomendado)» y «Más tarde» para el antivirus; «bien, apruebo tu recomendación»):
  1. Se construye ahora solo la sección «IA» de Ajustes (campo para la clave y botón «Probar la conexión»), con la marca de BVT y revisión de ANBU 7 y ANBU 9; el resto de Ajustes llega con los pasos 8 a 12.
  2. El mensaje general de `sin_clave` pierde «el video quedó en pausa»; esa frase la añade la cola solo cuando haya un video parado.
  3. La revisión del antivirus (cuarentena a las 14:20) queda para más tarde.
- **Consecuencias**: la prueba real de la conexión se hace con Gregory en la app, no por terminal. Si Gregory quiso decir otra cosa con el punto 2, se corrige en la próxima sesión.

### D-0054 · 2026-11-13 · Ajustes de IA: prueba con tope de 90 s, «falta la clave» neutro, etiqueta «Guardada» y NVIDIA rechazada al guardar en la app instalada
- **Contexto**: revisión de la sección «IA» de Ajustes. ANBU 7: el texto «puede tardar hasta un minuto y medio» no es cierto (NVIDIA puede esperar hasta 300 s); el mensaje «Pídele a soporte que la ponga en Ajustes» choca con la pantalla de Ajustes; el boceto decía «Conectada», pero nada se comprueba al guardar. ANBU 9: en la app instalada todavía se puede guardar la clave de NVIDIA (aunque la traba impide usarla).
- **Decisión** (Gregory, 2026-11-13, eligió las cuatro opciones recomendadas):
  1. «Probar la conexión» tiene su propio tope de 90 s; si se pasa, sale el mensaje de «tardó demasiado».
  2. Mensaje de `sin_clave`: «Falta la clave de la IA. Agrégala en Ajustes, en la sección Inteligencia artificial.» (sustituye al de D-0053, punto 2).
  3. La etiqueta verde de una clave dice «Guardada», no «Conectada» (cambio sobre el boceto aprobado: solo se sabe que existe, no que funcione).
  4. En la app instalada, guardar la clave de NVIDIA se rechaza también (doble candado con D-0027).
- **Consecuencias**: tercera vuelta corta de la conexión con estas cuatro, el hallazgo medio de ANBU 10 (causa de los fallos de antes de llamar) y los avisos de ANBU 7, con pruebas de ANBU 4 primero.

### D-0055 · 2026-11-13 · Prueba real aprobada; la rama de la IA no se une tras la 2.ª devolución de la revisión doble
- **Contexto**: la prueba real de Gregory salió bien («Funciona. Respondió NVIDIA (modelo mistralai/mistral-large-4-1t-a52b) en 51,1 s.»). La revisión doble (santa-method), pedida por Kakashi porque el cambio toca claves, devolvió dos veces: 1.ª ronda, la pausa del botón se saltaba tras errores que sí llegaron al servicio (arreglado); 2.ª ronda, el aviso de un fallo al guardar la clave puede mostrar una ruta con el usuario de Windows (E-0044). La sesión iba por el 40 % de su ventana.
- **Decisión** (Gregory, 2026-11-13):
  1. Con la clave de NVIDIA, la copia la hace Claude desde `~/.aloio/nvidia.key` a la caja fuerte de la versión de pruebas, sin mostrarla («sí, hazlo tú así como dices»).
  2. El mensaje de un modelo mal escrito se queda como está («La app armó mal el pedido a la IA. Avisa a soporte.»).
  3. Tras la 2.ª devolución: cerrar la sesión y arreglar E-0044 al empezar la próxima, con prueba de ANBU 4 y revisión doble con revisores nuevos; la rama `trabajo/2026-11-13-0835` no se une a `main` hasta entonces (eligió «Cerrar y arreglar mañana (Recomendado)»).
- **Consecuencias**: `main` queda como estaba; la rama sube a GitHub con todo lo hecho.

### D-0056 · 2026-11-13 · Conexión con la IA unida a `main`; textos menores para más tarde; seguir con el paso 8 de la interfaz
- **Contexto**: tras el corte del editor (E-0046) se completó la 3.ª revisión doble (A y B APROBADO, 774 pruebas). Kakashi APROBADO para unir. Quedaron bajos de textos (B1, B2 y el mensaje fijo de la clave) y Kakashi dejó un archivo suelto fuera del repositorio.
- **Decisión** (Gregory, 2026-11-13):
  1. Unir la rama `trabajo/2026-11-13-0835` a `main` («si unelo»). Cumple lo que pedía D-0055, punto 3.
  2. Borrar el archivo suelto `tmp_ai_index.bak` («si borralo»).
  3. Los textos menores de la revisión se dejan para más tarde.
  4. Avanzar en el plan de la interfaz (`docs/planes/2026-11-04-interfaz-react.md`) antes que en la fase 2 de IA: siguiente, el paso 8. Con poco uso de cuenta restante, hacer solo la pieza más pequeña: el historial de deshacer y rehacer.
- **Consecuencias**: `main` tiene la conexión con la IA (sigue sin marcarse en `PLAN.md` hasta probar con Claude). El paso 8 queda en curso: faltan `cambios.ts` y `guardarPlan.ts`, con ANBU 9 y Kakashi al cerrarlo.

### D-0057 · 2026-11-13 · Los 2 videos nuevos del cliente: Turquía Icónica y Europa Soñada con la P2 v1.5
- **Contexto**: el cliente mandó voz, itinerario y tomas de Turquía Icónica y Europa Soñada (carpeta `videos nuevos/`, fuera de git). Gregory pidió hacerlos con la plantilla 2 y con un título alusivo al lugar.
- **Decisión** (Gregory, 2026-11-13):
  1. Plantilla 2 v1.5 para los dos, empezando por Turquía.
  2. Las tomas del cliente van primero; lo que falta lo descarga Gregory de Envato («me parecen suficientes»).
  3. Turquía v1 recibida con «bien, procede con el otro video».
- **Decisiones de montaje** (propuestas por Claude, a la espera de que Gregory las confirme):
  1. Sello `turquia` nuevo en `header.title_styles`: «Turquía» en **Miskan** (de `FUENTES/`, licencia solo personal: comprar la comercial a Wildan Type antes de pautar) y «ICÓNICA» en Montserrat. Hidayatullah y Mahaputra son solo personales; las de Google Fonts probadas no evocan Turquía.
  2. Kicker «VIAJE GRUPAL 2027 - SEMANA SANTA» en los dos (el PDF de Europa lo dice; Turquía cae en las mismas fechas).
  3. `cli_pamukkale.mp4` del cliente no se usa: 720p, movimiento de dron y agua y vapor demasiado perfectos (parece IA o de banco).
  4. Kusadasi sin toma en Turquía: la frase va sobre el grupo en el mercado, no sobre un mar de otro sitio.
  5. Si la voz no dice la fecha, `fecha_en` va ~1,5 s después de que vuelve el header (Turquía) o en la palabra del precio (Europa).
- **Consecuencias**: Turquía v1 terminada (`pruebas/turquia-iconica-p2-v1/`). Europa Soñada v1 en borrador a falta de 3 tomas de Envato (Heidelberg, Titlis y Niza).

### D-0058 · 2026-11-18 · Reglas de los cambios de la asesora (paso 8)
- **Contexto**: la revisión de la primera vuelta del paso 8 dejó cuatro preguntas que solo podía decidir Gregory.
- **Decisión** (Gregory, 2026-11-18; las cuatro recomendadas):
  1. Quitar una toma cuyo corte lleva un destello o un barrido **se rechaza** y se explica por qué (el efecto no se borra solo).
  2. En la Plantilla 1, **el precio y las fechas son obligatorios**; la nota del precio puede quedar vacía.
  3. El precio tiene que verse **al menos 2 s**.
  4. En una Plantilla 2 sin precio, moverlo **se rechaza** con «Este video no muestra precio».
- **Consecuencias**: construido en la segunda vuelta (`da3ca58`), con pruebas y sabotajes. La tercera vuelta extiende la 4 a cambiar el precio o las fechas de un video que no los muestra.

### D-0059 · 2026-11-19 · Permisos abiertos, modo automático apagado y lo que el cliente no pide no se toca
- **Contexto**: Gregory tenía que aprobar cada paso («no quiero tener que estar diciendo que sí a cada rato»), y con el modo automático los agentes no arrancaban (E-0051).
- **Decisión** (Gregory, 2026-11-19):
  1. «Autorizo todo»: permisos abiertos en `.claude/settings.local.json` (personal, fuera de git). Siguen preguntando solo `git push --force`, `git push origin main` y `git reset --hard`. Siguen en pie sus reglas: instalar algo nuevo (regla de oro) y unir a `main` piden su «sí».
  2. Context Mode se queda; se apaga el modo automático, que con los permisos abiertos ya no ahorra preguntas.
  3. Los destellos de Japón P2 (3 escritos más 3 automáticos del motor) no se tocan mientras el cliente no pida cambios en ese video.
- **Alternativas**: quitar Context Mode (los agentes funcionarían con el modo automático, pero se pierde el ahorro de memoria y hay que cambiar su regla global). Se descartó por recomendación de Claude.
- **Consecuencias**: los agentes arrancan sin preguntas; la sesión avanza sin pedir aprobación en los pasos intermedios.

### D-0060 · 2026-11-20 · Europa Soñada queda parada
- **Contexto**: Europa Soñada P2 v1 quedó en borrador el 2026-11-13 a falta de 3 tomas de Envato (Heidelberg, Titlis y Niza), y era el primer punto de los próximos pasos.
- **Decisión** (Gregory, 2026-11-20): «olvida Europa Soñada; si el cliente no pide arreglos, no hay». No se buscan ni se cambian las 3 tomas provisionales mientras el cliente no pida cambios en ese video.
- **Consecuencias**: sale de los próximos pasos y de lo que se espera de Gregory. Se sigue con la tercera vuelta del paso 8.

### D-0061 · 2026-11-20 · Paso 8, cuarta vuelta: lo que decidió Claude (a confirmar por Gregory)
- **Contexto**: ANBU 9 y ANBU 10 devolvieron la tercera vuelta; quedaban tres casos sin regla.
- **Decisión** (Claude, recomendada; Gregory puede cambiarla):
  1. Cambiar las ciudades de salida se rechaza si en el plan como queda hay segunda franja propia, también si la franja se pone en el mismo cambio. Mandar las salidas sin tocarlas sigue valiendo. Se dividió la prueba vieja de `edlCambios2` que lo aceptaba.
  2. El largo de los textos del tour se mide tal como llegan (con los espacios de los bordes): miles de espacios se rechazan. Se ajustó la prueba vieja T12.
  3. Cortar una toma cuyo clip ya era demasiado corto se rechaza con un mensaje claro (ANBU 10 B1): es el precio de mirar los clips toma por toma.
  4. Riesgo aceptado (ANBU 9 E de la segunda vuelta): `guardarPlan` lee el plan del disco por su ruta, no del archivo ya revisado.
- **Consecuencias**: construido en la cuarta vuelta del paso 8, con pruebas.

### D-0062 · 2026-11-23 · Criterio para cortar las vueltas de revisión y respuesta a D-0061
- **Contexto**: el paso 8 iba por la cuarta vuelta de revisión y en cada una los revisores encontraban algo nuevo; Gregory preguntó «¿por qué tantas vueltas?» (2026-11-20). Se le explicó con ejemplos y contestó el 2026-11-23.
- **Decisión** (Gregory):
  1. **Criterio de corte (aceptado):** solo abre otra vuelta un hallazgo alto o medio que toque el precio, los textos del video, la cara de la asesora o un archivo fuera de la carpeta del video. Todo lo demás se copia entero al diario y al plan, y se arregla en el paso siguiente (en el paso 8, en el paso 9).
  2. **D-0061, punto 1 (cambiado):** la asesora **sí** puede cambiar las ciudades de salida aunque el sello lleve segunda franja propia y no se vean en el video; el cambio se guarda. Hay que quitar el rechazo del panel y del guardado, con pruebas de ANBU 4 primero.
  3. **D-0061, punto 2 (confirmado):** el largo de los textos del tour cuenta los espacios de los bordes.
- **Alternativas**: que cualquier hallazgo alto o medio abra otra vuelta, o que todos la abran (más lento); rechazar el cambio de salidas con aviso (era la propuesta de Claude).
- **Consecuencias**: los hallazgos de ANBU 9 y ANBU 10 sobre la cuarta vuelta se clasifican con este criterio; el cambio de las salidas se hace en esta sesión.

### D-0063 · 2026-11-23 · Aviso al cambiar las salidas que el video no muestra
- **Contexto**: con D-0062 la asesora puede cambiar las ciudades de salida aunque la segunda franja propia del sello las tape (por ejemplo, «VIAJE GRUPAL 2027»); el cambio se guarda y no se ve, sin decirle nada (ANBU 10 B6 de la quinta vuelta del paso 8).
- **Decisión** (Gregory): se guarda el cambio y el panel le avisa, sin rechazar: «en este video no se ven las ciudades de salida, porque la franja dice "<la franja>"».
- **Alternativas**: guardar sin avisar (como estaba) o esconder la casilla de las salidas en esos videos.
- **Consecuencias**: se construye en el paso 9, con pruebas de ANBU 4 primero.

### D-0064 · 2026-11-23 · Las nueve respuestas de Gregory para el paso 9
- **Contexto**: el plan del paso 9 (`docs/planes/2026-11-23-paso9-panel.md`, ANBU 1) dejó nueve preguntas; se le explicaron en llano con la recomendación de cada una.
- **Decisión** (Gregory: «Aceptar todas»):
  1. Se prepara un boceto corto de las piezas que el boceto C no dibuja (una casilla por cada texto que sale en el video, «Poner el precio aquí», «Empieza en» al cambiar una toma, la lista de canciones con «Usar esta»); no se construyen hasta que lo apruebe.
  2. «Bloquear pista», «Cambiar nombre» y «Ver el clip completo» se ven apagados con «Pronto»; «Añadir material» abre en la PC la carpeta del destino.
  3. Cada cambio se guarda solo; si no se puede guardar, el panel lo dice y vuelve a como estaba.
  4. En una P2 que muestra la fecha pero no el precio, la asesora puede mover el momento de la fecha.
  5. La fecha puede aparecer en cualquier segundo (como en Turquía), no solo en un corte.
  6. La onda del sonido en la línea de tiempo, después (hueco con aviso).
  7. Los destellos que la P2 pone sola, por ahora solo un aviso; dibujarlos, después.
  8. Investigar herramientas de prueba de pantallas al cerrar el paso 9, sin instalar nada sin la regla de oro.
  9. Un video que espera en la cola se puede corregir; mientras se crea, el panel se ve pero no deja cambiar nada.
- **Alternativas**: las que el plan describe en cada pregunta.
- **Consecuencias**: los tramos 1 a 7 pueden empezar (con la revisión del plan por Kakashi); los tramos 8 y 10 esperan a que Gregory apruebe el boceto de las piezas nuevas.

### D-0065 · 2026-11-24 · Paso 9, tramos 1a y 1b: lo que decidió Gregory
- **Contexto**: al cerrar el tramo 1a quedó un rechazo de más (ANBU 10 B1: el panel no dejaba poner la fecha justo donde termina la asesora); en el 1b, Kakashi propuso un tope fijo de tomas. Además, con el modo automático encendido los agentes no arrancan a la primera (E-0053).
- **Decisión** (Gregory):
  1. «Sí»: el B1 entra en el tramo 1b (una línea en `vista.ts`, con su prueba primero).
  2. «Sí»: unir los tramos 1a y 1b a `main` en cuanto Kakashi los aprueba.
  3. «Sí»: tope de 2000 tomas por video, contadas antes de revisar nada (en vez de «el doble de las del disco más 50»).
  4. El modo automático se queda encendido: «intenta arrancarlos hasta que puedas». Cada agente nuevo se repite una vez con el texto exacto del rechazo; retomar con SendMessage no se rechaza.
- **Alternativas**: dejar B1 para más tarde; un tope relativo al plan del disco; apagar el modo automático.
- **Consecuencias**: tramos 1a y 1b en `main`. Las lecturas de Kakashi del 1b (provisional, minuto 60, mayúsculas, cortar y quitar) quedan en el plan del paso 9.

### D-0066 · 2026-11-24 · Gregory aprueba el boceto de los añadidos al panel (tramo B del paso 9)
- **Contexto**: D-0064 punto 1 pedía un boceto corto de lo que el boceto C no dibuja antes de construir los tramos 8 a 10. Boceto en `docs/bocetos/2026-11-23-panel-anadidos/boceto-anadidos.html`, contra su lista `LISTA.md` (B1 a B14), con datos de Turquía Icónica P2. ANBU 7 lo devolvió en la primera vuelta (3 altos: la fecha solo dentro del sello con las fechas, la franja naranja es una sola con dos momentos, la fecha y el precio entran juntos y el precio es obligatorio) y lo aprobó en la segunda (`163c28b`).
- **Decisión** (Gregory, tras verlo al lado del boceto C: «si apruebo»): se aprueba el boceto tal como está. Los tramos 8 a 10 pueden empezar.
- **Pendiente**: qué nombre ve la asesora para cada video en «Cambiar toma» (recuadro «Por decidir» del B3): el nombre del archivo (recomendado por ahora) o uno en palabras de la agencia, que hoy la app no guarda.
- **Consecuencias**: los bajos de la segunda vuelta de ANBU 7 van a los tramos 8 y 10: el texto de «Por qué» del guardado es de ejemplo (la app muestra el motivo real); las flechas del teclado tienen que mover la elección en la lista de videos; el sello pequeño usa letra de 7 a 8 px (agrandarlo si cuesta leerlo); y en una P2 sin precio el mínimo de 2 s dice «El precio» y debería decir «La fecha» (`cambios.ts` l. 111 y 723).

### D-0067 · 2026-11-24 · Gregory deja trabajar a la sesión sola
- **Contexto**: tras unir el tramo 1c y el boceto B, Gregory pidió seguir con el tramo 2a y se fue de la PC.
- **Decisión** (Gregory: «dejaré la pc trabajando sola, no te detengas nunca, cuando termine el agente sigue trabajando según tu
  recomendación, apruebo todo a partir de ahora sin detenerte nunca»): la sesión sigue el plan tramo a tramo y une a `main` lo que
  Kakashi aprueba, sin preguntar en cada paso.
- **Límites que se mantuvieron**: no instalar nada nuevo (regla de oro), no tomar decisiones que son de Gregory (el nombre de los videos
  en «Cambiar toma» sigue pendiente) y no cambiar lo ya aprobado fuera del plan.
- **Consecuencias**: el tramo 2a se construyó, revisó en dos vueltas, aprobó y unió (`6a589cd`). Kakashi confirmó las decisiones del
  constructor del 2a (están en el plan del paso 9).

### D-0068 · 2026-11-25 · Plantilla 4 «Black Friday · lista de ofertas»
- **Contexto**: Cristian pidió 3 videos de ofertas de Black Friday a partir del reel de otra agencia (audios y copy en `NUEVA PLANTILLA/`).
- **Decisión** (Gregory): plantilla nueva sin voz (gancho, un bloque por tour con precio regular tachado y precio Black Friday, cierre con logo), con **tomas épicas** (monumentos, aéreas, 4K) y no de celular, «que se apegue más a la plantilla original» (memoria «footage-black-friday»). Música que puso Gregory (Hugel, «Jamaican (Bam Bam)», 123 BPM) con los cortes en el golpe y el drop en el primer tour. Títulos de destino primero con adornos grandes; el cliente los vio «un poco estrambóticos» y se rehicieron sobrios (fuente legible del lugar + filete de oro con un símbolo pequeño). Collage de franjas horizontales en las auroras y en Argentina y Brasil («el collage está perfecto»).
- **Consecuencias**: `templates/plantilla-4/`, `tools/recetas/p4_render.py`, `tools/recetas/p4_titulos.py`. Videos finales en `NUEVA PLANTILLA/VIDEOS FINALES/`. Pendiente con Cristian: el gancho «sin visa» del video 3 y la licencia de la música para pautar (comercial).

### D-0069 · 2026-11-25 · Skill «logo-design» instalada, fijada y sin la biblioteca de marcas
- **Contexto**: Gregory propuso github.com/kaankiziltug/logo-design-skill para diseñar los títulos de destino.
- **Decisión** (Gregory: «si», tras la revisión de la regla de oro): se copiaron a `~/.claude/skills/logo-design/` solo el SKILL.md, las guías y los programas, fijados al commit `e9eaddc` (MIT, sin avisos de seguridad, programas sin conexión a internet). Sin el instalador de skills (fallos de `simple-git`) y sin los 1.432 logos de marcas (solo referencia y con derechos de terceros).
- **Consecuencias**: `p4_titulos.py` usa su `render_png.py` (Chrome sin ventana) para pasar los SVG a PNG. Es herramienta de desarrollo, no va dentro de la app.

### D-0070 · 2026-11-30 · La plantilla 4 (Black Friday) es oficial y debe estar en la app
- **Contexto**: Cristian aprobó «por ahora» los 3 videos de Black Friday (D-0068).
- **Decisión** (Gregory): la P4 pasa a plantilla oficial (v1.0) y tiene que estar en la app. Hoy solo se hace con la receta del carril B.
- **Consecuencias**: planes, gráficos, títulos y medidas aprobados en `referencia/plantilla-4-v1/`; el collage y los títulos de destino pasan de la receta a `template.json`. En `docs/PLAN.md`, fase 4: «P4 en la app» (motor, test golden y pantallas). Gregory pidió seguir primero con el tramo 3 del paso 9.

### D-0071 · 2026-11-30 · Regla de oro: se trabaja con el modo automático encendido
- **Contexto**: se le pedía a Gregory apagar el modo automático para lanzar agentes.
- **Decisión** (Gregory): «autorizo a lanzar lo que sea necesario con el modo automático activado, es una regla de oro».
- **Consecuencias**: se lanzan los agentes y trabajos necesarios sin pedirle que lo apague. No cambia los controles: si el modo automático rechaza algo, se sigue lo que diga el rechazo y se le cuenta. Instalar algo nuevo sigue necesitando su «sí».

### D-0072 · 2026-11-30 · Letras de la P4, historial, P3 y clave de la IA
- **Contexto**: preguntas que dejó Kakashi al aprobar la P4 (D-0070), con sus licencias ya explicadas a Gregory.
- **Decisión** (Gregory): «las letras, olvida las licencias y no las cambies, así está bien»; las tres letras quitadas se dejan en el historial de GitHub; la P3 queda pendiente («esa plantilla aún no se decide»); todavía no hay clave de Anthropic, así que las pruebas siguen con NVIDIA («probaremos que funciona bien con la de NVIDIA»).
- **Consecuencias**: las letras de la P4 se quedan y no se vuelve a preguntar; la lista de licencias sigue en `referencia/plantilla-4-v1/ENTREGA.md` como dato. La fase 2 avanza con NVIDIA, solo para pruebas (D-0027, D-0052).

### D-0073 · 2026-12-02 · Menos revisores donde no hay riesgo y solo lo grave devuelve un tramo
- **Contexto**: el paso 9 lleva 8 de 18 tramos en 9 días; Gregory: «siento que es infinita esta fase». Cada tramo pasa por 3 o 4 revisores y a veces dos vueltas, y los hallazgos anteriores al tramo (como A-1 del tramo 4) lo alargan.
- **Decisión** (Gregory, «bien así como recomiendas»), cambia D-0062 desde el tramo 3b:
  1. **Revisores según el riesgo.** Un tramo que solo cambia pantallas y no toca archivos, rutas, red, claves, el motor ni el guardado lo revisan ANBU 7 y Kakashi. Los que tocan algo de eso siguen con sus revisores de siempre (ANBU 5, 9, 10 según el caso). Kakashi clasifica cada tramo al empezar.
  2. **Solo un hallazgo alto abre otra vuelta.** Los medios, los bajos y lo que ya existía antes del tramo se copian enteros a una lista aparte («Para el paso 10» del plan) y se arreglan juntos en un tramo de limpieza. Excepción: un hallazgo alto anterior al tramo no lo devuelve, pero se arregla en commit propio antes del siguiente tramo que toque ese código.
- **Alternativas**: seguir con D-0062 tal cual (más lento); juntar tramos pequeños de pantalla (no elegida por ahora).
- **Consecuencias**: la segunda vuelta del tramo 4, ya empezada, termina con los puntos de su lista. El plan de «P4 en la app» nace con este criterio. Se recorta el tiempo de revisión de los tramos de pantalla (6 a 12 según su clase).

### D-0074 · 2026-12-02 · Juntar tramos del paso 9 en grupos para revisarlos de una vez
- **Contexto**: el A-2 del 3b llevó dos vueltas, y en cada una se corrió varias veces la batería completa del motor (6 min) y cada revisor tardó de 8 a 10 min. Gregory: «agrupa para que agilicemos porque tardamos demasiado tiempo».
- **Decisión** (Gregory, «si porfavor agrupa»), suma a D-0073 la alternativa que D-0073 dejó sin elegir. Los tramos que quedan del paso 9 se construyen y se revisan por grupos (una ronda de revisores y una de Kakashi por grupo, un solo merge):
  1. **3b + 4L** (motor; ANBU 5, 9 y 10 según el caso). El A-2 del 3b, ya en su 2.ª vuelta, termina primero.
  2. **6** solo (puente entre la ventana y los archivos: seguridad).
  3. **7** solo.
  4. **8 + 9** (pantalla: ANBU 7 y Kakashi, D-0073).
  5. **10a + 10b** (pantalla: ANBU 7 y Kakashi).
  6. **11** solo («Probar video» llama al motor) y **12** solo (aprobación de Gregory).
- Dentro de un grupo, cada tema sigue con sus pruebas de ANBU 4 vistas fallar y su commit propio, para saber qué rompió qué. Si un hallazgo alto toca solo un tema, ese tema puede salir del grupo y el resto sigue.
- **Alternativas**: tramo por tramo (más lento); grupos más grandes (más riesgo de que un alto frene todo y de que la revisión pierda fallos).
- **Consecuencias**: de 10 rondas a unas 6 para cerrar el paso 9; a ojo, 2 o 3 días de trabajo menos. Kakashi revisa contra estos grupos.

### D-0075 · 2026-12-02 · Lo que sale de la voz se limpia y se avisa; lo que escribe la agencia para el video
- **Contexto**: tramo 3b, subtítulos hablados. El plan pedía que ANBU 1 propusiera qué hacer con los caracteres raros de la transcripción; ANBU 4 dejó pruebas con «decision_pendiente» y señaló que las marcas del ASS y los saltos en las palabras de la transcripción también vienen de la voz.
- **Decisión** (Gregory, «Quitarlo y avisar»): todo lo que sale de la transcripción (palabras de la P2 y subtítulos de la P1) se limpia: caracteres prohibidos, marcas del ASS y saltos de línea se quitan del subtítulo y se avisa en llano por el mensaje de avance; el video no se para. Lo que escribe la agencia en el plan (`reemplazos`, `unir_palabras`) sí para el video con aviso en llano, porque se puede corregir.
- **Alternativas**: parar el video también por la transcripción (la asesora quedaría bloqueada sin poder corregirlo).
- **Consecuencias**: las pruebas de ANBU 4 que paraban el video por marcas o saltos en las palabras de la transcripción pasan a exigir que se quiten y se avise.

### D-0076 · 2026-12-03 · Tramo 6 del paso 9 (el puente del panel): lo que decidió la sesión y confirmó Kakashi
- **Contexto**: el tramo 6 conecta la ventana con el guardado, «Probar video» y las miniaturas (`src/main/panel/puentePanel.ts`, canales `panel:abrir`, `panel:guardar`, `panel:probar` y `panel:miniaturas`). Quedaban dudas del plan y de la revisión; ANBU 10 lo devolvió con dos medios (M1 y M2) y D-0073 dice que solo un alto abre vuelta.
- **Decisión** (sesión principal, confirmada por Kakashi):
  1. **B-4 de ANBU 9:** el plan se pasa por JSON dentro del `try` del guardado (`structuredClone` conserva `undefined` y `-0`, que el guardado trata distinto).
  2. **Duraciones:** se miden al guardar y solo las de los clips del plan.
  3. **Medidas de la plantilla, palabras de la transcripción (P2) y nombres de piezas de `template.json`** salen del 6 (no tenían pruebas) y pasan al **tramo 8**, con la condición de Kakashi de que esa parte la revise también ANBU 9 (lee archivos; ya escrito en el plan del tramo 8).
  4. **El preload pasa a `import * as electron`** (B1 de ANBU 9): la prueba que lo vigila busca texto y se puede esquivar; se corrige en el paso 10 con una prueba con un `contextBridge` falso.
  5. **Un medio abrió vuelta en el tramo 6** aunque D-0073 dice «solo alto»: el plan del paso 9 pone el 6 entre los que abren vuelta con un medio, M1 (decía «listo» y mostraba el video viejo) y M2 (escondía la causa real del fallo) los vería la asesora y eran baratos. 2.ª vuelta corta: pruebas de ANBU 4, arreglo y solo ANBU 10 revisa.
- **Alternativas**: dejar M1 y M2 para el paso 10 (D-0073 al pie de la letra).
- **Consecuencias**: tramo 6 aprobado en dos vueltas. **Pregunta pendiente para Gregory (de Kakashi):** en los tramos de seguridad (puente, guardado), ¿un medio abre otra vuelta o solo un alto? Informes enteros: `docs/planes/2026-12-03-tramo6-informes.md`.

### D-0077 · 2026-12-03 · Precisión de D-0074: qué se hace a la vez y quién corre la batería completa
- **Contexto**: al abrir la sesión, Gregory pidió recordar lo acordado el 2026-12-02 sobre «hacer cosas a la vez» y la batería de pruebas. No estaba entero en la bitácora; se sacó de la conversación grabada. No es decisión nueva: es lo que dijo Gregory el 2026-12-02 y no se apuntó.
- **Decisión** (Gregory, 2026-12-02):
  1. Los tramos van por grupos (D-0074).
  2. Dentro de un grupo, dos constructores y los revisores trabajan a la vez («no está bien, seguimos así»).
  3. ANBU 4 corre solo las pruebas del tema que toca; la batería completa se corre una vez cuando terminan los constructores.
  4. Cada revisor y Kakashi siguen corriendo la batería por su cuenta («me parece bien que lo hagan los agentes»).
- **Alternativas**: que solo Kakashi corra la batería completa (más rápido; Gregory prefirió mantener que la corran los revisores).
- **Consecuencias**: así se trabajó el tramo 6. Lección: lo que Gregory decide de palabra sobre cómo se trabaja se apunta en `DECISIONES.md` en la misma sesión.

### D-0078 · 2026-12-03 · Europa Soñada vuelve: el cliente pide cambios de texto (pasa a «Monumentos de Europa»)
- **Contexto**: D-0060 dejó Europa Soñada parada «si el cliente no pide arreglos». El cliente los pidió el 2026-12-03 (Gregory los trajo): quitar «SEMANA SANTA» del kicker, nuevo nombre «Monumentos de Europa», tres fechas (11 al 28 de marzo, 01 al 19 de julio y 14 al 31 de octubre) en el inicio y en el cierre, mantener la franja de salidas de Santo Domingo y New York, y «Desde $3,790 P/P». La voz no se toca.
- **Decisión**: v2 en `pruebas/europa-sonada-p2-v2/` cambiando **solo los gráficos**: la base de imagen y la mezcla de audio son las de la v1 (audio idéntico, imagen idéntica fuera del header). La P2 aprende a poner varias fechas en el cierre (lista `fechas`, al 80 %, con el precio bajo la última). Para la franja del inicio Claude eligió «3 FECHAS: MARZO, JULIO Y OCTUBRE», porque con los tres meses y «- RESERVAS ABIERTAS» no cabe (1127 px de 950 posibles); **a confirmar por Gregory**.
- **Alternativas**: volver a renderizar todo con `p2_render.py` (habría metido el encuadre del Louvre corregido y otros cambios no pedidos; descartado por la lección de no cambiar más de lo pedido); «3 FECHAS - RESERVAS ABIERTAS» o «MARZO, JULIO Y OCTUBRE» para la franja.
- **Consecuencias**: las 3 tomas provisionales de la v1 (Heidelberg, Titlis, Costa Azul) siguen igual; no se tocan sin pedido del cliente.

### D-0079 · 2026-12-03 · Turquía Icónica v2: cambios de texto del cliente
- **Contexto**: el cliente pidió quitar «SEMANA SANTA» del kicker, salidas desde New York y Panamá, y dos fechas (19 al 29 de marzo y 01 al 11 de octubre). Resuelve la pregunta abierta «Turquía: confirmar VIAJE GRUPAL 2027 - SEMANA SANTA».
- **Decisión**: v2 en `pruebas/turquia-iconica-p2-v2/` igual que D-0078: solo gráficos sobre la base y la mezcla de la v1. Franja del inicio «19 AL 29 MARZO Y 01 AL 11 OCTUBRE» (caben las dos fechas; «RESERVAS ABIERTAS» sale porque no cabe). Precio sin cambios.
- **Consecuencias**: queda abierta la toma de Kusadasi (no se pidió).

### D-0080 · 2026-12-04 · Video de pizarra blanca del «paso a paso» (idea nueva del cliente) y skill whiteboard-animation
- **Contexto**: el cliente quiere pasar a video explicativo de pizarra el carrusel de WhatsApp «Tu viaje, sin estrés» (confirmación en 24 h, visado, planificación, todo listo para despegar), que usa en su etapa de «nutrición» (6–7 envíos en 10 días). Referencia de formato: un video de pizarra de 67 s sobre campañas de WhatsApp (dibujos a color, texto que se escribe, voz en off). Material en `el video del carrousel/` (fuera de git); análisis en `pruebas/carrusel/analisis/`.
- **Decisión**: formato **horizontal 16:9** como la referencia, con un peso máximo de **150 MB** (Gregory; primero dijo vertical y lo cambió en la misma conversación). Se instala **solo en este proyecto** la skill `whiteboard-animation` (iart-ai/explainer-video-skills, licencia MIT, `.claude/skills/whiteboard-animation/` + `skills-lock.json`), revisada antes: solo instrucciones, sin programas que corran solos, sin claves ni envío de datos; idéntica a la copia revisada. Cuando haya un video aprobado se crea la plantilla.
- **Pendiente**: el guion ajustado del cliente (pidió no empezar antes) y la voz; de dónde salen los dibujos (IA, Envato o hechos con código: choca con «no se genera video con IA», a decidir por Gregory); la skill pide Playwright o Remotion para exportar: cualquiera de los dos se revisa antes de instalar (Remotion pide licencia de empresa por encima de 3 personas).

### D-0081 · 2026-12-04 · Voz clonada de la asesora con Voicebox, solo para videos de pizarra
- **Contexto**: Gregory pidió usar la voz clonada de la asesora para el video de pizarra (D-0080). No existía ninguna clonación en esta PC ni en los registros; el cerebro tenía aprobado Voicebox (D-0077 del cerebro) para ADJUDICADO. Gregory: «instala Voicebox y clona la voz»; el permiso de la asesora lo da la empresa cliente con su pedido («ya con sus órdenes es suficiente»).
- **Decisión**: **excepción a la regla «no se genera voz con IA», solo para los videos de pizarra**; los reels de tours siguen con voz real. Voicebox 0.7.2 instalado para el usuario (sin admin) desde el instalador oficial de GitHub (huella sha256 igual a la publicada). Clon con 9 s limpios de la voz real de la asesora (P1 Japón, `r1.mp4` 32,0–40,95 s) y el modelo Qwen3-TTS 1.7B Base (Apache-2.0, uso comercial; solo archivos safetensors). Receta: `tools/recetas/voz_voicebox.py`.
- **Protecciones (fallos conocidos revisados)**: el servidor se arranca solo en 127.0.0.1 y nunca con acceso remoto (fallos abiertos #934/#1002/#1088 del acceso remoto); solo modelos oficiales que baja el propio Voicebox y nunca voces ni modelos importados de internet (CVE-2026-4372, CVE-2026-5241 y CVE-2026-9856 de transformers ≤ 4.57.6, que se activan al abrir un modelo trampa).
- **Consecuencias**: el video de pizarra lleva la voz clonada; Voicebox no entra en la app que se vende (es herramienta de producción, como Hypit). Revisar de nuevo cuando Voicebox suba transformers a ≥ 5.10.

### D-0082 · 2026-12-09 · Pizarra «Tu viaje, sin estrés» v2: cambios del cliente
- **Contexto**: el cliente vio la v1 («quedó nítido») y pidió por nota de voz y por escrito: el video se manda **antes** de reservar (cuando el cliente solo dijo «me interesa»), así que el inicio no puede decir «¿Ya reservaste tu viaje?»; el cierre debe empujar a reservar; su CRM acepta videos de 15–16 MB como máximo.
- **Decisión**: v2 en `pruebas/carrusel/v2/BVT_Pizarra_TuViajeSinEstres_v2.mp4` (59,9 s, 7,9 MB, −14,7 LUFS). Inicio: voz «¿Estás pensando viajar con nosotros?» (texto de la nota escrita, que manda sobre la idea del audio de «ya seleccionaste»), título igual y el boleto pasa de «RESERVADO» a «TU VIAJE». Cierre: voz y texto «¿Quieres garantizar tu cupo hoy?». Escenas 2 a 6 sin cambios (misma voz). Voces nuevas elegidas entre 3 tomas por texto exacto (dos transcriptores) y tono más cercano al resto (219 Hz y 211 Hz frente a 218 Hz).
- **Consecuencias**: el límite de peso para estos videos pasa a ser **15 MB** (antes 150 MB, D-0080); la v2 cumple sin comprimir de más.

### D-0083 · 2026-12-09 · Pizarra «Tu viaje, sin estrés» v3: segunda ronda del cliente
- **Contexto**: en 4 notas de voz el cliente pidió (1) devolver «¿Y ahora te preguntas qué sigue?» después de «¿Estás pensando viajar con nosotros?», porque es lo que conecta con «Te lo contamos» de la escena 2; (2) el cierre «¿Quieres garantizar tu cupo hoy?» se sentía desconectado del ritmo con que cerraba antes «¿Listo para tu próxima aventura?».
- **Decisión**: v3 en `pruebas/carrusel/v3/BVT_Pizarra_TuViajeSinEstres_v3.mp4` (61,9 s, 7,8 MB, −14,7 LUFS, pico −0,7 dBFS). Voz de inicio con las dos preguntas; los dos signos de pregunta extra se dibujan al decir «preguntas» y «sigue». Para el cierre se generaron 6 tomas y se eligió la que copia el ritmo del cierre viejo, medido palabra por palabra: duración 4,56 s (igual), pausa entre frases 0,34 s (antes 0,40), pregunta a 7,4 sílabas/s (antes 7,2), tono 229 Hz (antes 232). Texto exacto comprobado con el transcriptor grande. Escenas 2 a 6 sin cambios.
- **Consecuencias**: cuando el cliente cambie una frase, se mide el ritmo de la frase vieja (pausa, sílabas por segundo, duración) y se elige la toma nueva que más se le parezca, no solo la de texto exacto.

### D-0084 · 2026-12-11 · Meme de Black Friday con Escobar recortado; yt-dlp y recorte de personas instalados
- **Contexto**: el cliente mandó el meme de Escobar al teléfono («Yo pensé que estábamos hablando con personas serias…») y pidió hacerlo con Black Friday, con un video limpio de un destino de fondo y el texto «Cuando el cliente me pide que le guarde el cupo para no perderse el Black Friday y el último día me cancela». La escena es de la serie «Escobar, el patrón del mal» (Caracol).
- **Decisión**:
  - Gregory eligió **solo publicación orgánica**, sin pautarlo, por el riesgo de derechos de la serie y de rechazo de Meta.
  - Se instaló **yt-dlp 2026.12.6** (aprobado en D-0007). Revisado: sin fallos abiertos; los 12 avisos históricos están arreglados en esa versión. Protecciones: nunca `--exec`, `--netrc-cmd`, cookies, aria2c ni `--write-link`; el nombre de salida lo pone el código.
  - Para recortar personas en video se usa **RobustVideoMatting** (modelo ONNX resnet50 fp32 v1.0.0, huella sha256 `25db300f…a85c`, en `pruebas/_modelos/`, fuera de git). Corre con el onnxruntime 1.31 que ya estaba, sin fallos abiertos. Es licencia GPL-3.0: herramienta de trabajo, nunca dentro de la app.
  - Recetas nuevas: `tools/recetas/recorte_persona.py` (máscara de la persona; se niega a usar un modelo con otra huella) y `tools/recetas/meme_recorte.py` (persona con borde blanco sobre video de destino, texto en ASS con Montserrat y lo que va entre {llaves} en naranja de BVT, voz original a −14 LUFS sin cambio de velocidad).
  - **v1**: `pruebas/meme_bf/v1/BVT_Meme_BlackFriday_v1.mp4` (1080×1920, 13,9 s, 15,3 MB, −14,1 LUFS, pico −6,8 dBFS), con fondo de Estambul (Santa Sofía, Pixabay).
  - La escena original en buena calidad no apareció en YouTube (se revisaron los subtítulos de 8 videos de la serie), así que Escobar se recortó del video de WhatsApp del cliente (478×850), agrandado 2,26 veces; se ve algo suave.
- **Consecuencias**: si el cliente consigue el enlace del meme original (TikTok o Instagram), se baja con yt-dlp y se repite el recorte en mejor calidad.

### D-0085 · 2026-12-11 · Meme de Black Friday: versión Turquía con video de viajero del cliente
- **Contexto**: Gregory pidió una versión para uno de los tours de Black Friday con un video vertical «versión viajero» de los que mandó el cliente, en vez de la toma aérea de banco.
- **Decisión**: tour **Turquía Sensacional**; fondo `Globos.mp4` del cliente (globos de Capadocia al amanecer, celular vertical, 27 s; se usan los primeros 14 s). Mismo recorte, texto y voz que la v1. Resultado: `pruebas/meme_bf/turquia-v1/BVT_Meme_BlackFriday_Turquia_v1.mp4` (13,9 s, 8,7 MB, −14,1 LUFS).
- **Consecuencias**: para los memes con fondo de destino vale la regla de [footage del cliente] (celular, vivencias) y no la de tomas épicas de la plantilla 4.

### D-0086 · 2026-12-11 · Meme de Black Friday Turquía v2: fondo con 3 cortes
- **Contexto**: Gregory pidió que el fondo no fuera un solo video sino 3 cortes de 3 videos distintos «de lo mismo».
- **Decisión**: tres videos de globos del cliente, cortando en las pausas de la voz de Escobar: `Globos.mp4` (0–5,2 s, tras «…de este país»), `Capadocia(1).mp4` (desde su 5,0 s; 5,2–10,7 s, tras «…juntos») y `Globos capadocia.mp4` (desde su 2,0 s, hasta el final). El fondo se arma antes con ffmpeg (`fondo_3cortes.mp4`) y se pasa a `meme_recorte.py`. Resultado: `pruebas/meme_bf/turquia-v2/BVT_Meme_BlackFriday_Turquia_v2.mp4` (13,9 s, 12 MB, −14,1 LUFS).
- **Consecuencias**: en estos memes, los cortes del fondo van en las pausas de la voz, no a intervalos fijos.
