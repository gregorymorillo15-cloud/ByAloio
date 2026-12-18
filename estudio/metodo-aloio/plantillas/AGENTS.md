# Instrucciones para agentes de IA (Codex, Cursor, Gemini CLI y otros)

Este repositorio es de ALOIO STUDIOS. **Las instrucciones completas están en `CLAUDE.md`, en esta misma carpeta: léelo entero antes de hacer nada y síguelo como si estuviera escrito para ti.** Aunque se llame `CLAUDE.md`, vale para cualquier herramienta. Este archivo existe solo para que otras herramientas lo encuentren: no copies aquí el contenido de `CLAUDE.md`, porque dos copias terminan diciendo cosas distintas.

Lo esencial, por si acaso:
- **Idioma:** Gregory no habla inglés. Todo lo que le escribas va en español llano, sin jerga; no lee JSON.
- **Al empezar y al cerrar:** los comandos con «/» (`/iniciar-sesion`, `/cerrar-sesion`) son de Claude Code. Si tu herramienta no los tiene, lee `.claude/commands/iniciar-sesion.md` y `.claude/commands/cerrar-sesion.md` y haz sus pasos a mano.
- **Memoria:** vive en `docs/bitacora/` (`ESTADO.md`, `DECISIONES.md`, `ERRORES.md`, `sesiones/`). No guardes memoria en otro sitio.
- **Seguridad:** nunca escribas claves, contraseñas ni direcciones de servidores en el repositorio. Antes de instalar algo, revisa sus fallos conocidos y explícaselo a Gregory en llano. Nunca desactives una prueba para que pase.
- **Aprobación:** no despliegues, borres ni toques producción sin la confirmación de Gregory. Nada sale en su nombre sin que lo apruebe.
- **Quién trabajó:** anota en el diario de la sesión qué herramienta hizo el trabajo (por ejemplo, «Codex» o «Gemini CLI»), para que el cerebro de ALOIO sepa quién hizo qué.
- **Rama propia y mismo cierre (D-0192 del cerebro):** si no eres Claude Code, trabaja siempre en una rama `gemini/AAAA-MM-DD-HHMM` (aunque seas otra herramienta), nunca en `main` ni en una rama `trabajo/…`. Al terminar, haz a mano los pasos de `.claude/commands/cerrar-sesion.md`, con el diario en la misma plantilla y la línea «Herramienta». No marques tareas como hechas ni unas ramas: eso lo hace Claude después de revisar con sus revisores.
