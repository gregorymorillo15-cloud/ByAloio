# Plan de construcción de la central de ALOIO

Método ALOIO (`estudio/metodologia.md`). Cada fase termina solo cuando se cumple su **«Terminado significa»**. No se empieza una fase sin cerrar la anterior, salvo que Gregory lo autorice. Una tarea se marca `[x]` solo cuando su prueba pasó.

- **Etapa 1, construcción (D-0107, 2026-10-30):** la etapa cero de la central quedó cerrada (D-0048 cumplida). Primero se pone al día la especificación de Ego v1 y su plan por entregas; con eso aprobado, se programa la pieza 0 y Ego v1.
- **Qué se construye primero:** Gedo Mazo con su aduana (pieza 0) junto con Ego v1, según `docs/especificacion/ego-v1.md` (aprobada, D-0046; versión 2 del 2026-10-30, aprobada por ahora, D-0108).
- **Dónde:** `central/` (D-0041). Reglas del código: `central/CLAUDE.md`.
- **Entregas de Ego:** ver «Plan por entregas» abajo. Cada entrega pasa antes por su etapa cero; solo Ego v1 tiene ya sus fases detalladas.

## Hoja de ruta de construcción (todo lo que se va a programar, en orden)

Añadida el 2026-10-29 y ampliada el mismo día con Seguridad, Desmonte y Gedo Mazo (D-0085 a D-0096). Esta tabla es la guía al desarrollar: dice **por dónde vamos** y **qué falta**. Cada pieza pasa por su etapa cero (fases 0 a 5 del método) antes de programarse, y al llegar a la fase 5 tiene su propio plan por fases con «Terminado significa» (en este archivo o en `docs/planes/`). El avance de todo lo que no es código está en `estudio/plan-sistema-aloio.md` (plan maestro).

| Orden | Pieza | Para qué | Etapa cero | Plan por fases |
| --- | --- | --- | --- | --- |
| 0 | Gedo Mazo con su aduana (SkillSpector, D-0094) | Que todos los agentes sepan lo mismo y nada inseguro entre | Repositorios elegidos (D-0049, D-0086, D-0092, D-0095, D-0096) | Abajo, «Gedo Mazo» |
| 1 | Ego v1 (vigía, resúmenes, preguntas por Telegram) | Saber cómo va todo sin abrir nada | Especificación aprobada (D-0046) | Abajo, fases 0 a 6 |
| 2 | Ego v2 (bandeja de aprobaciones, encargos, avisos de servidores, pagos y renovaciones; además, lo tomado de Hermes: tareas programadas por voz o texto, skills que Ego propone, perfiles para Ego Adjudicado y Ego Pixel Fund, WhatsApp y correo, MCP; D-0081) | Aprobar todo por Telegram | Falta | Falta |
| 2b | Seguridad en vivo (Tengen en el servidor, registro de hallazgos de Gojo, avisos urgentes por Ego, escaneo mensual de skills) | Que la central encendida esté vigilada | Fichas aprobadas por ahora (D-0100) | Falta |
| 3 | Recepción con texto (Hinata: chat de la web y WhatsApp) | Filtrar curiosos y pasar calificados a Ventas | Ficha aprobada; falta el guion, el sitio web y el número | Falta |
| 4 | Comenta y recibe de Instagram (OpenReply u otra opción) | Atraer prospectos y crear comunidad | Investigado; decisión pendiente | Falta |
| 5 | Ego v3 (agentes de área y jefes de departamento, con el poder de freno de Gojo y Kurapika, D-0096) | Que los 41 agentes trabajen y sus jefes revisen | Todas las fichas aprobadas por ahora (D-0100) | Falta |
| 6 | Voz (llamadas, audios de WhatsApp, traspasos) | Que Hinata atienda por teléfono | Plan propuesto; decisiones pendientes (D-0077) | Falta |
| 7 | Conexión con la API de Sterling García (e-CF) | Facturar a los clientes | Falta (cuando haya clientes, D-0078) | Falta |
| 8 | Ego v4 (oficina 3D y cerebro con la araña conectados a datos reales; sótano de Desmonte y sala de control de Seguridad) | Ver la empresa trabajando | Edificio, personajes y cerebro aprobados (D-0059 a D-0073); falta el sótano y los personajes nuevos | Falta |
| Futuro | ALOIO como PSFE | Margen propio en facturación electrónica | Meta, sin plan (D-0078) | — |

