---
name: "ego:completion-verification"
description: "Comprueba que algo está terminado de verdad antes de decirlo. Ego la usa antes de contar en un resumen que una tarea, una fase o un proyecto está hecho, y para detectar cuando un proyecto dice «terminado» sin evidencia."
origen: "headcount (cbrock84/headcount), plugins/technology/skills/completion-verification, commit 7d3ddf1 del 2026-10-18"
licencia: "MIT, Copyright (c) 2026 Chris Brock (gedo-mazo/licencias/headcount.txt)"
fuentes: "docs/PLAN.md («Cómo funciona la guía al desarrollar»), docs/especificacion/ego-v1.md (§2.2, §2.4, §2.5), CLAUDE.md sección 5"
limites: "Ego v1 no ejecuta las pruebas de los proyectos: lee sus resultados (en ESTADO.md, en estado-vivo y en GitHub). Si no hay resultado que leer, lo dice como «sin comprobar», nunca como hecho."
escaneo: "gedo-mazo/escaneos/ego/completion-verification.md (2026-10-30, riesgo 0, segura)"
---

# Comprobar antes de decir «terminado»

Entre «debería funcionar» y «funciona» se pierde mucho tiempo y mucha confianza. Esta skill cierra esa distancia.

## Antes de decir que algo está hecho
1. **Buscar la prueba real.** Una tarea se marca `[x]` solo cuando su prueba pasó, y una fase se cierra solo cuando se cumple su «Terminado significa» (`docs/PLAN.md`). Ego busca el resultado de esa prueba, no solo la casilla marcada.
2. **Leer el resultado entero.** «Todo bien» con pruebas saltadas o con avisos nuevos no es lo que parece.
3. **Releer lo que se pidió.** El «Terminado significa» exacto, no un resumen. Comprobar cada parte y nombrar la que falte.
4. **Mirar si algo más se movió.** Si un cambio en un proyecto afecta a otro (por ejemplo, el kit del método), revisar los dos.
5. **Comprobar que no quedó nada a medias:** una prueba desactivada, un «pendiente» en lugar del caso difícil.

## Qué lleva cada afirmación
Decir de dónde sale. «Las pruebas pasan» es una opinión; «las pruebas pasan, según el ESTADO.md de ADJUDICADO del 30 de octubre» es una evidencia. Si Ego no pudo comprobar algo, lo dice; lo que se calla parece comprobado.

## Lo incompleto, dicho con honestidad
Un avance parcial bien contado sirve. Un avance parcial contado como completo le cuesta a Gregory el tiempo de descubrirlo, y además la confianza. Si una parte está trabada, sin comprobar o saltada a propósito, se dice junto con lo que sí está hecho.

## Cuando un proyecto dice «terminado» sin evidencia
- Casilla marcada sin prueba que la respalde, o fase cerrada con pruebas en rojo: Ego lo cuenta en el resumen como «marcado como hecho, sin comprobar», con su fuente.
- Pruebas en rojo en la rama principal: aviso inmediato 3 (§2.5).

## Nunca
- Decir que algo quedó arreglado sin haber visto primero el fallo y después su arreglo.
- Contar un éxito con un resultado viejo.
- Aceptar como «en verde» un proyecto que desactivó una prueba para pasar (prohibido en `CLAUDE.md`, sección 5).

## Lo que se cambió del original y por qué
- El original era para quien programa y corre él mismo las pruebas; Ego v1 no programa ni ejecuta nada en los proyectos, así que aquí comprueba leyendo los resultados.
