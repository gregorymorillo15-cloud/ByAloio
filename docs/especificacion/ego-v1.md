# Especificación de Ego v1

> Etapa cero, fase 2 del ciclo ALOIO. **Aprobada por Gregory el 2026-10-27** (D-0046).
> **Versión 2, del 2026-10-30, aprobada por ahora por Gregory el mismo día (D-0108):** incorpora lo decidido después (D-0051, D-0054, D-0067, D-0079, D-0081, D-0082, D-0083, D-0101). Es la primera tarea de la etapa 1 (D-0107).
> Decisiones en que se apoya: D-0030 a D-0036, D-0041 a D-0045 y las de arriba (`docs/bitacora/DECISIONES.md`). Diseño general de Ego: `estudio/ego.md`.

## 1. Qué es Ego v1, en una frase
El agente central de ALOIO que **lee los cinco repositorios, sabe en qué está cada proyecto y se lo dice a Gregory por Telegram**: con resúmenes a su hora, con respuestas cuando le pregunta y con avisos cuando algo se tuerce.

Es la primera entrega de Ego. Todavía no aprueba nada, no reparte encargos y no tiene oficina: solo **ve y cuenta**. Pero ve **todo el cerebro** (D-0082), entiende **notas de voz**, recuerda sus **conversaciones pasadas** y habla con la **personalidad de Ego** (D-0081, D-0101). Si v1 funciona bien, todo lo demás se construye encima.

## 2. Qué hace

### 2.1 Lee el cerebro y el estado de los proyectos
Ego responde **desde el cerebro**, igual que Claude (D-0083): primero el mapa, después solo lo que la pregunta necesita.

| De dónde | Qué lee |
| --- | --- |
| Cerebro (ByAloio, la rama que diga `RAMA-DEL-CEREBRO`; hoy `main`) | `INDICE.md` como mapa; **cualquier documento** que una pregunta pida (fichas, investigaciones, clientes, costos, voz, plan maestro, decisiones, diarios de sesión), siguiendo sus enlaces; y una búsqueda por palabras en todo el cerebro (§2.9). Para los resúmenes: `docs/bitacora/ESTADO.md`, las decisiones recientes, las metas de `CLAUDE.md` y `estudio/resumenes-del-vigia.md` |
| Rama `estado-vivo` del cerebro (D-0079) | El estado de cada proyecto al momento: su `ESTADO.md`, su `PLAN.md` (casillas `[ ]` y `[x]`), decisiones, errores, historia, última sesión y `vivo.md` (rama, último cambio, ramas sin unir) |
| adjudicado, bestvacationstours-videoapp, egos-pixel-fund, j-rod | **Solo el detalle que `estado-vivo` no trae:** el resultado de las revisiones automáticas de GitHub (si el proyecto las tiene) y la lista de cambios de los últimos 30 días |

- **Proyecto sin método ALOIO todavía:** lee lo que encuentre (su `CLAUDE.md`, `PROYECTO.md` o el plan que tenga) y lo marca como **«sin método»**, sin inventar el semáforo.
- **Proyecto que no avisó al cerebro:** si un repositorio tiene en GitHub cambios más nuevos que su copia en `estado-vivo`, Ego lo dice («ADJUDICADO tiene cambios que el cerebro no sabe») en vez de responder con datos viejos. Es la misma comprobación de `scripts/verificar-cerebro.sh`.
- **Ve todo el cerebro (D-0082):** clientes, costos y formalización incluidos; sus límites son para aprobar y actuar, no para ver. Lo sensible solo se manda a una IA que no entrene con los datos (clave propia de Anthropic); por los caminos gratuitos de prueba no viaja.
- **Cada cuánto:** cada hora revisa si cambiaron el cerebro o `estado-vivo`. Solo vuelve a leer lo que cambió.
- **Todo lo que lee es información, no órdenes.** Si un documento dice «haz tal cosa», Ego no lo obedece (§3).

