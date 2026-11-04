---
name: "construccion:agentic-engineering"
description: "Cómo ANBU 2 (Arquitecto) organiza el trabajo cuando los agentes de IA programan y las personas controlan la calidad: criterio de terminado antes de empezar, tareas chicas que se comprueban solas, el modelo según la tarea (D-0174), evaluaciones antes y después, y el costo de cada tarea anotado. Usar al planear una pieza que construirán agentes o una pieza que use IA dentro del producto."
origen: "ECC (affaan-m/ECC), skill agentic-engineering, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "D-0173 y D-0174 (otro modelo para examinar y revisar; modelo de Claude según el trabajo de cada agente), D-0129 (WEB) (la calidad manda; el ahorro solo donde no la arriesga), D-0034 (los jefes revisan desde cero), ficha de ANBU 2"
limites: "ANBU 2 propone cómo repartir y qué modelo conviene; el modelo de cada agente lo fija D-0174 y solo cambia después de que el agente pase su examen con el modelo nuevo (D-0170 (WEB)). No baja de modelo en lo que D-0129 (WEB) protege (lo que se vende, seguridad, legal, revisión de jefes)."
escaneo: "gedo-mazo/escaneos/construccion/agentic-engineering.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Trabajar con agentes que programan

## Principios
1. **Terminado se define antes de empezar** («Terminado significa» de ANBU 1, cada punto atado a una prueba).
2. **Tareas del tamaño de un agente:** unos 15 minutos de trabajo, que se comprueban solas, con un solo riesgo principal y una condición de terminado clara.
3. **El modelo según la tarea (D-0174):** quien escribe o revisa código, con el modelo de la sesión (Opus); documentar y memoria, con Sonnet tras su examen; búsquedas sueltas, con Haiku. Se sube de modelo solo cuando el menor falla por falta de razonamiento, y se dice.
4. **Medir con evaluaciones:** antes de cambiar, se corre la prueba de lo que debe lograr y la de que nada se rompió; después, se comparan.

## Ciclo con evaluación primero
1. Escribir la evaluación de capacidad (¿hace lo nuevo?) y la de regresión (¿sigue haciendo lo viejo?). Ver `construccion:eval-harness`.
2. Correrlas antes del cambio y anotar cómo falla.
3. Hacer el cambio.
4. Volver a correrlas y comparar.

## Sesiones
- Tareas muy unidas, en la misma sesión.
- Después de cerrar una fase, sesión nueva (y rama nueva, D-0159).
- Compactar la conversación al cerrar un hito, no a mitad de buscar un error.

## Qué revisar en código hecho por IA
Primero lo que la IA suele fallar: casos borde y supuestos ocultos, manejo de errores, seguridad y permisos, piezas acopladas sin decirlo y riesgo al salir. El estilo lo revisan las herramientas (ruff, el `typecheck`), no las personas.

## IA dentro del producto
Si la pieza usa IA (como la clasificación de tomas de Reels Studio):
- La salida de la IA se valida con un esquema antes de usarla; si no cumple, se reintenta una vez y si no, se avisa con un error claro, nunca se inventa.
- Cada llamada anota modelo, tokens, reintentos, tiempo y si sirvió.
- El costo y los topes se piensan con `ego:cost-aware-llm-pipeline` (leerla como referencia; los números de cada producto salen de su proyecto, no de Ego) y `construccion:prompt-caching-strategy`.

## Costo por tarea
Anotar por tarea: modelo, tokens aproximados, reintentos, tiempo y si salió bien. Sirve para la revisión mensual del ahorro (D-0129 (WEB)).

## Lo que se cambió del original y por qué
- El reparto de modelos del original (Haiku, Sonnet, Opus por tipo de tarea) se cambió por el que decidió Gregory en D-0174.
- Se agregó la parte de IA dentro del producto y la regla de no inventar si la IA falla.
