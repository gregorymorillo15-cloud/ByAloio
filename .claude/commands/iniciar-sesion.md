---
description: Inicia una sesión de trabajo con el método ALOIO
---
Sigue el inicio de sesión del método ALOIO, paso a paso. Todo lo que me digas, en español llano.

1. Si la memoria no se cargó al abrir, ejecuta `bash scripts/session-start.sh` y léela.
2. Revisa `git status` y `git log --oneline -10`. Si hay cambios sin guardar o sin subir de una sesión anterior, pregúntame antes de tocarlos. Si `ESTADO.md` es más viejo que el último cambio, la sesión anterior no se cerró: reconstruye su diario desde `git log` y `git diff` antes de seguir.
3. Comprueba en GitHub si hay algo nuevo (`git fetch`). Si lo hay, dímelo; si llegó `REGULARIZAR-METODO-ALOIO.md` o una versión nueva del método, sigue el procedimiento de `docs/metodo-aloio/README.md`.
3b. Revisa la tabla de `docs/bitacora/web/LEEME.md`: si hay decisiones de la web con «No» en «¿Pasado a DECISIONES.md?», dímelo y propón pasarlas y aplicar su lista «Para aplicar en VS Code» antes de cualquier otra tarea (CLAUDE.md, sección 6). Si existe `docs/bitacora/web/lo-que-cambia-en-el-plan.md`, úsalo como guía: junta todas esas listas en orden y por destino; marca `[x]` lo que apliques.
4. Corre las pruebas rápidas del proyecto. Si algo falla, empieza por ahí.
4b. Revisa «PROYECTOS EN VIVO» del arranque: si un proyecto dejó algo «Para el cerebro», incorpóralo al documento que corresponda y anótalo en DECISIONES; si hay avisos (archivos bloqueados, ramas sin unir), dímelos.
5. Lee las lecciones activas de `docs/bitacora/ERRORES.md`.
6. Mira dónde vamos: la sección «Lo próximo» del plan maestro (`estudio/plan-sistema-aloio.md`) y, si ya se programa, la pieza y la fase en curso de `docs/PLAN.md` (hoja de ruta). Propónme el objetivo de esta sesión en 1 a 3 líneas, basado en eso y en «Próximos pasos» de `ESTADO.md`, con la forma «vamos por aquí; falta esto», y espera mi confirmación.
6b. **Qué agentes hacen falta (D-0136 (WEB)).** Para el objetivo propuesto, busca en las tablas de tareas de las fichas (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/`) qué agentes hacen esas tareas y mira su estado en `estudio/fichas/estado-de-construccion.md`. Si alguno está «en papel», ponlo en el objetivo como primer paso: «primero se construyen ANBU X y ANBU Y», con la receta fija de D-0136 (WEB), punto 4 (su examen, según `estudio/fichas/examenes/REGLAS.md`, D-0170 (WEB)). No me lo preguntes como decisión: las fichas ya están aprobadas; lo aprueba Kakashi y me avisas. Solo pregúntame si la tarea no está en ninguna ficha, si construirlo pide algo que la ficha no tiene o si SkillSpector da riesgo alto. Si a mitad de la sesión aparece una tarea de un agente en papel, se hace lo mismo antes de esa tarea.
6c. **Modelos de cada trabajo, sin que Gregory lo recuerde (D-0173, D-0174).** Se aplica solo en toda la sesión:
   - **Otro modelo, por omniroute y NVIDIA:** todo examen de un agente lo califica `node scripts/examinador.js` (D-0173), y en la revisión doble de `santa-method` (cambios de seguridad, dinero, llaves o herramientas de agentes) el segundo revisor es de otro modelo. Si el arranque dice «túnel cerrado» y la sesión tiene un examen o una revisión doble, ábrelo en segundo plano tú mismo (`ssh -N -L 127.0.0.1:20128:127.0.0.1:20128 egos-vps`) antes de esa tarea; si falta una clave o no responde, el respaldo es un subagente con un modelo de Claude distinto al del examinado, y se dice en el resultado.
   - **Modelo de Claude por agente:** quien escribe o revisa código (ANBU 1, 4, 5 y 9) y Kakashi, con el modelo de la sesión (Opus); ANBU 15 y Komugi, con Sonnet, una vez aprobado su examen repetido con ese modelo; las búsquedas sueltas por el repositorio (`Explore`), con Haiku. Un agente cambia de modelo solo después de pasar su examen con el modelo nuevo (D-0170 (WEB)).
7. Anota la hora de inicio para el diario.
7b. **Rama de trabajo (D-0159).** Con el objetivo confirmado, crea desde `main` la rama `trabajo/AAAA-MM-DD-HHMM` y trabaja ahí; `main` no se toca hasta el cierre. Si al abrir quedó una rama `trabajo/…` de una sesión que no se cerró, dímelo antes de tocarla: se revisa, se prueba y se une o se descarta con mi «sí».

$ARGUMENTS
