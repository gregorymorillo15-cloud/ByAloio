# Decisiones de ALOIO del 31 de octubre de 2026: los agentes se construyen solos al empezar a trabajar (D-0137 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0136 (WEB), a las 21:27 del 2026-10-31). Rama `ampliar-agentes`.

## D-0137 (WEB) · 2026-10-31 · La regla de D-0136 (WEB) entra al arranque de cada sesión, y Ego se sigue construyendo con su equipo
Gregory preguntó por qué no se construyó ningún ANBU para construir a Ego, y después: «quiero estar seguro de que, cuando me siente en VS Code a continuar con la construcción de Ego y del resto del sistema, que va a necesitar muchos ANBU para muchas tareas, en ese momento van a empezar a construirse».

**Por qué no hubo ANBU en la fase 0 de Ego:** las fichas se aprobaron el 2026-10-30, el mismo día en que se cerró la fase 0, y los ANBU viven en `.claude/agents/`, copiados desde Gedo Mazo por el kit; esa pieza 0 del plan sigue a medias. La fase 0 la hizo el agente general de Claude Code con el método ALOIO.

**Para que no dependa de que alguien se acuerde, se deja escrito en lo que el agente de VS Code lee al empezar** (hecho desde la web, con archivos de instrucciones que no chocan con el trabajo de la PC):
1. **Registro creado:** `estudio/fichas/estado-de-construccion.md`, con Ego y los 41 agentes (8 jefes y 33 agentes). Hoy todos «en papel»; Ego, en construcción.
2. **`/iniciar-sesion` del cerebro, paso 3b:** si hay decisiones de la web sin pasar a `DECISIONES.md`, las propone antes de cualquier otra tarea. Así D-0132 (WEB) a D-0137 (WEB) se aplican al abrir VS Code, no cuando alguien lo pida.
3. **`/iniciar-sesion` del cerebro, paso 6b:** al proponer el objetivo, busca qué agentes hacen esas tareas y su estado; si alguno está en papel, el primer paso del objetivo es construirlo con la receta de D-0136 (WEB), sin preguntarle a Gregory como decisión. Lo mismo si aparece a mitad de la sesión.
4. **Plantilla del kit del método** (`estudio/metodo-aloio/plantillas/claude/commands/iniciar-sesion.md`): el mismo paso 6b, para que pase igual en Best Vacations Tours, J-ROD, ADJUDICADO y Pixel Fund.

**Para la fase 1 de Ego (recomendación):** antes de empezarla, Kakashi construye a ANBU 1 (Planificador), ANBU 4 (Guía de pruebas), ANBU 5 (Revisor de Python), ANBU 9 (Revisor de seguridad: llave de GitHub y detector de frases que parecen órdenes) y ANBU 15 (Documentador). Si una skill suya todavía no pasó por SkillSpector (pieza 0 de Gedo Mazo), se construye sin ella y se agrega después. Es también la primera prueba real de la receta y del examen de los agentes.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0137 (WEB).
- Subir la versión del kit del método (v1 → v1.1) por el cambio en su `iniciar-sesion.md` y dejar `REGULARIZAR-METODO-ALOIO.md` en cada proyecto, según `docs/metodo-aloio/README.md`.
- `docs/PLAN.md`, fase 1 de Ego: primera tarea, «construir ANBU 1, 4, 5, 9 y 15 con la receta de D-0136 (WEB)».
- `estudio/fichas/README.md`: enlazar el registro de construcción.
