# Decisiones de ALOIO del 31 de octubre de 2026: el sistema de investigación de Anthropic y vigilar su blog de ingeniería (D-0140 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0139 (WEB), a las 23:15 del 2026-10-31). Rama `ampliar-agentes`.

## D-0140 (WEB) · 2026-10-31 · Cinco reglas del sistema de varios agentes de Anthropic, y una tarea semanal para estar al día con su blog
Gregory mandó una captura de un video sobre la publicación y pidió buscarla; después: «Me importa estar al día con cada cosa que publiquen en su blog», «Sí, guarda todo» y «apruebo la tarea».

**La publicación:** «How we built our multi-agent research system», del blog de ingeniería de Anthropic (`anthropic.com/engineering/multi-agent-research-system`), del 13 de junio de 2025. Explica la función de Investigación de Claude: un agente principal planea y reparte la búsqueda entre subagentes que trabajan a la vez, guarda su plan en memoria, y un agente de citas pone la fuente a cada dato. Es la misma forma que ALOIO: Ego como agente principal y los departamentos como subagentes. Es de modelos de 2025 (Opus 4 y Sonnet 4), pero las lecciones siguen valiendo.

**Lo que confirma de lo ya decidido:**
- **Cuesta caro:** según la publicación, un agente gasta unas 4 veces lo de un chat y un sistema de varios agentes unas 15 veces. Respalda D-0135 (WEB) y D-0136 (WEB): no se construyen ni se usan agentes porque sí.
- **Resultados a archivos y el plan guardado** para no perderlo cuando la conversación se llena: D-0139 (WEB).
- **Fuente en cada dato:** ya es regla del cerebro.

### Cinco reglas que se toman
1. **En Construcción, un solo agente escribe el código.** La publicación dice que la mayoría de las tareas de programar tienen pocas partes que se puedan hacer a la vez y que varios agentes no les convienen. Un ANBU escribe; los demás revisan o leen. Nunca dos escribiendo lo mismo a la vez.
2. **Cada encargo con cuatro partes:** objetivo, cómo se entrega, qué herramientas y fuentes usar, y hasta dónde llega (qué no le toca). Sin eso, los agentes repiten trabajo o dejan huecos. Es el formato de los encargos de Ego y de los jefes.
3. **Esfuerzo según lo que se pide:** una pregunta simple, 1 agente; una comparación, de 2 a 4; muchos agentes solo para una investigación grande. Sus primeras versiones lanzaban 50 subagentes para preguntas simples. Va como regla de Ego cuando reparta trabajo (v2).
4. **Cómo empieza el examen de Ego** (completa D-0134 (WEB)): con unas **20 preguntas reales** basta al principio. Un revisor con IA califica cada respuesta de 0 a 1 (exactitud, fuentes, si está completa, calidad de las fuentes) con aprobado o reprobado, y **Gregory o una persona revisa también**, porque el revisor con IA no lo ve todo.
5. **Cuando un agente cambia algo, se revisa cómo quedó al final** (por ejemplo, que el cliente quedó bien registrado), no cada paso; en trabajos largos, en puntos de control.

### Tarea semanal: blog de ingeniería de Anthropic
- **Qué hace:** cada lunes por la mañana revisa si Anthropic publicó algo nuevo en `anthropic.com/engineering`. Si hay algo, escribe la revisión en `estudio/vigilancia/anthropic-blog/AAAA-MM-DD.md` (qué es, si le sirve a ALOIO o a una idea a futuro y dónde se aplicaría, igual que las revisiones de la web) y le manda a Gregory un resumen corto en español. Si no hay nada nuevo, lo dice en una línea.
- **La primera vez** cubre lo publicado en los últimos 60 días, para ponerse al día.
- **Nada se instala ni se decide solo:** lo que valga la pena se revisa con Gregory y, si se aprueba, se anota como decisión.
- **Mismo formato que la vigilancia de Hermes** (tarea semanal ya existente): carpeta en `estudio/vigilancia/`, archivo `ULTIMA-REVISION` y subida a la rama del cerebro que diga `RAMA-DEL-CEREBRO`.
- **Después:** cuando Kite (Investigador, I+D) esté construido, toma esta vigilancia dentro de ALOIO y la tarea programada se apaga.
- Tarea programada: «Vigilar el blog de ingeniería de Anthropic», lunes a las 7:23 a. m. (hora de RD), identificador `trig_011K78a9YGuFeiMau7jBX1wB`, creada el 2026-10-31 con aviso al teléfono; primera vuelta el lunes 2 de noviembre. Corre sin pedir aprobación en cada paso, pero solo escribe en `estudio/vigilancia/anthropic-blog/`.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): a **ALOIO Academy**, como material de estudio sobre cómo se construyen agentes; y la vigilancia del blog alimenta el radar de ideas.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0140 (WEB).
- Especificación de Ego v1 y `docs/PLAN.md`: el examen empieza con 20 preguntas reales, revisor con IA de 0 a 1 y revisión humana (regla 4); revisar el resultado final de lo que cambie un agente (regla 5).
- Ficha de Kakashi y regla común de Construcción: un solo ANBU escribe el código (regla 1).
- Especificación de Ego v2 (reparto de encargos): el formato de cuatro partes (regla 2) y el esfuerzo según lo que se pide (regla 3).
- `estudio/ideas/LEEME.md` o el plan maestro: anotar las dos vigilancias semanales activas (Hermes y blog de Anthropic).
- Ficha de Kite: dueño futuro de la vigilancia del blog de Anthropic, junto con la de Hermes.