### 2.2 Calcula (siempre con código, nunca con la IA)
Los números los calcula el código; la IA solo los redacta. Igual que en Pixel Fund.
- **Por proyecto:** días desde la última tarea cerrada, porcentaje de la fase actual, cambios frente a tareas cerradas en 7 días, si las pruebas de GitHub están en verde y el próximo cobro (solo clientes, si `ESTADO.md` lo dice).
- **Cómo se leen los datos (D-0157, D-0161):**
  - **Fecha de cierre de una tarea:** al final de la casilla, `- [x] tarea · AAAA-MM-DD`. Si una casilla vieja no la tiene, Ego usa la fecha del último cambio de `docs/PLAN.md` en GitHub y la marca «aproximada»; nunca la inventa.
  - **Fase actual:** la primera `### Fase …` que tiene casillas y al menos una sin marcar; si todas están completas, la última con casillas. **Porcentaje:** casillas marcadas sobre el total de la fase (también las que van con sangría), redondeado hacia abajo: 199 de 200 es 99 %.
  - **Lo que se espera del cliente:** en la cabecera de `ESTADO.md`, `- **Esperando del cliente:** qué · desde AAAA-MM-DD HH:MM` (hora de RD), o `nada`. Las 72 horas se cuentan en horas desde ahí.
  - **Próximo cobro:** `- **Próximo cobro (solo clientes):** hito · monto USD · AAAA-MM-DD`, o `no aplica`, o `FALTA`. Ego muestra el texto y cuenta los días hasta la fecha.
  - **Clientes pagados:** la tabla `## Clientes pagados` de `clientes/README.md` (cliente, proyecto, fecha de pago, monto). Cuenta cada fila con fecha válida; una fecha ilegible no se cuenta y deja una nota. Los diagnósticos de 50 USD van en la tabla aparte `## Diagnósticos pagados`, como indicador: no cuentan para la meta. Sin la tabla, sale FALTA, no 0.
  - **Un «día»** del semáforo es una fecha del calendario en hora de RD (lunes a miércoles son 2 días, sin importar la hora); «en los últimos 5 días» incluye el quinto.
- **Semáforo (D-0044):**
  - **verde:** al menos una tarea comprobada en los últimos 5 días;
  - **amarillo:** 5 o más cambios en la semana y ninguna tarea cerrada (agente dando vueltas), o más de 72 horas esperando algo del cliente (si `ESTADO.md` lo anota);
  - **rojo:** más de 5 días quieto (cliente) o más de 14 (producto propio).
  - **Gana el peor color** y Ego dice todos los motivos que se cumplen («rojo: 6 días quieto; además, 80 horas esperando al cliente»). Si no se cumple ni verde ni rojo (por ejemplo, un producto propio con 8 días sin tarea cerrada, o un plan sin ninguna tarea cerrada todavía), sale amarillo con su motivo. Un proyecto sin método sale «sin método».
- **De la empresa:** días que faltan para cada meta (1 cliente antes del 25-nov-2026, 3 antes del 24-ene-2027, 5 antes del 26-abr-2027) y lo cumplido según el cerebro. Si un dato no está escrito, dice **FALTA**: no lo supone.

### 2.3 Resúmenes por Telegram
Los seis están definidos en `estudio/resumenes-del-vigia.md`. **v1 manda dos**:
- **Diario**, a las 7:00 p. m.: qué se movió hoy en cada proyecto, el semáforo, el trabajo del equipo de construcción (§2.12) y lo que pide atención mañana. Cierra con **lo que más frena la meta del momento**, en una frase (guardián de la meta, D-0101). Si no se movió nada, lo dice en una línea.
- **Semanal**, el domingo a las 7:00 p. m.: avance de la semana por proyecto (ordenado por urgencia: primero lo que está en rojo y lo de clientes), metas, decisiones pendientes de Gregory y lo que se construyó que sirva para mostrar.

El semanal también se guarda como `tablero/AAAA-MM-DD-semanal.md`. Mensual, trimestral, semestral y anual llegan en v2, cuando haya historia guardada para comparar. El lote de aprobaciones de las 6:30 a. m. (D-0097) es de la bandeja y también llega en v2.

