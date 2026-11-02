# Kit del método ALOIO

**Versión del kit: v4 (2026-11-02, rama de trabajo por sesión, D-0159; v3 del 2026-11-02; v2 del 2026-10-30; v1 del 2026-10-27)**, anotada en `KIT-VERSION`. Qué trae cada versión: `regularizar/v2.md`, `regularizar/v3.md` y `regularizar/v4.md`. Se copian a cada proyecto nuevo, además de lo de siempre, `AGENTS.md`, `GEMINI.md` y `cumplimiento-iso.md` (a `docs/`), que se pone al día al cerrar cada fase. El método completo está en `estudio/metodologia.md` del cerebro (D-0038); en cada proyecto, su copia es `docs/metodo-aloio/METODO.md`.

Este kit es lo que se copia a cada repositorio para que trabaje con el método ALOIO. Lo aplica **el agente de cada proyecto, en la PC de Gregory**, cuando Gregory le dice «trae lo nuevo de GitHub». Desde la nube solo se suben archivos nuevos que no chocan con su trabajo.

## Qué hay
| Carpeta o archivo | Se copia en el proyecto como | Para qué |
| --- | --- | --- |
| `plantillas/bitacora/` | `docs/bitacora/` | Estado, decisiones, errores, historia y plantilla de diario |
| `plantillas/PLAN.md` | `docs/PLAN.md` | Fases con «Terminado significa» |
| `plantillas/claude/commands/` | `.claude/commands/` | `/iniciar-sesion` y `/cerrar-sesion` |
| `plantillas/claude/settings-gancho.json` | se **une** a `.claude/settings.json` (sin borrar lo que tenga) | Arranque automático, barra con el porcentaje de contexto y aviso al 50 % (D-0153 (WEB)) |
| `plantillas/scripts/session-start.sh` | `scripts/session-start.sh` | Lo que se carga al abrir Claude Code |
| `plantillas/scripts/contexto.js` y `contexto.test.js` | `scripts/contexto.js` y `scripts/contexto.test.js` | Mide cuánto de la ventana de contexto está lleno y, desde el 50 %, hace que el agente recomiende cerrar la sesión (D-0153 (WEB)); necesita Node |
| `plantillas/seccion-claude.md` | se agrega al final del `CLAUDE.md` del proyecto | Reglas del método |
| `regularizar/<proyecto>.md` | `REGULARIZAR-METODO-ALOIO.md` en la raíz del proyecto | Instrucciones a la medida de ese proyecto |

## Procedimiento al traer lo nuevo de GitHub
1. **Revisar antes de traer.** Si hay cambios sin guardar o sin subir, parar y preguntar a Gregory (subirlos primero o apartarlos). Nunca pisarlos.
2. **Traer** (`git pull`). Si algo choca, explicarlo en llano y esperar su decisión.
3. **Buscar actualización del método.** Si existe `REGULARIZAR-METODO-ALOIO.md`, o si `docs/metodo-aloio/VERSION` (versión **aplicada** en el proyecto) no existe o es menor que `docs/metodo-aloio/KIT-VERSION` (versión del kit que llegó), seguir. Si no, decir en una línea qué bajó y seguir con el inicio de sesión.
4. **Mostrar el plan antes de tocar nada:** archivos que crea, qué mueve y dónde queda lo viejo, qué reglas del `CLAUDE.md` ajusta, qué nombres cambian. Esperar el «sí».
5. **Aplicar sin borrar historia:** bitácora, plan, arranque y comandos, sección del método en `CLAUDE.md`, `historia.md`. Lo viejo queda como archivo histórico con un enlace desde lo nuevo. Registrar en `DECISIONES.md` «método ALOIO vN aplicado».
6. **Comprobar:** correr las pruebas del proyecto; simular un arranque (`bash scripts/session-start.sh`) y confirmar que carga el estado. Nunca desactivar una prueba.
7. **Cerrar:** guardar y subir a GitHub; borrar `REGULARIZAR-METODO-ALOIO.md`; escribir la versión aplicada en `docs/metodo-aloio/VERSION`; resumen de 3 a 5 líneas para Gregory.

## Archivo de construcción (D-0039), dentro de la regularización
- **Conversaciones guardadas en la PC:** Claude Code las guarda en la carpeta `.claude/projects/` del usuario. Primero comprobar `cleanupPeriodDays` en `.claude/settings.json` del usuario y, con permiso de Gregory, subirlo a 3650 para que no se borren.
- **`historia.md`:** leer las conversaciones de ese proyecto y su historial de cambios y escribir cómo se construyó, fase por fase.
- **Copia completa:** al repositorio privado `aloio-historial` (una carpeta por proyecto), **con claves, contraseñas, tokens y direcciones de servidores borrados antes de subir**. Mostrar a Gregory qué se borró. Si el repositorio no existe, pedirle permiso para crearlo como privado. Nunca subir conversaciones a los repositorios de los proyectos.

## Cómo se mejora el método
1. Se cambia el método en el cerebro (`estudio/metodologia.md` y este kit) y se sube la versión (v2, v3…).
2. Se anota el cambio en `docs/bitacora/DECISIONES.md` del cerebro.
3. Se deja un `REGULARIZAR-METODO-ALOIO.md` nuevo en cada proyecto con solo lo que cambia.
4. La próxima vez que Gregory diga «trae lo nuevo de GitHub» en un proyecto, su agente lo aplica con el procedimiento de arriba.