El orden puede cambiar si Gregory lo decide (por ejemplo, adelantar la Recepción por la meta del primer cliente). Los proyectos de cliente y los productos propios (ADJUDICADO, Pixel Fund, J-ROD, Reels Studio) llevan su propio `docs/PLAN.md` en su repositorio.

## Plan por entregas (2026-10-30, aprobado por ahora, D-0108)

Qué trae cada entrega de Ego y qué se necesita para empezarla. Una entrega empieza solo cuando la anterior pasó su «Terminado significa», salvo que Gregory decida otra cosa. Las piezas de la tabla de arriba con número (2b, 3, 4, 6, 7) se arman dentro de estas entregas o en paralelo, cuando Gregory lo decida.

| Entrega | Qué trae | Necesita antes | Cómo se sabe que terminó |
| --- | --- | --- | --- |
| **Pieza 0 · Gedo Mazo** | La biblioteca única de skills con SkillSpector como aduana; las nueve skills que Ego usa en v1 ya escaneadas y adaptadas | Instalar SkillSpector (nivel 1) | Su «Terminado significa», más abajo |
| **Ego v1 · ve y cuenta** | Lee todo el cerebro y el estado en vivo; semáforo y metas calculados con código; resumen diario y semanal; preguntas por texto y por voz; búsqueda en el cerebro y en su historia; avisos inmediatos; aprende de Gregory; personalidad propia | Llave de GitHub, bot de Telegram, clave de IA, bóveda, espacio en el servidor (especificación §7) | Semana real con Gregory (fase 6) |
| **Ego v2 · aprueba y encarga** | Bandeja de aprobaciones con los niveles de D-0057 y el lote de las 6:30 a. m. (D-0097); encargos de Gregory a los jefes; avisos de servidores, copias, pagos y renovaciones; resúmenes mensual a anual; de Hermes: tareas programadas hablando, leer PDF y fotos, perfiles para Ego Adjudicado y Ego Pixel Fund, WhatsApp y correo, conexiones MCP con permiso por herramienta, skills que Ego propone y «terminado con evidencia»; aprobación sellada (D-0051); despachador de encargos y lote y bandeja (D-0101); registro único de contactos de Nobara (D-0105); Seguridad en vivo (pieza 2b) | Etapa cero de v2 (abre con lo que Gregory diga en la semana real de v1) | Su propia etapa cero |
| **Ego v3 · el equipo trabaja** | Los 41 agentes y sus jefes revisando (D-0033, D-0034), con el poder de freno de Gojo y Kurapika (D-0096); árbitro entre áreas (D-0101); informe mensual de cada cliente, que prepara Gon y envía Ego (D-0105); tablero de encargos tomado de Hermes; voz de respuesta junto con Hinata (D-0103); varios modelos para respuestas importantes y puntos de restauración (Hermes, opcionales) | v2 funcionando; etapa cero de v3 | Su propia etapa cero |
| **Ego v4 · la oficina en vivo** | Oficina 3D y cerebro con la araña conectados a datos reales (D-0067); sótano de Desmonte y sala de control; los avisos en vivo del equipo de construcción desde la PC (D-0054, camino 2); servidor para que la oficina y el panel hablen con Ego | v3 funcionando; personajes nuevos | Su propia etapa cero |

**El negocio puede adelantarse:** la Recepción con texto (pieza 3), el «comenta y recibe» de Instagram (pieza 4) y la factura electrónica (pieza 7) sirven a la meta del primer cliente y pueden construirse en paralelo con Ego si Gregory lo decide (D-0105).

