# Decisiones de ALOIO del 31 de octubre de 2026: cómo sabe el equipo que hay que construir un agente (D-0136 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0135 (WEB), a las 21:20 del 2026-10-31). Rama `ampliar-agentes`.

## D-0136 (WEB) · 2026-10-31 · Construir un agente cuando una tarea lo necesita, sin decisión nueva
Gregory: «No guardaremos los agentes, porque ya decidimos que se construyen cuando se necesiten. Pero no quiero que cuando se necesiten se tome otra decisión. ¿Cómo sabrá el equipo que los necesita y que tiene que construirlos?»

### 1. La decisión ya está tomada
Las 41 fichas y sus skills ya están aprobadas (D-0058, D-0074, D-0075, D-0085, D-0092, D-0100, D-0102). Construir un agente es **cumplir** esa aprobación, no tomar una nueva. Por eso no sube a Gregory como pregunta: **lo aprueba Kakashi (nivel 2) y a Gregory le llega solo el aviso** en el lote del día: «se construyó X para la tarea Y».

### 2. Un registro de qué agentes están construidos
Archivo nuevo `estudio/fichas/estado-de-construccion.md`: una fila por agente (Ego y los 41: los 8 jefes y sus 33 agentes), con su estado:
- **en papel:** ficha aprobada, todavía sin construir;
- **activo:** construido, con fecha, tarea que lo pidió y commit.

Hoy: Ego en construcción (fase 0 cerrada); todos los demás, en papel. Komugi lo cuida y aparece en `INDICE.md`.

### 3. Cómo se detecta que hace falta
Cada ficha ya tiene su **tabla de tareas** (qué hace, cuándo, qué entrega, con qué nivel). Ese es el mapa: toda tarea se compara con esas tablas para saber quién la hace.
- **Hoy, en VS Code (antes de que Ego reparta encargos):** al planear una tarea, el agente de la sesión busca en las fichas qué agente la hace y mira su estado en el registro. Si está **en papel**, lo dice al proponer el plan: «esta tarea es de ANBU 7; está en papel; primero se construye». Va como regla en `/iniciar-sesion` y en el método.
- **Después (Ego v2, cuando reparta encargos):** Ego hace la misma comparación al recibir cada encargo, sin que nadie se lo pida, y si el agente está en papel le pasa a Construcción el encargo de construirlo antes que el trabajo.

### 4. La receta fija para construirlo (siempre la misma, sin decidir nada)
1. Pasar la ficha al archivo que el sistema lee para crear agentes (D-0119 (WEB), punto 6).
2. Pasar sus skills por SkillSpector (D-0094).
3. Escribirle de 3 a 5 preguntas de examen, sacadas de su tabla de tareas (D-0134 (WEB)), y que las pase.
4. Marcarlo «activo» en el registro y avisar a Gregory en el lote del día.
5. Hacer la tarea que lo pidió.

Una vez activo, **se queda activo**: no se apaga ni se guarda por falta de uso (D-0135 (WEB)).

### 5. Lo único que sí sube a Gregory como decisión
- La tarea **no está en ninguna ficha**: ¿agente nuevo o se le agrega a uno que ya existe? (nivel 1).
- Para construirlo hace falta **algo que la ficha no tiene**: una skill nueva, un permiso más alto, una herramienta o suscripción de pago (nivel 1, por D-0057).
- SkillSpector da **riesgo alto**: lo revisa Gojo antes de que llegue a Gregory (D-0094).
- Lo que sigue **pendiente de aprobar** en su ficha (por ejemplo, las voces de Hinata y los agentes que hablan con personas): esa parte espera; el resto del agente se construye sin ella.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0136 (WEB).
- Crear `estudio/fichas/estado-de-construccion.md` con la tabla de los agentes y su estado de hoy.
- `estudio/fichas/README.md`: enlazar el registro.
- `/iniciar-sesion` y `estudio/metodologia.md`: la regla del punto 3 (buscar en las fichas quién hace la tarea y si está construido).
- `docs/PLAN.md`: la receta del punto 4 como tarea fija de Construcción; en la entrega de Ego v2, que Ego haga la comparación al repartir encargos.
- Ficha de Kakashi: aprueba la construcción de agentes (nivel 2) con la receta del punto 4.
