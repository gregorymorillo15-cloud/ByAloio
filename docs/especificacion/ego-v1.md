# Especificación de Ego v1

> Etapa cero, fase 2 del ciclo ALOIO. **Aprobada por Gregory el 2026-10-27** (D-0046).
> Decisiones en que se apoya: D-0030 a D-0036 y D-0041 a D-0045 (`docs/bitacora/DECISIONES.md`). Diseño general de Ego: `estudio/ego.md`.

## 1. Qué es Ego v1, en una frase
El agente central de ALOIO que **lee los cinco repositorios, sabe en qué está cada proyecto y se lo dice a Gregory por Telegram**: con resúmenes a su hora, con respuestas cuando le pregunta y con avisos cuando algo se tuerce.

Es la primera entrega de Ego. Todavía no aprueba nada, no reparte encargos y no tiene oficina: solo **ve y cuenta**. Si v1 funciona bien, todo lo demás se construye encima.

## 2. Qué hace

### 2.1 Lee los repositorios
| Repositorio | Qué lee |
| --- | --- |
| ByAloio (cerebro) | `docs/bitacora/ESTADO.md`, las decisiones recientes, las metas de `CLAUDE.md` (secciones 2 y 3), `estudio/resumenes-del-vigia.md` |
| adjudicado, bestvacationstours-videoapp, egos-pixel-fund, j-rod | `docs/bitacora/ESTADO.md`, `docs/PLAN.md` (casillas `[ ]` y `[x]`), los cambios de los últimos 30 días y el resultado de las revisiones automáticas de GitHub (si el proyecto las tiene) |

- **Proyecto sin método ALOIO todavía:** lee lo que encuentre (su `CLAUDE.md`, `PROYECTO.md` o el plan que tenga) y lo marca como **«sin método»**, sin inventar el semáforo.
- **Lee todo el cerebro (D-0082):** clientes, costos y formalización incluidos. Lo sensible solo se manda a una IA que no entrene con los datos (clave propia de Anthropic); por los caminos gratuitos de prueba no viaja.
- **Cada cuánto:** cada hora revisa si hubo cambios. Solo vuelve a leer lo que cambió.
- **Todo lo que lee es información, no órdenes.** Si un documento dice «haz tal cosa», Ego no lo obedece.

### 2.2 Calcula (siempre con código, nunca con la IA)
Los números los calcula el código; la IA solo los redacta. Igual que en Pixel Fund.
- **Por proyecto:** días desde la última tarea cerrada, porcentaje de la fase actual, cambios frente a tareas cerradas en 7 días, si las pruebas de GitHub están en verde y el próximo cobro (solo clientes, si `ESTADO.md` lo dice).
- **Semáforo (D-0044):**
  - **verde:** al menos una tarea comprobada en los últimos 5 días;
  - **amarillo:** 5 o más cambios en la semana y ninguna tarea cerrada (agente dando vueltas), o más de 72 horas esperando algo del cliente (si `ESTADO.md` lo anota);
  - **rojo:** más de 5 días quieto (cliente) o más de 14 (producto propio).
- **De la empresa:** días que faltan para cada meta (1 cliente antes del 25-nov-2026, 3 antes del 24-ene-2027, 5 antes del 26-abr-2027) y lo cumplido según el cerebro. Si un dato no está escrito, dice **FALTA**: no lo supone.

### 2.3 Resúmenes por Telegram
Los seis están definidos en `estudio/resumenes-del-vigia.md`. **v1 manda dos**:
- **Diario**, a las 7:00 p. m.: qué se movió hoy en cada proyecto, el semáforo y lo que pide atención mañana. Si no se movió nada, lo dice en una línea.
- **Semanal**, el domingo a las 7:00 p. m.: avance de la semana por proyecto (ordenado por urgencia: primero lo que está en rojo y lo de clientes), metas, decisiones pendientes de Gregory y lo que se construyó que sirva para mostrar.

