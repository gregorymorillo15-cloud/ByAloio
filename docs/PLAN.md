# Plan de construcción de la central de ALOIO

Método ALOIO (`estudio/metodologia.md`). Cada fase termina solo cuando se cumple su **«Terminado significa»**. No se empieza una fase sin cerrar la anterior, salvo que Gregory lo autorice. Una tarea se marca `[x]` solo cuando su prueba pasó.

- **En espera (D-0048):** no se construye hasta cerrar la etapa cero de toda la central (todos los agentes y el organigrama).
- **Qué se construye primero:** Ego v1, según `docs/especificacion/ego-v1.md` (aprobada, D-0046).
- **Dónde:** `central/` (D-0041). Reglas del código: `central/CLAUDE.md`.
- **Entregas siguientes (sin planificar todavía):** v2 bandeja de aprobaciones, encargos y avisos de servidores, copias, pagos y renovaciones; v3 agentes de área y jefes de departamento; v4 oficina 3D. Cada una pasa antes por su etapa cero.

## Hoja de ruta de construcción (todo lo que se va a programar, en orden)

Añadida el 2026-10-29. Esta tabla es la guía al desarrollar: dice **por dónde vamos** y **qué falta**. Cada pieza pasa por su etapa cero (fases 0 a 5 del método) antes de programarse, y al llegar a la fase 5 tiene su propio plan por fases con «Terminado significa» (en este archivo o en `docs/planes/`). El avance de todo lo que no es código está en `estudio/plan-sistema-aloio.md` (plan maestro).

| Orden | Pieza | Para qué | Etapa cero | Plan por fases |
| --- | --- | --- | --- | --- |
| 1 | Ego v1 (vigía, resúmenes, preguntas por Telegram) | Saber cómo va todo sin abrir nada | Especificación aprobada (D-0046) | Abajo, fases 0 a 6 |
| 2 | Ego v2 (bandeja de aprobaciones, encargos, avisos de servidores, pagos y renovaciones; además, lo tomado de Hermes: tareas programadas por voz o texto, skills que Ego propone, perfiles para Ego Adjudicado y Ego Pixel Fund, WhatsApp y correo, MCP; D-0081) | Aprobar todo por Telegram | Falta | Falta |
| 3 | Recepción con texto (Hinata: chat de la web y WhatsApp) | Filtrar curiosos y pasar calificados a Ventas | Ficha aprobada; falta el guion, el sitio web y el número | Falta |
| 4 | Comenta y recibe de Instagram (OpenReply u otra opción) | Atraer prospectos y crear comunidad | Investigado; decisión pendiente | Falta |
| 5 | Ego v3 (agentes de área y jefes de departamento) | Que los 35 agentes trabajen y sus jefes revisen | Fichas listas salvo Construcción | Falta |
| 6 | Voz (llamadas, audios de WhatsApp, traspasos) | Que Hinata atienda por teléfono | Plan propuesto; decisiones pendientes (D-0077) | Falta |
| 7 | Conexión con la API de Sterling García (e-CF) | Facturar a los clientes | Falta (cuando haya clientes, D-0078) | Falta |
| 8 | Ego v4 (oficina 3D y cerebro con la araña conectados a datos reales) | Ver la empresa trabajando | Edificio, personajes y cerebro aprobados (D-0059 a D-0073) | Falta |
| Futuro | ALOIO como PSFE | Margen propio en facturación electrónica | Meta, sin plan (D-0078) | — |

El orden puede cambiar si Gregory lo decide (por ejemplo, adelantar la Recepción por la meta del primer cliente). Los proyectos de cliente y los productos propios (ADJUDICADO, Pixel Fund, J-ROD, Reels Studio) llevan su propio `docs/PLAN.md` en su repositorio.

### Cómo funciona la guía al desarrollar
1. Al abrir la sesión (`/iniciar-sesion`), el arranque lee `docs/bitacora/ESTADO.md` y este plan, y propone: «vamos por la pieza X, fase Y; la siguiente tarea es Z».
2. Una tarea se marca `[x]` solo cuando su prueba pasó; una fase se cierra solo cuando se cumple su «Terminado significa».
3. Al cerrar la sesión (`/cerrar-sesion`) se actualizan las casillas, `ESTADO.md` («qué falta») y el plan maestro.
4. Si aparece algo nuevo, se agrega como tarea en su fase o como fila en esta tabla; nunca queda solo en la conversación.

## Ego v1