### Cómo funciona la guía al desarrollar
1. Al abrir la sesión (`/iniciar-sesion`), el arranque lee `docs/bitacora/ESTADO.md` y este plan, y propone: «vamos por la pieza X, fase Y; la siguiente tarea es Z».
2. Una tarea se marca `[x]` solo cuando su prueba pasó; una fase se cierra solo cuando se cumple su «Terminado significa».
3. Al cerrar la sesión (`/cerrar-sesion`) se actualizan las casillas, `ESTADO.md` («qué falta») y el plan maestro.
4. Si aparece algo nuevo, se agrega como tarea en su fase o como fila en esta tabla; nunca queda solo en la conversación.


## Tareas nuevas para cuando empecemos a desarrollar (2026-10-29)

Salieron de la sesión de seguridad, desmonte y repositorios (D-0085 a D-0096). Instalar cualquier herramienta es nivel 1: se revisan sus fallos conocidos, se explican a Gregory y se instala solo desde el repositorio oficial y nunca de forma global.

### Gedo Mazo (pieza 0, al empezar, junto con la fase 0 de Ego v1)
- [x] Instalar SkillSpector desde `github.com/NVIDIA/SkillSpector` (no está en PyPI) y probarlo con una skill de ejemplo. Hecho el 2026-10-30 (D-0109): la skill trampa sale con riesgo 100.
- [x] Crear `gedo-mazo/` (D-0053) con nombres `departamento:skill`, `CATALOGO.md`, `ORIGEN.md` (cada fuente con su licencia: copiar o solo citar) y `reserva.md` (D-0096). Hecho el 2026-10-30.
- [ ] Escanear con SkillSpector, copiar, traducir y adaptar: lo elegido de ECC (D-0049), security-audit de Cloudflare (D-0086), Lean REA (D-0092), Diagram Design con los colores de ALOIO (D-0095) y las skills elegidas de headcount (D-0096). Nada entra con riesgo alto sin la revisión de Gojo y la aprobación de Gregory. **Avance 2026-10-30 (D-0110):** las nueve de Ego v1 adaptadas y escaneadas dos veces; 86 piezas más escaneadas (las 18 con avisos altos, aprobadas), por adaptar. Las 127 de D-0102 ya están en el repositorio (E-0012, 2026-10-30): son 110 distintas, 6 ya escaneadas y 104 por escanear (lista en `gedo-mazo/CATALOGO.md`). Falta además Lean REA (ya no existe en `a16z`). **Avance 2026-11-02:** ocho skills de Construcción adaptadas para los ANBU 1, 4, 5 y 9 (segundo escaneo: riesgo 0 y 100 %); quedan 78 escaneadas por adaptar.
- [x] Revisión automática del catálogo en GitHub (que cada skill tenga origen, licencia, fuentes y límites, y que no haya nombres repetidos); la cuida Komugi. Hecha el 2026-10-30: `scripts/revisar-gedo-mazo.js` con 19 pruebas; corre al iniciar y al cerrar cada sesión dentro de `scripts/verificar-cerebro.sh` (en GitHub no, por decisión de Gregory).
- [ ] Escribir las skills propias: bitacora-aloio (ANBU 15), registro-de-hallazgos e informe-de-auditoria-aloio (Gojo), vigilancia-de-llaves y registro-de-accesos (Tengen), desmonte-en-limpio (Ging y Dwun). **Avance 2026-11-02:** `bitacora-aloio` escrita y escaneada (riesgo 0, 100 %); faltan las otras cinco.
- [ ] Skills de República Dominicana para Ijichi, Beans, Mei Mei y Cheadle, desde `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md` y la segunda investigación (formatos de la DGII, TSS, plazos y headcount); cada dato con su fuente oficial y su fecha; lo que depende del contador o el abogado queda en FALTA.
- [ ] Revisar si las skills de headcount están pensadas para Estados Unidos y adaptarlas a RD.
- [ ] El kit del método copia a cada repositorio solo las skills que usa (`.claude/agents/` y `.claude/skills/`), y se quitan los plugins instalados de forma global.