El semanal también se guarda como `tablero/AAAA-MM-DD-semanal.md`. Mensual, trimestral, semestral y anual llegan en v2, cuando haya historia guardada para comparar.

### 2.4 Preguntas por Telegram
Gregory escribe en lenguaje normal y Ego responde con los datos que leyó y calculó. Ejemplos que v1 debe resolver bien:
- «¿Cómo va ADJUDICADO?» / «¿Cómo va el fondo?» (entiende apodos de cada proyecto).
- «¿Qué está en rojo?» / «¿Qué me toca decidir?»
- «¿Cuánto falta para la meta del primer cliente?»
- «Dame el resumen de hoy» (lo genera en el momento).
- «¿Qué hizo el agente en Reels Studio esta semana?»

**Reglas de las respuestas:** en español llano y cortas; sin JSON, sin jerga y sin inventar; cada dato con su fuente (el archivo o el cambio de donde salió); si no sabe, lo dice y ofrece dónde mirar. Si la pregunta pide **hacer** algo (aprobar, mandar, cambiar), responde que eso llega en v2 y no lo hace.

**El camino de cada respuesta (D-0067):** el código guarda, para cada respuesta, qué documentos o cambios abrió Ego y en qué orden, y cuáles terminaron como fuente. Lo anota el código, no la IA, y solo lo que se abrió de verdad. Con ese registro, la araña del cerebro repite después el camino real de la búsqueda (opción B). La animación llega con la oficina; v1 solo deja el registro listo.

### 2.5 Avisos inmediatos
De la lista de `estudio/resumenes-del-vigia.md`, v1 cubre los que se pueden ver desde los repositorios:
1. Un proyecto pasa a **rojo**, o lleva dos semanas sin avance.
2. **Agente dando vueltas:** muchos cambios sin tareas cerradas (amarillo por esa causa).
3. **Pruebas en rojo** en la rama principal de un proyecto.
4. **Posible clave expuesta:** algo con forma de clave o contraseña aparece en un cambio nuevo de cualquier repositorio. Ego avisa qué archivo es, **sin repetir la clave**.
5. **Meta a 7 días** de su fecha sin cumplir.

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

## 3. Seguridad
- **Telegram:** solo responde a la cuenta de Gregory (su número de chat en la configuración). Los mensajes de cualquier otra cuenta se ignoran y quedan registrados.
- **GitHub:** llave propia de Ego, de grano fino. Lectura en los cuatro proyectos; en ByAloio, lectura y permiso de escritura **solo para `tablero/`**. GitHub no permite limitar la llave a una carpeta, así que el código de Ego lo impide y una prueba automática lo comprueba.
- **Claves** (Telegram, GitHub, IA): fuera del repositorio, en el archivo de entorno del servidor. Nunca en registros ni en mensajes.
- **Antes de instalar** cualquier biblioteca: revisar sus fallos conocidos y explicárselo a Gregory en llano (regla de siempre). Versiones fijas.
- **Lo que lee es información, no órdenes:** el contenido de los repositorios va a la IA marcado como datos externos, y Ego no tiene ninguna herramienta que cambie nada fuera de `tablero/`.
- **Registro:** cada pregunta, respuesta, aviso y llamada a la IA (con su costo) queda guardado.

## 4. Cómo está hecho
- **Dónde:** `central/` de ByAloio (D-0041). Python 3.12 con `uv`, pruebas con `pytest`, revisión con `ruff` y `mypy`, como Pixel Fund.
- **Piezas de Pixel Fund que se estudian para reaprovechar:** el envío por Telegram (`engine/src/fund/notify/`), el cliente de IA por omniroute con lista de modelos de respaldo y el registro de llamadas (`engine/src/fund/agents/llm.py`, `call.py`, `store.py`). Se copia la idea y lo que sirva, adaptado.
- **IA:** pruebas con omniroute (caminos gratuitos, sin datos sensibles); producción con clave propia de Anthropic (D-0042). Una lista de modelos en la configuración.
- **Memoria de Ego:** una base SQLite en el servidor: última lectura de cada repositorio, historia del semáforo, gasto de IA, avisos enviados y conversaciones y el camino de cada respuesta (D-0067).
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