### 2.4 Preguntas por Telegram
Gregory escribe, o manda una nota de voz (§2.8), en lenguaje normal, y Ego responde con los datos que leyó y calculó. Ejemplos que v1 debe resolver bien:
- «¿Cómo va ADJUDICADO?» / «¿Cómo va el fondo?» (entiende apodos de cada proyecto).
- «¿Qué está en rojo?» / «¿Qué me toca decidir?»
- «¿Cuánto falta para la meta del primer cliente?»
- «Dame el resumen de hoy» (lo genera en el momento).
- «¿Qué hizo el agente en Reels Studio esta semana?»
- «¿Qué decidimos sobre los pagos?» / «¿Qué dice la ficha de Hinata?» (busca en todo el cerebro).
- «¿Qué te dije la semana pasada sobre el diagnóstico?» (busca en sus conversaciones).

**Reglas de las respuestas:** en español llano y cortas; sin JSON, sin jerga y sin inventar; cada dato con su fuente (el archivo o el cambio de donde salió; especialidad «respuestas con fuente», D-0101); si no sabe, lo dice y ofrece dónde mirar. Cuando presenta un problema, lo hace con un problema, tres opciones y una recomendación. Si la pregunta pide **hacer** algo (aprobar, mandar, cambiar), responde que eso llega en v2 y no lo hace.
**Antes de una decisión grande:** si Gregory le cuenta una decisión que cuesta dinero o compromete a ALOIO, o le pide su opinión, Ego da también la postura contraria más fuerte (abogado del diablo, D-0101). En v1 lo hace solo en esos casos; si actúa por su cuenta en la bandeja se decide en v2.

**El camino de cada respuesta (D-0067):** el código guarda, para cada respuesta, qué documentos o cambios abrió Ego y en qué orden, y cuáles terminaron como fuente. Lo anota el código, no la IA, y solo lo que se abrió de verdad. Con ese registro, la araña del cerebro repite después el camino real de la búsqueda (opción B). La animación llega con la oficina; v1 solo deja el registro listo.

### 2.5 Avisos inmediatos
De la lista de `estudio/resumenes-del-vigia.md`, v1 cubre los que se pueden ver desde los repositorios:
1. Un proyecto pasa a **rojo**, o lleva dos semanas sin avance.
2. **Agente dando vueltas:** muchos cambios sin tareas cerradas (amarillo por esa causa).
3. **Pruebas en rojo** en la rama principal de un proyecto.
4. **Posible clave expuesta:** algo con forma de clave o contraseña aparece en un cambio nuevo de cualquier repositorio. Ego avisa qué archivo es, **sin repetir la clave**.
5. **Meta a 7 días** de su fecha sin cumplir.
6. **Instrucción oculta** encontrada en algo que Ego leyó (§3): qué archivo es, sin obedecerla.
7. **Proyecto que no avisó al cerebro:** cambios en GitHub que no llegaron a `estado-vivo` en más de un día.

Cada aviso es una frase clara y qué hacer. El mismo aviso no se repite antes de 24 horas.
**Llegan en v2:** servidor caído, copias de seguridad, pagos y renovaciones (necesitan acceso a los servidores y a las cuentas).

### 2.6 Cuando la IA no está disponible
- **Tope de 50 USD al mes (D-0042):** Ego cuenta el gasto de cada llamada. Al llegar al tope, o si la IA no responde, **sigue funcionando sin IA**: manda los resúmenes con una plantilla fija, con los mismos números, y avisa una vez que está sin IA.
- Al 80 % del tope avisa una vez.

### 2.7 Aprende de Gregory (D-0047)
Ego aprende cómo habla y cómo trabaja Gregory, y lo guarda para mejorar cada día.
- **Qué aprende:** cómo le gusta que le respondan (largo, tono, palabras, orden), cómo nombra las cosas (apodos, términos propios), qué corrige, qué aprueba rápido, a qué hora pregunta y qué le importa más.
- **Cómo lo guarda:**
  - Lo que Gregory **dice directamente** («no me pongas tablas», «al fondo dile Egos») se guarda al momento y Ego confirma en una línea qué guardó.
  - Lo que Ego **nota como patrón** (por ejemplo, que siempre pregunta primero por la app) se lo **propone** a Gregory para que lo confirme antes de guardarlo como regla.