**Terminado significa**: `gedo-mazo/` existe con su catálogo; cada skill copiada tiene su escaneo de SkillSpector guardado, su origen, su licencia y sus límites; la revisión automática pasa en GitHub; el piloto en `central/` mide cuánto contexto gasta.

### En Claude Code desde la PC (no esperan a Ego)
- [ ] Llave propia de Claude para Maki, con tope mensual (D-0091); anotar el costo de cada auditoría.
- [ ] Maki y Gojo: revisar en qué quedaron los 24 hallazgos de ADJUDICADO y abrir el registro de hallazgos.
- [ ] Auditorías completas de Pixel Fund, J-ROD, Reels Studio y la central (antes de su primer despliegue), con el calendario que se decida tras medir el costo.
- [ ] Guardar el informe y los hallazgos de la página de Lee Bryan en `clientes/` (D-0088).
- [ ] Piloto de Desmonte con Lean REA: las piezas de Hermes que necesita Ego (D-0081); comprobar en Windows (Ghidra experimental) y si el modelo se detiene en algún análisis.

### Con Ego v2 (pieza 2b, Seguridad en vivo)
- [ ] Tengen en el servidor mediano: accesos al bot, lista de llaves (fechas y dónde se usan, nunca su valor), dependencias, resultados de GitHub Actions y entrada de avisos del constructor.
- [ ] Avisos inmediatos de Tengen a Ego: intento de uso del bot desde otra cuenta, llave expuesta, fallo crítico en una dependencia y caída después de un despliegue.
- [ ] Registro de hallazgos de Gojo visible en la bandeja; resumen semanal de seguridad.
- [ ] Escaneo mensual con SkillSpector de las skills instaladas.

### Con Ego v3 (agentes y jefes)
- [ ] Poder de freno: Gojo y Kurapika pueden detener el trabajo de cualquier departamento; solo Gregory destraba (D-0096).
- [ ] Ging, Dwun y Razor en el flujo: pedido → revisión de licencia (Cheadle) → especificación → pruebas de equivalencia → Kakashi.
- [ ] El conteo de automatización (D-0073) incluye a los dos departamentos nuevos.

### Con Ego v4 (oficina 3D)
- [ ] Sótano en el plano para Desmonte (D-0092) y la sala de control con Gojo, Maki y Tengen (D-0085).
- [ ] Personajes de Gojo, Maki, Tengen, Ging, Dwun, Razor, Mei Mei, Ijichi, Beans, Cheadle, Kite, Komugi y los ANBU (cómo se distingue cada ANBU sin copiar la máscara del anime).

### Servicios nuevos (capa 6 del plan maestro)
- [ ] Plantillas del informe de auditoría de seguridad y del informe de desmonte; precio y alcance de los dos servicios (D-0087, D-0093).

## Ego v1

### Fase 0 · Base del código · cerrada el 2026-10-30
Plan detallado: `docs/planes/AAAA-MM-DD-fase-0.md` (lo escribe el agente al empezar la fase).
- [x] Estructura de `central/` (paquete `ego`, `tests/`, `pyproject.toml` con Python 3.12 y `uv`), con versiones fijas.
- [x] Revisión de fallos conocidos de cada biblioteca antes de instalarla, explicada a Gregory en llano (D-0113).
- [x] Configuración en archivo (repositorios y apodos, horarios, exclusiones del modo pruebas, umbrales del semáforo, tope de gasto, modelos de IA) validada al arrancar.
- [x] Claves cifradas con `systemd-creds` (D-0108), la parte del código: lo recibe de la carpeta de `systemd-creds` o, en la PC, de variables de entorno, sin mostrarlas nunca. · 2026-10-30. **La parte del servidor se movió a la fase 6 (D-0113; casilla movida el 2026-11-02 con el «sí» de Gregory, D-0162):** confirmar el sistema del servidor, revisar los fallos conocidos y explicárselos a Gregory; Ego las recibe al arrancar, nunca en archivos de texto; `.env.example` solo con los nombres, sin valores.
- [x] Base SQLite con sus tablas (lecturas, semáforo, gasto, avisos, conversaciones, aprendizajes, camino de cada respuesta) y su búsqueda por palabras.
- [x] Archivo de personalidad de Ego (`central/ego/personalidad.md`, especificación §2.11) y `central/THIRD_PARTY_NOTICES.md` para el código tomado de Hermes.
- [x] Revisiones de `central/` (pruebas, `ruff`, `mypy`) en la PC en cada sesión, dentro de `scripts/verificar-cerebro.sh`, y control de que no haya claves ni direcciones de servidores (prueba automática). En GitHub, no por ahora (D-0113); se decide de nuevo en la fase 6.