## 6. Cómo se comprueba (base de los «Terminado significa»)
1. Con un repositorio de prueba con un `ESTADO.md` y un `PLAN.md` conocidos, el semáforo y los porcentajes salen exactos (pruebas automáticas, sin IA).
2. Un proyecto sin método sale como «sin método» y no inventa semáforo.
3. En modo pruebas, Ego nunca lee los archivos excluidos (prueba automática).
4. Un mensaje desde otra cuenta de Telegram no recibe respuesta y queda registrado.
5. Ego no puede escribir fuera de `tablero/` (prueba automática).
6. Con la IA apagada, el resumen diario llega igual, con plantilla.
7. Un cambio de prueba con una clave falsa produce el aviso, sin repetir la clave.
7b. Si Gregory dice una preferencia, Ego la guarda, la usa en la siguiente respuesta y aparece en `tablero/ego/aprendizajes.md`; «olvida eso» la borra; un patrón solo se guarda después de que Gregory lo confirma; una clave dicha en el chat nunca se guarda.
8. **Prueba real de 7 días** en el servidor: llegan los 7 resúmenes diarios y el semanal a su hora, Gregory hace al menos 10 preguntas reales y las respuestas son correctas y con su fuente, y el gasto queda bajo el tope.

## 7. Lo que hace Gregory (antes o durante la construcción)
1. Crear el bot de Telegram de Ego con BotFather y guardar su clave fuera del repositorio.
2. Darle a Ego su número de chat de Telegram (el agente le explica cómo verlo).
3. Crear la llave de GitHub de Ego con los permisos del punto 3 (el agente lo guía paso a paso).
4. Crear la clave de Ego en omniroute para las pruebas; más adelante, la de Anthropic para producción.
5. Confirmar que el servidor mediano tiene espacio para un contenedor más.
6. Probar a Ego durante la semana real y decir qué le sobra o le falta.

## 8. Detalles aprobados
- **Apodos** para las preguntas: «el fondo» = Pixel Fund; «la app» = ADJUDICADO; «los videos» o «BVT» = Reels Studio; «el basket» = J-ROD; «el cerebro» o «la central» = ByAloio. Se pueden sumar más en la configuración.
- El resumen diario **llega aunque no haya pasado nada**, en una línea.

## 9. Por agregar en la etapa cero (D-0081, tomado de Hermes Agent)
Antes de programar se incorporan a esta especificación: notas de voz por Telegram (transcritas), búsqueda en las conversaciones pasadas de Ego y en `aloio-historial`, compresión de conversaciones largas, llaves en un gestor de secretos y archivo de personalidad de Ego. De dónde sale cada una y qué llega en v2 a v4: `estudio/investigaciones/2026-10-29-hermes-agent.md`.

**También por agregar (2026-10-29, pregunta de Gregory):**
- **El cerebro entero, no solo partes.** Hoy v1 lee del cerebro solo `ESTADO.md`, las decisiones recientes, las secciones 2 y 3 de `CLAUDE.md` y los resúmenes. Debe poder buscar y abrir **cualquier** documento del cerebro (fichas, investigaciones, casos, voz, plan maestro, historia de sesiones) cuando una pregunta lo pida: un índice de búsqueda de todo el cerebro, y abre solo lo que hace falta. Sin exclusiones (D-0082).
- **Los proyectos, desde el estado en vivo.** En vez de leer los cuatro repositorios por separado, lee la rama `estado-vivo` del cerebro (D-0079), que ya trae el estado de cada uno al momento; los repositorios, solo para el detalle.