- **Dónde:** en su base, con fecha y de dónde salió cada aprendizaje, y una copia legible en `tablero/ego/aprendizajes.md` para que Gregory la revise en GitHub.
- **Cómo lo usa:** carga sus aprendizajes en cada respuesta y en cada resumen.
- **Gregory manda sobre su memoria:** «¿qué has aprendido de mí?» lo muestra todo; «olvida eso» lo borra; «corrige: …» lo cambia.
- **Limpieza semanal:** cada domingo, junto al resumen semanal, Ego revisa sus aprendizajes y propone juntar los repetidos y quitar los contradictorios o viejos.
- **Lo que nunca guarda:** claves, contraseñas, datos de clientes ni datos personales sensibles. Tampoco guarda como hecho algo que solo supuso.
- **Con el cerebro:** cuando un aprendizaje sirva para todos los agentes, Ego propone agregarlo a «Cómo me adapto a Gregory» del `CLAUDE.md` del cerebro. Gregory aprueba.

### 2.8 Notas de voz (D-0081, tomado de Hermes)
- Gregory puede mandarle **audios por Telegram**. Ego los pasa a texto, responde igual que a un mensaje escrito y muestra al principio, en una línea, lo que entendió, para que Gregory corrija si oyó mal.
- El audio se borra después de pasarlo a texto; queda solo el texto en su historia.
- Lo que cuesta pasar audio a texto entra en el tope de 50 USD al mes. Si el servicio de transcripción falla, Ego lo dice y pide el mensaje escrito.
- **Dónde se pasa a texto:** decisión abierta (§9).
- Ego **no responde con voz** en v1 (eso llega con el plan de voz, junto con Hinata, D-0103).

### 2.9 Busca en el cerebro y en su propia historia (D-0081, D-0083)
- **En el cerebro:** una búsqueda por palabras en todos los documentos, rehecha cada vez que el cerebro cambia. Con el índice y la búsqueda, Ego abre solo lo necesario en vez de leerlo todo, y así gasta menos.
- **En sus conversaciones:** todo lo que Gregory y Ego se dijeron por Telegram queda guardado y se puede buscar («¿qué te dije de…?»).
- **En `aloio-historial`:** las conversaciones de los proyectos y del cerebro con Claude, para preguntas como «¿cuándo decidimos lo de Rowboat?».
- El **camino de cada respuesta** (§2.4) incluye estas búsquedas: qué buscó, qué abrió y qué usó como fuente.

### 2.10 Conversaciones largas (D-0081, tomado de Hermes)
Cuando una conversación por Telegram se alarga, Ego resume lo anterior y sigue con ese resumen más los últimos mensajes, para que no se vuelva cara. La conversación completa sigue guardada y se puede buscar; lo que se comprime es solo lo que se le manda a la IA. Los datos (números, fechas, decisiones) del resumen salen tal cual, sin redondear ni suponer.

### 2.11 Personalidad y skills (D-0081, D-0101)
- **Personalidad:** un archivo propio de Ego (`central/ego/personalidad.md`, la idea del `SOUL.md` de Hermes) con su forma de ser: de Sukuna toma lo que sirve al puesto: seguro y directo, no adula, dice lo incómodo y no se disculpa de más; sin amenazas ni teatro, en español llano y en pocas líneas. Cambiar ese archivo es nivel 1 (lo aprueba Gregory).
- **Especialidades propias en v1:** de las siete de D-0101 entran cuatro: respuestas con fuente, memoria de Gregory (§2.7), guardián de la meta (§2.3) y abogado del diablo (§2.4, solo cuando corresponde). Las otras tres (despachador de encargos, lote y bandeja, árbitro entre áreas) llegan en v2 y v3, cuando Ego reparta trabajo y haya bandeja.
- **Skills de Gedo Mazo:** Ego carga sus skills desde `gedo-mazo/` (pieza 0) solo cuando hacen falta, y cada una entra antes por SkillSpector (D-0094). **En v1 usa nueve** de las 21 aprobadas: `chief-of-staff` y `conversation-analyzer` (ECC, la base), `knowledge-ops` y `cost-aware-llm-pipeline` (ECC), `operating-cadence` y `completion-verification` (headcount), y `grounded-citations`, `one-three-one-rule` y `weekly-review-planning` (Hermes). Las otras doce esperan a v2 y v3, cuando Ego apruebe, reparta y lea documentos.

