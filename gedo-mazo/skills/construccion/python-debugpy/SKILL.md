---
name: "construccion:python-debugpy"
description: "Cómo ANBU 12 (Resolvedor de errores) mira por dentro un programa en Python que falla (Ego, el motor de Reels Studio, Pixel Fund): primero lo que no necesita nada interactivo (pytest con variables locales, faulthandler, pdb con órdenes en fila) y, para seguir paso a paso, el depurador de VS Code con Gregory. Usar cuando el mensaje de error no alcanza para ver por qué un valor está mal."
origen: "Hermes Agent (NousResearch/hermes-agent), skill python-debugpy, versión v2026.9.24 (commit f97608f)"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt)"
fuentes: "Documentación oficial de Python (docs.python.org: pdb, breakpoint(), faulthandler) y de pytest (--showlocals, --pdb, -x); construccion:systematic-debugging"
limites: "Nunca cambia ajustes del sistema ni usa permisos de administrador. No instala debugpy ni otra herramienta en un proyecto sin aprobación (nivel 1, regla de oro). No deja breakpoint() ni registros de depuración en el código entregado. No se conecta a un proceso de producción."
escaneo: "gedo-mazo/escaneos/construccion/python-debugpy.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write, Edit"
---

# Mirar por dentro un programa en Python

Un agente no puede escribir en una consola interactiva que espera respuesta. Por eso se empieza por lo que funciona sin interacción.

## 1. Sin interacción (primero esto)
- **La prueba que falla, con detalle:** `uv run pytest ruta::prueba -x -vv --tb=long --showlocals`. Muestra los valores de las variables en cada paso del error.
- **Volcado si se cuelga:** `python -X faulthandler …` (o `faulthandler.dump_traceback_later(segundos)` en una prueba) muestra dónde estaba cada hilo.
- **pdb con órdenes en fila**, sin escribir nada después:
  `python -m pdb -c "break archivo.py:120" -c "continue" -c "p variable" -c "where" -c "quit" programa.py`
  Para el punto exacto, el valor y la pila, y sale.
- **Un registro temporal** con `logging.debug` en el lugar dudoso, que se quita al terminar.

## 2. Paso a paso, con Gregory
Cuando hace falta seguir el programa línea por línea:
- En VS Code, el depurador de Python (la extensión de Python ya trae debugpy): un punto de parada en la línea y «Ejecutar y depurar».
- ANBU 12 le escribe a Gregory los pasos en orden (CLAUDE.md, sección 7: uno a la vez, con lo que debe ver al terminar cada uno) y qué variable mirar.

## 3. Después de un fallo
`uv run pytest --pdb` abre pdb en el lugar del error; solo sirve en una sesión interactiva de Gregory. Para el agente, `--showlocals` da casi lo mismo.

## Errores comunes
- Dejar `breakpoint()` en el código: la app se queda esperando. Se busca antes de entregar (`grep -rn "breakpoint()"`).
- Depurar la versión equivocada: comprobar con `uv run python -c "import modulo; print(modulo.__file__)"` qué archivo se está usando.
- Procesos hijos (el motor que lanza la app): el error aparece en el registro del hijo, no en el del padre.

## Lista
- [ ] Se intentó primero sin interacción.
- [ ] La causa está probada (ver `construccion:systematic-debugging`).
- [ ] No quedó `breakpoint()` ni registro de depuración.

## Lo que se cambió del original y por qué
- Se quitó el cambio de `ptrace_scope` con `sudo` (el aviso alto de SkillSpector): permisos de administrador y ajustes del sistema no se tocan.
- Se quitó el cliente de depuración remota escrito a mano y todo lo propio de Hermes.
- Se agregó el camino sin interacción para el agente y el paso a paso con Gregory en VS Code.
