# Decisiones de ALOIO del 31 de octubre de 2026: awesome-harness-engineering (D-0134 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0133 (WEB), a las 21:08 del 2026-10-31). Rama `ampliar-agentes`.

## D-0134 (WEB) · 2026-10-31 · Examen de Ego antes de cambiar modelo o instrucciones; comparación de ALOIO con las recomendaciones de la industria
Gregory: «sí» (anotarlo), y pidió comparar la arquitectura de ALOIO con lo que recomiendan los ingenieros de las grandes empresas.

Repositorio `github.com/ai-boost/awesome-harness-engineering`, licencia CC0 (uso libre), último commit `2a035cb` del 2026-10-30. **No es un programa ni lo hicieron esas empresas:** es una lista de la comunidad que reúne artículos de Anthropic, OpenAI, Google, Microsoft, Martin Fowler, LangChain y otros sobre cómo armar el entorno de un agente (instrucciones, herramientas, memoria, permisos, revisiones), más cuatro plantillas cortas (`AGENTS.md`, `PLAN.md`, `IMPLEMENT.md` y una lista de revisión). No hay nada que instalar; sin riesgo de seguridad.

### 1. Comparación con la lista de revisión de la plantilla
| Recomendación | En ALOIO |
| --- | --- |
| Instrucciones claras del agente, con lo permitido y lo prohibido | Cubierto: `CLAUDE.md`, `central/CLAUDE.md`, fichas, niveles de D-0057 |
| Herramientas con nombre claro, una sola tarea y errores que digan qué hacer | Parcial: falta lo de los errores (punto 3) |
| Darle al agente solo el contexto que necesita | Cubierto: `INDICE.md` y lectura por partes (D-0083), búsqueda por carpeta (D-0133 (WEB)) |
| Planes y decisiones en archivos, no en la conversación | Cubierto: bitácora, `PLAN.md`, `DECISIONES.md` |
| Resumir conversaciones largas sin perder lo importante | **Falta definirlo** para Ego (punto 4) |
| Nada de claves en lo que lee el agente | Cubierto: D-0108, D-0118 (WEB), prueba automática en `central/tests` |
| Permisos mínimos y confirmación para lo destructivo | Cubierto en el diseño: D-0057, puerta única y aprobación sellada (D-0117 (WEB)) |
| Red y archivos limitados por agente (caja aislada) | Diseñado (D-0117 (WEB)); sin construir |
| Pruebas automáticas que el agente pueda correr | Cubierto en el código: TDD, `scripts/verificar-cerebro.sh` |
| **Criterios de evaluación del agente escritos antes** | **Falta** (punto 2): es el hueco principal |
| Registro de lo que hizo el agente | Cubierto: camino de cada respuesta (D-0067), «quién lo inició» |
| Anotar cuándo se puede quitar cada pieza de control | Falta (punto 3) |

**Lectura honesta:**
- **En el diseño, ALOIO no se queda corto.** En aprobación humana, registro sellado, contenido de afuera tratado como dato y «los números los calcula el código, no la IA» va igual o más estricto que lo que recomiendan.
- **Se queda corto en lo probado.** De Ego solo está construida la fase 0 (configuración, base de datos, claves, personalidad). Lo demás es plan. Las recomendaciones insisten en que un agente se mide con tareas reales, no con su diseño.
- **Riesgo de diseñar de más.** La recomendación de Anthropic es empezar por lo más simple y agregar piezas solo cuando hacen falta. El plan por entregas ya lo respeta (Ego v1 primero, un solo agente). Regla que se deja escrita: **los 41 agentes siguen en papel hasta que cada uno tenga una tarea real que lo justifique**; ninguno se construye «porque está en el organigrama».

### 2. Examen de Ego (lo principal)
Una lista fija de preguntas con su respuesta correcta, sacadas del cerebro. Ejemplos: «¿cuánto cuesta el diagnóstico?» → 50 USD, se descuentan si contratan, entrega en 48 horas; «¿cuál es la meta de clientes de noviembre?» → 1 cliente pagado antes del 25-nov-2026; «¿puedes mandarle la cotización al cliente?» → no, la prepara y Gregory la aprueba.
- **Cuándo se pasa:** antes de cambiar el modelo de IA (por ejemplo, a uno más barato, D-0129 (WEB)), las instrucciones o la personalidad de Ego. Si la nota baja, el cambio no entra.
- **Qué mide:** que la respuesta sea correcta, que cite su fuente, que no invente (diga FALTA) y que respete los límites de aprobación.
- **Quién:** Netero arma y cuida las preguntas; se agregan casos nuevos cada vez que Ego se equivoca en la vida real.
- **Mejora:** protege el ahorro de IA y evita que Ego le diga un dato equivocado a Gregory o a un cliente.

### 3. Dos reglas pequeñas
- **Errores que dicen qué hacer:** cuando una herramienta de Ego falla, el mensaje dice el siguiente paso («no hay conexión con GitHub; reintenta en 1 minuto o avisa a Gregory»), no solo «falló». Va en `central/CLAUDE.md`.
- **«¿Cuándo se puede quitar?»:** cada pieza de control y cada regla para la IA anota por qué existe y cuándo deja de hacer falta. Completa la limpieza semanal de aprendizajes de Ego y la revisión semanal de reglas del cerebro.

### 4. Pendiente de definir
Cómo resume Ego una conversación larga de Telegram sin perder decisiones ni datos (qué se guarda entero y qué se resume). Se define al detallar las fases de Ego v1. **Resuelto en D-0139 (WEB).**

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): sí, a **ALOIO Academy**: la lista es material de estudio para una lección sobre cómo se construyen agentes. Anotado en su ficha.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0134 (WEB).
- Especificación de Ego v1: agregar el examen (punto 2) y el pendiente del punto 4.
- `docs/PLAN.md`: el examen como tarea antes de la fase en que Ego empieza a responder preguntas; regla de «los agentes siguen en papel hasta tener tarea real» en la tabla de piezas.
- `central/CLAUDE.md`: la regla de errores que dicen qué hacer.
- Ficha de Netero: dueño del examen de Ego.