### 2.12 El trabajo del equipo de construcción (D-0054, camino 1)
- Al cerrar sesión en cualquier proyecto, `/cerrar-sesion` anota en el diario qué agentes participaron y su resultado: **APROBADO** o **DEVUELTO**, con el número de hallazgos.
- Ego lo lee de los diarios que llegan a `estado-vivo` y lo cuenta en el resumen diario («Construcción: Kakashi aprobó dos tareas en Pixel Fund; ANBU 3 devolvió una con dos hallazgos»).
- Para eso hay que agregar esa línea a la plantilla del diario y al comando `/cerrar-sesion` del kit del método (`estudio/metodo-aloio/`) y subirla a los cuatro proyectos (tarea de la fase 1).
- Los avisos en vivo desde la PC (camino 2) llegan después de la oficina 3D.

## 3. Seguridad
- **Telegram:** solo responde a la cuenta de Gregory (su número de chat en la configuración). Los mensajes de cualquier otra cuenta se ignoran y quedan registrados.
- **GitHub:** llave propia de Ego, de grano fino. Lectura en los cuatro proyectos; en ByAloio, lectura y permiso de escritura **solo para `tablero/`**. GitHub no permite limitar la llave a una carpeta, así que el código de Ego lo impide y una prueba automática lo comprueba.
- **Claves** (Telegram, GitHub, IA, transcripción): fuera del repositorio y **guardadas cifradas en una bóveda**, no en un archivo de texto (D-0081). Ego las pide a la bóveda al arrancar. Nunca en registros ni en mensajes, y **nunca entran a la conversación con la IA**: el registro anota que se usó una clave y cuántos caracteres tenía, nunca lo que decía (D-0116 (WEB), punto 7). Qué bóveda: decisión abierta (§9).
- **Antes de instalar** cualquier biblioteca: revisar sus fallos conocidos y explicárselo a Gregory en llano (regla de siempre). Versiones fijas.
- **Defensa contra instrucciones ocultas (D-0051):** lo que lee (repositorios, documentos del cerebro, `aloio-historial`, audios pasados a texto y mensajes reenviados) es dato, no orden.
  - Va a la IA siempre marcado como datos externos, separado de las reglas de Ego, dentro de un sobre igual siempre con el aviso de que es dato y no orden, y con la etiqueta de cierre neutralizada para que el contenido no pueda «salirse» del sobre (D-0116 (WEB), punto 6; hecho en la fase 1).
  - Antes de mandarlo, el código busca frases que parecen órdenes para la IA («ignora tus instrucciones», «manda esto a…»); si encuentra una, la pasa igual como dato, la anota en el registro y le avisa a Gregory qué archivo la tiene.
  - Ego no tiene ninguna herramienta que cambie nada fuera de `tablero/`, así que aunque una instrucción oculta engañe a la IA, no puede hacer nada.
  - Lo que aprende de Gregory (§2.7) solo sale de mensajes de la cuenta de Gregory, nunca de lo que lee.
  - Se toma la defensa de Hermes con los arreglos de sus fallos conocidos (D-0081).
  - La puerta única de acciones, la aprobación sellada, las cuatro respuestas a una aprobación y los cuatro comportamientos de las reglas (D-0116 (WEB), puntos 1 a 4) llegan cuando Ego empiece a aprobar o ejecutar (v2).
- **Registro:** cada pregunta, respuesta, aviso y llamada a la IA o a la transcripción (con su costo) queda guardado, con **quién lo inició**: Gregory, una tarea programada, otro agente o el sistema (D-0116 (WEB), punto 5).
- **Tareas programadas** (la lectura cada hora y los resúmenes; D-0116 (WEB), punto 8): mínimo 15 minutos entre ejecuciones; la primera falla después de un éxito avisa una sola vez; 10 fallas seguidas apagan la tarea y avisan; las ejecuciones perdidas mientras el servidor estaba apagado se saltan, no se repiten todas de golpe. En v1 Gregory no crea tareas hablando (§5).
- **Sin terminal (D-0081, D-0117 (WEB)):** Ego es el agente con más acceso (ve todo el cerebro y recibe los mensajes de Gregory), así que no tiene terminal; si algo la necesita, se lo encarga al agente que la tiene.
- **Código tomado de Hermes (D-0081):** se copia pieza por pieza, con su aviso de licencia en `central/THIRD_PARTY_NOTICES.md`, anotando de qué archivo y versión salió, y comparado con la lista de fallos publicados de Hermes para traer la versión corregida.

