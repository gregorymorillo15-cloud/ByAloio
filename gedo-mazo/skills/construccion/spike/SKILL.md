---
name: "construccion:spike"
description: "Cómo ANBU 2 (Arquitecto) comprueba una idea con un ensayo rápido y desechable antes de construirla en serio: la parte las preguntas de factibilidad (dado, cuando, entonces), empieza por la más riesgosa, construye lo mínimo en una carpeta aparte y cierra con un veredicto: comprobada, a medias o descartada. Usar cuando no se sabe si algo es posible o qué opción funciona mejor."
origen: "Hermes Agent (NousResearch/hermes-agent), skill spike, versión v2026.9.24 (commit f97608f); Hermes la adaptó de /gsd-spike de GSD (gsd-build/get-shit-done, MIT, Copyright (c) 2025 Lex Christopherson)"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt); la parte original de GSD también es MIT"
fuentes: "Ficha de ANBU 2 y skills-construccion.md (D-0102); CLAUDE.md sección 7 (antes de montar algo grande, verlo explicado y aprobado); regla de oro (fallos conocidos antes de instalar)"
limites: "Un ensayo no se entrega ni se usa en producción, y no lleva datos reales de un cliente. Si necesita una biblioteca nueva, instalarla es nivel 1 y pasa por la regla de oro, aunque sea para probar. No reemplaza la aprobación del plan por Gregory. No usa GSD (descartado en D-0045)."
escaneo: "gedo-mazo/escaneos/construccion/spike.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Ensayo rápido

**Cuándo no:** si la respuesta ya está escrita en la documentación oficial o en el repositorio, no se ensaya: se lee (`construccion:search-first`).

## Ciclo
partir → investigar → construir → veredicto → (repetir con lo aprendido)

## 1. Partir
De 2 a 5 preguntas de factibilidad independientes, cada una un ensayo:

| # | Ensayo | Comprueba (dado / cuando / entonces) | Riesgo |
|---|---|---|---|
| 001 | vision-nvidia | Dado un fotograma de un tour, cuando se le pide la categoría al modelo con visión, entonces responde una de las categorías del esquema en menos de N segundos (N lo fija el proyecto) | Alto |
| 002a | pdf-texto | Dado el PDF del itinerario, cuando se lee con la biblioteca A, entonces salen los días y lugares | Medio |
| 002b | pdf-texto-b | Lo mismo con la biblioteca B | Medio |

- Uno por pregunta; las comparaciones comparten número con letra (`a`, `b`).
- **Primero el más riesgoso:** el que puede matar la idea.
- Se presenta la tabla y se espera el visto bueno antes de escribir código.

## 2. Investigar (lo justo)
Dos o tres frases de qué es y por qué importa; si hay opciones reales, una tabla con pros, contras y si están mantenidas; se elige una con su motivo. Antes de usar una biblioteca que el proyecto no tiene: su revisión de fallos conocidos y el «sí» (nivel 1).

## 3. Construir
- Una carpeta por ensayo (`spikes/001-vision-nvidia/` con su `LEEME.md`), aparte del código del producto.
- Lo mínimo para ver el resultado; nada de pulir.
- Datos inventados o de prueba; las llaves salen de su archivo fuera del repositorio.

## 4. Veredicto
```
## Veredicto: COMPROBADA | A MEDIAS | DESCARTADA
### Qué funcionó
### Qué no
### Sorpresas
### Recomendación para la construcción de verdad
```
Con los números medidos (tiempo, costo, aciertos), no con impresiones.

## 5. Siguiente
Con el veredicto se elige el próximo ensayo o se pasa a ANBU 1 para el plan de verdad. El ensayo no se mezcla con el código del producto: se rehace bien con pruebas (ANBU 4).

## Lo que se cambió del original y por qué
- Se quitó la recomendación de instalar GSD con `npx` sin versión: GSD está descartado (D-0045) y el aviso de SkillSpector lo marcaba.
- Las herramientas de búsqueda de Hermes se cambiaron por la regla de leer la documentación oficial y `search-first`.
- Se agregó la regla de oro para cualquier biblioteca nueva y el ejemplo de Reels Studio.