**Terminado significa** (ajustado por D-0113): `uv run pytest`, `ruff` y `mypy` pasan en la PC; Ego arranca con una configuración de ejemplo y se niega a arrancar si falta un dato obligatorio, diciéndolo en español.

### Fase 1 · Lectura del cerebro y de los proyectos · cerrada el 2026-11-02 con la lectura real
Plan detallado: `docs/planes/2026-10-30-fase-1.md` (D-0119). 320 pruebas; revisión de cada tarea y revisión final de toda la fase, con sus arreglos.
**Antes:** Gregory crea la llave de GitHub de Ego (el agente lo guía; especificación §3). Hecho el 2026-11-02: llave de grano fino de solo lectura (Contents y Actions) para los seis repositorios.
**Lectura real (2026-11-02):** `--leer` leyó el cerebro (316 documentos, 170 saltados por no ser texto o pesar más de 1 MB, 29 avisos de órdenes escondidas, todos falsas alarmas: documentos que hablan del propio detector, ejemplos del guion de Hinata y las instrucciones que se le dieron a Gemini), `aloio-historial` (1 documento, 20 saltados) y los cuatro proyectos con sus cambios de 30 días y sus revisiones de GitHub; `--buscar "Hinata"` encontró su guion, el organigrama y sus fichas. Lo que faltaba de dos casillas (la lectura de `aloio-historial` y que cada proyecto aplique la línea de agentes) se movió a las fases 4 y 3 (D-0164).
- [x] Cliente de GitHub de solo lectura para los cinco repositorios; detecta cambios cada hora en el cerebro y en `estado-vivo` y solo vuelve a leer lo que cambió. (Una lectura sin cambios hace un solo pedido por repositorio; el reloj que la repite cada hora llega con la fase 3.)
- [x] Lectura del cerebro con `INDICE.md` como mapa, cualquier documento a pedido y búsqueda por palabras en todo el cerebro, rehecha cuando cambia (especificación §2.1 y §2.9) · 2026-11-02. **La parte de `aloio-historial` se movió a la fase 4 (D-0164).**
- [x] Estado de cada proyecto desde `estado-vivo` (D-0079); de los repositorios, solo el resultado de las revisiones de GitHub y los cambios de 30 días; si el proyecto no tiene método, lo marca «sin método»; si tiene cambios que no llegaron a `estado-vivo`, lo dice.
- [x] Línea de agentes y resultado (APROBADO o DEVUELTO, con hallazgos) en la plantilla del diario y en `/cerrar-sesion` del kit (v2, D-0120), subida a los cuatro proyectos y leída de los diarios por Ego (D-0054, especificación §2.12) · 2026-10-30. **Que cada proyecto la aplique se movió a la fase 3 (D-0164).**
- [x] Detector de frases que parecen órdenes en lo que lee (D-0051, especificación §3).
- [x] Exclusiones del modo pruebas (D-0042).
- [x] Escritura solo en `tablero/` de ByAloio, impedida por código en cualquier otra ruta.
- [x] Lo leído se guarda marcado como datos externos.
- **Pendiente, decide Gregory (2026-10-30):** `aloio-historial` guarda las conversaciones en archivos `.jsonl` de más de 1 MB, que Ego hoy se salta; hasta resolverlo, la búsqueda en el historial (especificación §2.9, «¿cuándo decidimos lo de Rowboat?») no funciona. Propuesta: leer cada `.jsonl` por partes, una conversación por documento. Se decide antes de la fase 4.

