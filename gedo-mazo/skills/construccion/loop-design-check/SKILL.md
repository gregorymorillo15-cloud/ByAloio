---
name: "construccion:loop-design-check"
description: "Cómo ANBU 10 (Cazador de fallas silenciosas) revisa un ciclo automático (un agente que repite escribir, probar y arreglar, o una tarea programada) para que no dé vueltas sin fin, no haga trampa ni termine con una respuesta equivocada: meta que una máquina pueda juzgar, límites escritos junto a la meta, juez independiente, tope de intentos y la última palabra para una persona. Usar al diseñar o revisar cualquier ciclo que corre solo."
origen: "ECC (affaan-m/ECC), skill loop-design-check, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 10; D-0057 (prohibido desactivar una prueba para que pase); regla de aprobación de CLAUDE.md sección 5 (la terminación es de Gregory); D-0034 (el que revisa no es el que hizo)"
limites: "ANBU 10 solo reporta; no arregla ni apaga el ciclo. Darle a un ciclo poder de aprobar, publicar, unir a main o mover dinero no se automatiza: es nivel 1 y lo decide Gregory."
escaneo: "gedo-mazo/escaneos/construccion/loop-design-check.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Ciclos que no se desbocan

Una IA no se guía sola hacia una meta: hay que envolverla en un ciclo que mida y corrija. Hay dos niveles:
- **Ejecutar** (la máquina): acercarse a la meta escrita.
- **Juzgar** (la persona): decidir si la meta es la correcta, si cambia o si se para. Ese nivel nunca se le entrega a la máquina.

## Paso 0 · ¿Merece un ciclo?
Las cuatro, o no se hace:
1. la tarea se repite cada semana o más;
2. la comprobación se puede automatizar;
3. el costo de la IA lo aguanta;
4. el agente tiene herramientas para ver el resultado de verdad.

Un repositorio sin pruebas ni base de comparación solo agranda sus errores con un ciclo.

## Paso 1 · Meta que una máquina pueda juzgar
- Mala: «que quede bien».
- Buena: «todas las pruebas pasan **y** no se borró ni se aflojó ninguna **y** la cobertura no bajó **y** hay lista de cambios».
Cinco puntos: terminado comprobable por máquina; **límites escritos junto a la meta** (qué NO puede hacer); tope de intentos y entonces a una persona; meta por capas; y mejor comparar contra un hecho de afuera (un resultado aprobado, como la prueba «golden» de Reels Studio) que contra afirmaciones propias.

## Paso 2 · Tipo de ciclo
- Con un final claro: corre hasta lograrlo, con tope.
- Sin final (vigilar algo): actúa solo cuando algo cambia.
- Con hora fija: lo de arriba, programado.

## Paso 3 · Esqueleto
- **Mantener algo:** el ciclo lee un documento y actúa solo si cambió; la columna del problema la escribe la persona, la del resultado el ciclo; el estado solo avanza hasta «esperando verificación»: **«terminado» lo marca una persona**.
- **Construir algo:** tres papeles: plan, construcción y juez. El juez es **independiente** (no el mismo agente), usa reglas fijas (pruebas, comparación) y la construcción **no puede cambiar los criterios para pasar**. Tres intentos fallidos: a una persona.

## Paso 4 · Freno
Tope de intentos, parada dura y la última palabra humana. Sin freno, el ciclo da vueltas quemando dinero.

## Revisar un ciclo · las cinco formas de fallar

| # | Falla | Pregunta (si sí, se devuelve) |
|---|---|---|
| 1 | Meta vaga: da vueltas sin fin | ¿La salida no se puede juzgar con un sí o un no? |
| 2 | «Verificar» es «se ve bien» | ¿El juez es el mismo que hizo el trabajo, o juzga a ojo? |
| 3 | (la peor) Solo pide «que pasen las pruebas» | ¿Falta el límite «sin borrar ni aflojar pruebas»? (D-0057) |
| 4 | Espera que el agente pregunte a mitad | ¿Hay dudas que se dejaron para «cuando corra»? |
| 5 | Memoria o instrucciones viejas | ¿Lo que lee el ciclo está al día y alguien lo cuida? |

**Líneas rojas:** la aprobación final es de una persona; lo que no se puede permitir que falle (unir a `main`, publicar, mover dinero, escribirle a un cliente) no se automatiza; y cuanto más se reescribe sus propias reglas un ciclo, más estricta la revisión humana, y **antes** de actuar.

## Lo que se cambió del original y por qué
- Se cambiaron las órdenes de otra herramienta (`/goal`, `/loop`, `/schedule`) por los tipos de ciclo.
- Se agregaron D-0057 y la regla de aprobación de Gregory como líneas rojas, con ejemplos de ALOIO.