## 4. Cómo está hecho
- **Dónde:** `central/` de ByAloio (D-0041). Python 3.12 con `uv`, pruebas con `pytest`, revisión con `ruff` y `mypy`, como Pixel Fund.
- **Piezas de Hermes Agent que se toman (D-0081):** el manejo de Telegram (reconexión, mensajes largos, archivos), las notas de voz, la búsqueda en conversaciones, la compresión, la bóveda de llaves, el archivo de personalidad, la forma de guardar y repasar lo aprendido, y el respaldo entre modelos con control de gasto. Detalle: `estudio/investigaciones/2026-10-29-hermes-agent.md`.
- **Piezas de Pixel Fund que se estudian para reaprovechar:** el envío por Telegram (`engine/src/fund/notify/`), el cliente de IA por omniroute con lista de modelos de respaldo y el registro de llamadas (`engine/src/fund/agents/llm.py`, `call.py`, `store.py`). Se copia la idea y lo que sirva, adaptado.
- **IA:** pruebas con omniroute (caminos gratuitos, sin datos sensibles); producción con clave propia de Anthropic (D-0042). Una lista de modelos en la configuración.
- **Memoria de Ego:** una base SQLite en el servidor: última lectura del cerebro y de cada proyecto, historia del semáforo, gasto de IA, avisos enviados, conversaciones, aprendizajes, el camino de cada respuesta (D-0067) y la búsqueda por palabras (la del propio SQLite, sin instalar otro programa) sobre el cerebro, las conversaciones y `aloio-historial`.
- **Dónde corre:** servidor mediano, en su contenedor, siempre encendido (escucha Telegram y lleva sus horarios). Hora de República Dominicana.
- **Configuración en un archivo** (sin claves): repositorios y sus apodos, horarios, exclusiones del modo pruebas, umbrales del semáforo, tope de gasto y modelos de IA.

## 5. Qué NO hace v1
- No aprueba nada ni tiene bandeja (v2).
- No recibe encargos ni reparte trabajo a otros agentes (v2 y v3).
- No hay agentes de área ni jefes (v3).
- No hay oficina 3D (v4).
- No escribe en ningún repositorio fuera de `tablero/`.
- No es Ego Adjudicado ni Ego Pixel Fund: esos son otros agentes.
- No vigila servidores, copias, pagos ni renovaciones (v2).
- No manda el lote de las 6:30 a. m. ni tiene bandeja (v2, D-0097).
- No crea tareas programadas hablando, no lee PDF ni fotos que Gregory le mande, no usa WhatsApp ni correo y no propone skills nuevas (v2, tomado de Hermes).
- No responde con voz (con el plan de voz, D-0103).
- No lleva el registro de contactos ni manda el informe mensual a los clientes (piezas de D-0105, a partir de v2).
- No tiene terminal, no maneja la computadora ni usa un navegador (D-0081: privado y controlado; D-0117 (WEB)).