**Terminado significa**: pasan las comprobaciones 2, 3, 5 y 7e de la especificación (§6); una lectura real del cerebro, de `estado-vivo` y de los cuatro repositorios, sin enviar nada, muestra en la terminal qué encontró de cada uno, y una búsqueda de prueba en el cerebro encuentra el documento correcto.

### Fase 2 · Cálculos
_En construcción con `docs/planes/2026-11-02-fase-2.md`: pasos 1 (cobertura), 2 (candado de escritura) y 4 (repositorio de prueba con siete casos, `central/tests/casos/`) hechos el 2026-11-02; paso 3 (formatos que Ego lee, D-0161) aplicado el mismo día y subido a los cuatro proyectos con el kit v4; paso 5 (leer el plan, `central/ego/plan.py`) hecho el 2026-11-02; paso 6 (leer `ESTADO.md`, `central/ego/status_file.py`, D-0165 y D-0166) escrito el 2026-11-02, revisado el 2026-11-03 (D-0171, D-0175) y **hecho el 2026-11-05** con la línea completa en el aviso de espera (D-0177) y la aprobación de Kakashi. Pasos 7, 8 y 9 (cálculos por proyecto, semáforo y metas) y paso 10 (unir los cálculos, `central/ego/calc.py`, D-0194 y D-0195) **hechos el 2026-12-18** con Kakashi APROBADO; 979 pruebas, cobertura 98 %. Siguiente: paso 11 (los números en el informe y la lectura real con Gregory)._
- [ ] Días desde la última tarea cerrada, porcentaje de la fase, cambios frente a tareas cerradas, estado de las pruebas y próximo cobro.
- [ ] Semáforo (D-0044) y días que faltan para cada meta; FALTA cuando el dato no está escrito.
- [x] Repositorios de prueba con `ESTADO.md` y `PLAN.md` conocidos para las pruebas (paso 4, 2026-11-02: siete casos en `central/tests/casos/`, resultados fijos en `central/tests/esperados.py`).

**Terminado significa**: pasa la comprobación 1 (§6); todo lo que calcula tiene pruebas con casos extremos (proyecto vacío, fechas raras, plan sin casillas) y cobertura de al menos 95 %.

### Fase 3 · Telegram y resúmenes sin IA
**Antes:** Gregory crea el bot con BotFather y da su número de chat.
- [ ] Bot que solo responde a la cuenta de Gregory; lo demás se ignora y se registra.
- [ ] Resumen diario (7:00 p. m.) y semanal (domingo 7:00 p. m.) con plantilla fija, hora de República Dominicana; el diario llega aunque no pase nada.
- [ ] El semanal se guarda en `tablero/AAAA-MM-DD-semanal.md`.
- [ ] Los cuatro proyectos aplicaron el kit (v2 en adelante) y su diario trae la línea de agentes, para que el resumen diario diga quién revisó y con qué resultado (D-0054; movida desde la fase 1, D-0164).

**Terminado significa**: pasan las comprobaciones 4 y 6 (§6); en un chat de prueba llegan el diario y el semanal a su hora, con números correctos y sin IA.