### Fase 0 · Base del código
Plan detallado: `docs/planes/AAAA-MM-DD-fase-0.md` (lo escribe el agente al empezar la fase).
- [ ] Estructura de `central/` (paquete `ego`, `tests/`, `pyproject.toml` con Python 3.12 y `uv`), con versiones fijas.
- [ ] Revisión de fallos conocidos de cada biblioteca antes de instalarla, explicada a Gregory en llano.
- [ ] Configuración en archivo (repositorios y apodos, horarios, exclusiones del modo pruebas, umbrales del semáforo, tope de gasto, modelos de IA) validada al arrancar; claves solo por variables de entorno, con `.env.example` sin valores.
- [ ] Base SQLite con sus tablas (lecturas, semáforo, gasto, avisos, conversaciones).
- [ ] Revisiones automáticas en GitHub para `central/` (pruebas, `ruff`, `mypy`) y control de que no haya claves ni direcciones de servidores.

**Terminado significa**: `uv run pytest`, `ruff` y `mypy` pasan en la PC y en GitHub; Ego arranca con una configuración de ejemplo y se niega a arrancar si falta un dato obligatorio, diciéndolo en español.

### Fase 1 · Lectura de los repositorios
**Antes:** Gregory crea la llave de GitHub de Ego (el agente lo guía; especificación §3).
- [ ] Cliente de GitHub de solo lectura para los cinco repositorios; detecta cambios cada hora y solo vuelve a leer lo que cambió.
- [ ] Lectura de `ESTADO.md`, `PLAN.md`, cambios de 30 días y resultado de las revisiones de GitHub; si el proyecto no tiene método, lo marca «sin método».
- [ ] Exclusiones del modo pruebas (D-0042).
- [ ] Escritura solo en `tablero/` de ByAloio, impedida por código en cualquier otra ruta.
- [ ] Lo leído se guarda marcado como datos externos.

**Terminado significa**: pasan las comprobaciones 2, 3 y 5 de la especificación (§6); una lectura real de los cinco repositorios, sin enviar nada, muestra en la terminal qué encontró de cada uno.

### Fase 2 · Cálculos
- [ ] Días desde la última tarea cerrada, porcentaje de la fase, cambios frente a tareas cerradas, estado de las pruebas y próximo cobro.
- [ ] Semáforo (D-0044) y días que faltan para cada meta; FALTA cuando el dato no está escrito.
- [ ] Repositorios de prueba con `ESTADO.md` y `PLAN.md` conocidos para las pruebas.

**Terminado significa**: pasa la comprobación 1 (§6); todo lo que calcula tiene pruebas con casos extremos (proyecto vacío, fechas raras, plan sin casillas) y cobertura de al menos 95 %.

### Fase 3 · Telegram y resúmenes sin IA
**Antes:** Gregory crea el bot con BotFather y da su número de chat.
- [ ] Bot que solo responde a la cuenta de Gregory; lo demás se ignora y se registra.
- [ ] Resumen diario (7:00 p. m.) y semanal (domingo 7:00 p. m.) con plantilla fija, hora de República Dominicana; el diario llega aunque no pase nada.
- [ ] El semanal se guarda en `tablero/AAAA-MM-DD-semanal.md`.

**Terminado significa**: pasan las comprobaciones 4 y 6 (§6); en un chat de prueba llegan el diario y el semanal a su hora, con números correctos y sin IA.

### Fase 4 · La IA
**Antes:** Gregory crea la clave de Ego en omniroute.
- [ ] Cliente de IA con lista de modelos de respaldo (idea tomada de Pixel Fund), con el contenido de los repositorios siempre marcado como datos externos.
- [ ] Contador de gasto por llamada, aviso al 80 % y paso a modo sin IA al llegar a 50 USD al mes.
- [ ] Resúmenes redactados por la IA con los números del código.
- [ ] Preguntas en lenguaje normal, con apodos, con la fuente de cada dato; si piden hacer algo, explica que llega en v2.

**Terminado significa**: los cinco ejemplos de preguntas de la especificación (§2.4) responden bien y con su fuente en el chat de prueba; con la IA apagada o el tope alcanzado, todo sigue funcionando con plantilla; la prueba del tope pasa.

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
- [ ] Contenedor en el servidor mediano, siempre encendido, con copia de la base SQLite.
- [ ] Semana real con Gregory.

**Terminado significa**: pasa la comprobación 8 (§6): siete resúmenes diarios y el semanal a su hora, al menos 10 preguntas reales de Gregory con respuestas correctas y con su fuente, el gasto bajo el tope, y Ego guardó y usó al menos un aprendizaje real de Gregory. Gregory dice qué le sobra o le falta, y eso abre la etapa cero de v2.

## Ideas para después (no comprometidas)
- Los otros cuatro resúmenes (mensual, trimestral, semestral y anual) en cuanto haya historia guardada.
- Paso de omniroute a la clave propia de Anthropic en producción (D-0042).