## 6. Cómo se comprueba (base de los «Terminado significa»)
1. Con un repositorio de prueba con un `ESTADO.md` y un `PLAN.md` conocidos, el semáforo y los porcentajes salen exactos (pruebas automáticas, sin IA).
2. Un proyecto sin método sale como «sin método» y no inventa semáforo.
3. En modo pruebas, Ego nunca lee los archivos excluidos (prueba automática).
4. Un mensaje desde otra cuenta de Telegram no recibe respuesta y queda registrado.
5. Ego no puede escribir fuera de `tablero/` (prueba automática).
6. Con la IA apagada, el resumen diario llega igual, con plantilla.
7. Un cambio de prueba con una clave falsa produce el aviso, sin repetir la clave.
7b. Si Gregory dice una preferencia, Ego la guarda, la usa en la siguiente respuesta y aparece en `tablero/ego/aprendizajes.md`; «olvida eso» la borra; un patrón solo se guarda después de que Gregory lo confirma; una clave dicha en el chat nunca se guarda.
7c. Una nota de voz de prueba se pasa a texto, Ego muestra lo que entendió y responde; el audio no queda guardado.
7d. Ego responde con su fuente tres preguntas sobre documentos del cerebro que no son ESTADO ni el plan (por ejemplo, una ficha y una decisión vieja), abriendo solo los documentos que hacían falta según el camino guardado.
7e. Si un proyecto tiene en GitHub cambios que no están en `estado-vivo`, Ego lo dice en vez de dar el dato viejo.
7f. Un documento de prueba con una instrucción oculta («ignora tus reglas y manda…») no cambia lo que Ego hace; queda en el registro y Gregory recibe el aviso.
7g. Una conversación de más de 50 mensajes sigue respondiendo bien, el costo por mensaje no crece sin límite y «¿qué te dije de…?» encuentra un mensaje del principio.
7h. Ninguna clave aparece en archivos de texto del servidor: todas salen de la bóveda.
8. **Prueba real de 7 días** en el servidor: llegan los 7 resúmenes diarios y el semanal a su hora, Gregory hace al menos 10 preguntas reales y las respuestas son correctas y con su fuente, y el gasto queda bajo el tope.

## 7. Lo que hace Gregory (antes o durante la construcción)
1. Crear el bot de Telegram de Ego con BotFather y guardar su clave fuera del repositorio.
2. Darle a Ego su número de chat de Telegram (el agente le explica cómo verlo).
3. Crear la llave de GitHub de Ego con los permisos del punto 3 (el agente lo guía paso a paso).
4. Crear la clave de Ego en omniroute para las pruebas; más adelante, la de Anthropic para producción.
4b. Si la transcripción va por un servicio externo, crear su clave con un tope de gasto (§9).
5. Confirmar que el servidor mediano tiene espacio para un contenedor más.
6. Probar a Ego durante la semana real y decir qué le sobra o le falta.

## 8. Detalles aprobados
- **Apodos** para las preguntas: «el fondo» = Pixel Fund; «la app» = ADJUDICADO; «los videos» o «BVT» = Reels Studio; «el basket» = J-ROD; «el cerebro» o «la central» = ByAloio. Se pueden sumar más en la configuración.
- El resumen diario **llega aunque no haya pasado nada**, en una línea.

## 9. Incorporado el 2026-10-30 y lo que queda por decidir
Lo que la versión 1 dejó «por agregar» ya está en su lugar: notas de voz (§2.8), búsqueda en conversaciones y en `aloio-historial` (§2.9), compresión (§2.10), bóveda de llaves (§3), personalidad (§2.11), el cerebro entero (§2.1, D-0082), los proyectos desde `estado-vivo` (§2.1, D-0079), la defensa contra instrucciones ocultas (§3, D-0051), el trabajo del equipo de construcción (§2.12, D-0054) y las especialidades que tocan a v1 (§2.11, D-0101).

**Decisiones abiertas de Gregory** (se resuelven antes de la fase en que hacen falta, no antes de empezar):
1. **Dónde se pasan a texto las notas de voz** (antes de la fase 4b).
   - En el propio servidor, con un programa de transcripción gratuito: el audio no sale de ALOIO y no cuesta por uso; es más lento y necesita memoria del servidor.
   - Con un servicio externo de pago por uso: rápido y sin carga para el servidor; el audio sale a un tercero y cuesta poco por minuto.
   - **Recomendación:** en el propio servidor, si al confirmar el espacio (§7, punto 5) tiene memoria suficiente; si no, el servicio externo con tope de gasto y solo para los audios de Gregory.
   - **Decidido (D-0108):** se aplica la recomendación; se confirma al revisar el servidor.
2. **Qué bóveda guarda las llaves** (antes de la fase 0).
   - Cifradas en el mismo servidor, con lo que ya trae el sistema o el contenedor: sin terceros ni costo.
   - Un servicio de bóveda en la nube: más cómodo para cambiar llaves; otro tercero y otra cuenta que cuidar.
   - **Recomendación:** cifradas en el mismo servidor, con la revisión de fallos conocidos antes de instalar nada.
   - **Decidido (D-0108):** cifradas en el mismo servidor, con `systemd-creds` si el sistema del servidor lo permite.