### Fase 4 · La IA
**Antes:** Gregory crea la clave de Ego en omniroute.
- [ ] Cliente de IA con lista de modelos de respaldo (idea tomada de Pixel Fund), con el contenido de los repositorios siempre marcado como datos externos.
- [ ] Contador de gasto por llamada, aviso al 80 % y paso a modo sin IA al llegar a 50 USD al mes.
- [ ] Resúmenes redactados por la IA con los números del código.
- [ ] Preguntas en lenguaje normal, con apodos, con la fuente de cada dato; si piden hacer algo, explica que llega en v2.
- [ ] Personalidad, las cuatro especialidades de v1 y las nueve skills de Gedo Mazo cargadas solo cuando hacen falta (especificación §2.11).
- [ ] Búsqueda en sus conversaciones y camino de cada respuesta guardado por el código (D-0067).
- [ ] Compresión de conversaciones largas (especificación §2.10).
- [ ] Contenido externo siempre marcado como datos y defensa tomada de Hermes con sus arreglos (D-0051).
- [ ] Lectura y búsqueda en `aloio-historial`, incluidos los `.jsonl` de más de 1 MB, según lo que decida Gregory (pendiente de la fase 1; movida desde la fase 1, D-0164).

**Terminado significa**: los ejemplos de preguntas de la especificación (§2.4) responden bien y con su fuente en el chat de prueba; pasan las comprobaciones 7d, 7f y 7g (§6); con la IA apagada o el tope alcanzado, todo sigue funcionando con plantilla; la prueba del tope pasa.

### Fase 4b · Notas de voz
**Antes:** Gregory decide dónde se pasan a texto (especificación §9, decisión 1).
- [ ] Recibir audios por Telegram, pasarlos a texto, mostrar lo entendido en una línea y responder; borrar el audio.
- [ ] Costo de la transcripción dentro del tope; si falla, pedir el mensaje escrito.

**Terminado significa**: pasa la comprobación 7c (§6) con tres audios reales de Gregory, y el gasto queda anotado.

### Fase 5 · Avisos inmediatos
- [ ] Proyecto en rojo o dos semanas sin avance; agente dando vueltas; pruebas en rojo; posible clave expuesta (sin repetirla); meta a 7 días sin cumplir.
- [ ] El mismo aviso no se repite antes de 24 horas.

**Terminado significa**: pasa la comprobación 7 (§6) y cada aviso se provoca a propósito en un repositorio de prueba y llega una sola vez, con una frase clara y qué hacer.

### Fase 5b · Aprender de Gregory (D-0047)
- [ ] Guardar al momento lo que Gregory dice directamente, con fecha y fuente, y confirmarlo en una línea.
- [ ] Proponer los patrones que nota y guardarlos solo si Gregory los confirma.
- [ ] Usar los aprendizajes en cada respuesta y resumen.
- [ ] «¿Qué has aprendido de mí?», «olvida eso» y «corrige: …».
- [ ] Copia legible en `tablero/ego/aprendizajes.md` y limpieza semanal propuesta los domingos.
- [ ] Filtro que nunca guarda claves, contraseñas ni datos de clientes.

**Terminado significa**: pasa la comprobación 7b (§6); en el chat de prueba, una preferencia dicha cambia la respuesta siguiente y se puede ver, corregir y borrar.

### Fase 6 · Servidor y semana real
**Antes:** Gregory confirma el espacio en el servidor mediano y **autoriza el despliegue** (no se toca producción sin su confirmación).
- [ ] Claves cifradas en el servidor con `systemd-creds` (D-0108, D-0113): confirmar el sistema del servidor, revisar los fallos conocidos y explicárselos a Gregory; Ego las recibe al arrancar, nunca en archivos de texto; `.env.example` solo con los nombres, sin valores.
- [ ] Contenedor en el servidor mediano, siempre encendido, con copia de la base SQLite y las claves desde la bóveda (comprobación 7h).
- [ ] Semana real con Gregory.

**Terminado significa**: pasa la comprobación 8 (§6): siete resúmenes diarios y el semanal a su hora, al menos 10 preguntas reales de Gregory con respuestas correctas y con su fuente, el gasto bajo el tope, y Ego guardó y usó al menos un aprendizaje real de Gregory. Gregory dice qué le sobra o le falta, y eso abre la etapa cero de v2.

## Ideas para después (no comprometidas)
- Los otros cuatro resúmenes (mensual, trimestral, semestral y anual) en cuanto haya historia guardada.
- Paso de omniroute a la clave propia de Anthropic en producción (D-0042).
