---
description: Inicia una sesión de trabajo con el método ALOIO
---
Sigue el inicio de sesión del método ALOIO, paso a paso. Todo lo que me digas, en español llano.

1. Si la memoria no se cargó al abrir, ejecuta `bash scripts/session-start.sh` y léela.
2. Revisa `git status` y `git log --oneline -10`. Si hay cambios sin guardar o sin subir de una sesión anterior, pregúntame antes de tocarlos. Si `ESTADO.md` es más viejo que el último cambio, la sesión anterior no se cerró: reconstruye su diario desde `git log` y `git diff` antes de seguir. **Si en la sesión anterior se alternó con otra herramienta (por ejemplo, Gemini)**, mira también qué cambió en `docs/bitacora/` desde el último cierre tuyo: la otra herramienta puede haber dado la sesión por cerrada o anotado decisiones y cifras que después cambiaron; dímelo antes de seguir (lección de Reels Studio, D-0178 del cerebro).
3. Comprueba en GitHub si hay algo nuevo (`git fetch`). Si lo hay, dímelo; si llegó `REGULARIZAR-METODO-ALOIO.md` o una versión nueva del método, sigue el procedimiento de `docs/metodo-aloio/README.md`.
4. Corre las pruebas rápidas del proyecto. Si algo falla, empieza por ahí.
5. Lee las lecciones activas de `docs/bitacora/ERRORES.md`.
6. Propónme el objetivo de esta sesión en 1 a 3 líneas, basado en «Próximos pasos» de `ESTADO.md`, y espera mi confirmación.
6b. **Qué agentes hacen falta (D-0136 (WEB) del cerebro).** **Primero trae el cerebro al día** con `bash scripts/cerebro.sh leer`: la copia del cerebro en la PC puede estar vieja y proponerías construir agentes que ya existen (E-0022 de Reels Studio, D-0178 del cerebro). Después, para el objetivo propuesto, mira en esa copia del cerebro qué agentes hacen esas tareas, según las fichas de `gedo-mazo/agentes/empresa/aprobado-2026-10-30/`, y su estado en `estudio/fichas/estado-de-construccion.md`. Si alguno está «en papel», ponlo en el objetivo como primer paso, con la receta fija de D-0136 (WEB), punto 4 (su examen, según `estudio/fichas/examenes/REGLAS.md`, D-0170 (WEB)). No me lo preguntes como decisión; solo pregúntame si la tarea no está en ninguna ficha, si construirlo pide algo que la ficha no tiene o si SkillSpector da riesgo alto.
7. Anota la hora de inicio para el diario.
7b. **Rama de trabajo (D-0159 del cerebro).** Con el objetivo confirmado, crea desde `main` la rama `trabajo/AAAA-MM-DD-HHMM` y trabaja ahí; `main` no se toca hasta el cierre. Si al abrir quedó una rama `trabajo/…` de una sesión que no se cerró, dímelo antes de tocarla: se revisa, se prueba y se une o se descarta con mi «sí».

$ARGUMENTS
