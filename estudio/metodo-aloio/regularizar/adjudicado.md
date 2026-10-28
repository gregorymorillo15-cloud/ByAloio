# Regularizar ADJUDICADO con el método ALOIO v1

Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. **Antes de tocar nada**, lee el procedimiento general en `docs/metodo-aloio/README.md` (pasos 1 a 7) y sigue estas instrucciones particulares. Todo lo que le digas a Gregory, en español llano. Es el proyecto más grande: **puedes hacerlo en dos sesiones** si Gregory lo prefiere (primera: bitácora, plan y arranque; segunda: historia y nombre de Ego Adjudicado).

## Cómo está hoy (revisado desde la nube el 2026-10-27)
- Producto propio. 907 cambios desde el 2026-09-23; el último, el 2026-10-21.
- `PROYECTO.md` (más de 1,500 líneas) junta todo: instrucciones al agente (puntos 1 a 11, con la rutina de inicio y cierre en los puntos 10 y 11), especificación, tareas por fase con casillas, «Estado del Proyecto», §15 Skills y protocolo de errores y §16 Histórico de sesiones (19 sesiones; faltan las del 4 al 12 de octubre).
- Errores en `VITACORA_ERRORES.md`. Notas de sesiones locales en `docs/memoria-claude/` (60 archivos, índice `MEMORY.md`). Diseños y planes en `docs/superpowers/specs/` y `docs/superpowers/plans/`.
- Tiene GSD instalado (comandos `gsd-*`, ganchos `gsd-*`, `gsd-core` y archivos `.gsd-*` en `.claude/`). **Gregory decidió quitarlo** (D-0045 del cerebro): no se usaba (no hay carpeta `.planning/`) y duplica el método ALOIO.
- El agente de IA de la app se llama hoy **EGO** (veredicto de pliegos, reglas de EGO). Pasa a llamarse **Ego Adjudicado** (D-0035 del cerebro).

## Qué hacer
1. **Plan para Gregory:** qué se crea, qué se mueve, qué queda igual y qué se quita de GSD. Espera su «sí».
1b. **Quitar GSD:** borra sus comandos, ganchos y archivos de `.claude/` y su registro en `.claude/settings.json` (si lo hay), sin tocar las demás skills ni los permisos. Antes, comprueba que nada del proyecto dependa de él. Anótalo en `DECISIONES.md` («GSD se probó y se quitó; no se usaba»).
2. **`PROYECTO.md` se queda** como especificación y fuente de las tareas. No se borra ni se parte. Solo:
   - los puntos 10 y 11 (rutina de inicio y cierre) se reemplazan por: «Inicio y cierre: comandos `/iniciar-sesion` y `/cerrar-sesion` del método ALOIO (ver `CLAUDE.md`)»;
   - al inicio de §16 se agrega: «Desde el AAAA-MM-DD las sesiones se registran en `docs/bitacora/sesiones/`. Este histórico queda como archivo».
3. **Plan:** `docs/PLAN.md` con las fases de `PROYECTO.md` (nombre, % hecho, «Terminado significa» sacado de cada fase) y un enlace a la sección correspondiente. Las casillas finas siguen en `PROYECTO.md`; `PLAN.md` es la vista por fases que lee Ego.
4. **Estado:** `docs/bitacora/ESTADO.md` (plantilla del kit) desde «Estado del Proyecto», la última sesión de §16 y `auditoria-seguridad/CONTINUAR.md`.
5. **Errores:** `docs/bitacora/ERRORES.md` con las lecciones activas y los abiertos de `VITACORA_ERRORES.md`; el archivo viejo queda como historial con un enlace. Actualiza la regla del punto 10 que manda leer `VITACORA_ERRORES.md` para que mande leer `ERRORES.md`.
6. **Decisiones:** `docs/bitacora/DECISIONES.md` con D-0001 «método ALOIO v1 aplicado» y un índice de las decisiones de «Decisiones tomadas por el agente» de `PROYECTO.md` (enlazadas, no copiadas enteras).
7. **Memoria vieja:** `docs/memoria-claude/` se conserva como archivo; `ESTADO.md` lo enlaza. Las memorias nuevas van a la bitácora.
8. **Arranque y comandos:** copia `scripts/session-start.sh`, los dos comandos y une el gancho a `.claude/settings.json` **sin borrar sus permisos**.
9. **Ego Adjudicado:** cambia el nombre visible «EGO» por «Ego Adjudicado» en los textos de la app y en la documentación. **No** cambies nombres internos de código, tablas, claves de configuración ni datos guardados si eso puede romper algo: muéstrale a Gregory la lista antes. Las pruebas deben seguir pasando.
10. **Historia:** `docs/bitacora/historia.md` desde la etapa cero (chat de claude.ai del 17 al 19 de septiembre), §16, `docs/memoria-claude/`, las conversaciones guardadas de Claude Code y el historial de git. Rellena el hueco del 4 al 12 de octubre si las conversaciones existen. Sigue «Archivo de construcción» del README.
11. **Comprobar:** `npm run typecheck`, `npm run lint` y las pruebas; el control de datos de servidor (`scripts/revisar-datos-servidor.mjs`) debe seguir pasando; simula el arranque.
12. **Cerrar:** guarda, sube a GitHub, borra este archivo, escribe `v1` en `docs/metodo-aloio/VERSION` y dale el resumen a Gregory.

## Cuidados
- Nunca escribas direcciones de servidores, usuarios root, puertos ni nombres de llaves (regla del proyecto). En la copia de conversaciones a `aloio-historial` bórralos también, junto con contraseñas y claves.
- No despliegues nada: la regularización no toca producción.
