---
name: "estudio-y-metodo:context-and-decisions"
description: "Cómo Komugi lleva el glosario de ALOIO: qué significa cada término propio («cliente pagado», «usuario» de ADJUDICADO, «arreglo» frente a «cambio nuevo») para que ningún agente lo entienda distinto, sin mezclarlo con las decisiones. Usar cuando un término se explica una y otra vez, cuando una palabra tiene dos sentidos o cuando una confusión de palabras causó un error."
origen: "ECC (affaan-m/ECC), skill context-and-decisions, commit 159e3899 del 2026-10-16 (no está en la v2.2.3)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "ficha de Komugi y su skill sumada (gedo-mazo/agentes/empresa/aprobado-2026-10-30/skills-demas-agentes.md), docs/bitacora/DECISIONES.md, CLAUDE.md (regla de oro: sin datos inventados)"
limites: "Solo el significado de las palabras. Las decisiones siguen en docs/bitacora/DECISIONES.md y el estado en ESTADO.md. Un término sin respaldo se marca «por confirmar» y lo confirma Gregory; Komugi no lo inventa ni cambia el glosario sin aprobación."
escaneo: "gedo-mazo/escaneos/estudio-y-metodo/context-and-decisions.md (2026-11-02)"
allowed-tools: "Read, Grep, Glob"
---

# El glosario de ALOIO y su frontera con las decisiones

Separar «qué significa esta palabra en ALOIO» de «por qué se eligió esta opción». No se crea un glosario vacío: solo cuando hay términos que lo piden.

## Qué va en el glosario
Cuando un término se explica una y otra vez, tiene dos sentidos o una confusión de palabras causó un error, primero se busca si ya existe un documento que lo defina (con `INDICE.md`). Solo si no existe, se propone el glosario del cerebro con la plantilla de abajo.

Se anota solo:
- el término y su definición exacta, y en qué se diferencia de los parecidos;
- cómo se relacionan los términos principales;
- las confusiones ya resueltas y el sentido que se eligió;
- lo que sigue sin confirmar y quién lo confirma (casi siempre Gregory).

**No va:** cómo está construido algo, el estado de hoy, fechas o tareas, el porqué de una decisión ni la historia. Eso vive en el código, en `ESTADO.md`, en `docs/PLAN.md`, en `DECISIONES.md` y en `historia.md`. Cada término debe poder rastrearse a una decisión, un documento o un contrato. Lo no confirmado se marca **por confirmar**; no se adivina.

## Decisiones: se usa lo que ya existe
Este glosario no abre un segundo registro de decisiones. Cuando aparece algo difícil de deshacer, con opciones reales:
1. Se lleva por el camino de siempre: opciones, pros, contras y recomendación; Gregory elige y queda en `docs/bitacora/DECISIONES.md` (CLAUDE.md, sección 6).
2. El glosario enlaza a la decisión (`D-XXXX`) en vez de copiarla.
3. Si una decisión reemplaza a otra, la vieja queda marcada como historia, no borrada.

Los detalles fáciles de cambiar y las pruebas cortas no necesitan decisión.

## Cómo se hace
1. Buscar si el término ya está definido en algún documento; si está, se enlaza.
2. Escribir la definición con su respaldo (decisión, documento o contrato).
3. Si al definirlo aparece una decisión pendiente, se le lleva a Gregory con sus opciones; no se decide en el glosario.
4. Proponer el cambio; entra con la aprobación de Gregory (nivel 1).

## Ejemplos de ALOIO
- **«Cliente pagado»** para la meta del 25-nov-2026: definirlo una vez (¿cuenta el diagnóstico de 50 USD solo, o hace falta un proyecto contratado?) y enlazar su respaldo; si el cerebro no lo dice, queda **por confirmar** con Gregory.
- **«Aprobada»:** decir siempre quién aprueba qué (los revisores aprueban tareas; Gregory aprueba planes, decisiones y la prueba real), como pidió Gregory el 2026-10-30.
- **«Arreglo» frente a «cambio nuevo»:** si una confusión entre los dos hizo cobrar o planear mal, se define y se enlaza la decisión que lo fija.

## Plantilla

```markdown
# Glosario de ALOIO

> Solo el significado de las palabras. Sin estado, fechas ni decisiones.

## Términos

| Término | Qué significa en ALOIO (y en qué se diferencia) | Respaldo |
|---|---|---|
| … | … | D-XXXX, documento o contrato |

## Cómo se relacionan
- … y …: (uno a muchos, paso de un estado a otro, uno dentro de otro).

## Confusiones resueltas
- «…» ahora significa siempre «…»; ya no se dice «…».

## Por confirmar
- «…»: lo confirma Gregory; mientras tanto, ningún agente lo usa como dato.
```

## Lo que no se hace
- Copiar tareas, fechas, estado o detalles de construcción en el glosario.
- Crear el glosario vacío «para completar».
- Tratar como cierto un sentido no confirmado, o copiar el texto de una decisión en vez de enlazarla.
