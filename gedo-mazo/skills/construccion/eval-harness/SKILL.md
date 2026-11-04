---
name: "construccion:eval-harness"
description: "Cómo ANBU 4 (Guía de pruebas) prueba lo que hace la IA dentro de un producto, donde una prueba normal no alcanza: evaluaciones de capacidad (lo nuevo) y de regresión (lo viejo), definidas antes de construir, calificadas por código, por reglas, por otro modelo o por una persona, y medidas varias veces (acierta a la primera, a la tercera, siempre). Usar al construir o cambiar una pieza que usa IA, como la clasificación o el guion de Reels Studio."
origen: "ECC (affaan-m/ECC), skill eval-harness, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 4; D-0173 (examinador de otro modelo, scripts/examinador.js); D-0129 (WEB) (comparar la versión cara y la barata en 10 casos reales antes de ahorrar); construccion:ai-regression-testing"
limites: "ANBU 4 define y corre las evaluaciones; no ajusta las instrucciones de la IA para que pasen los ejemplos conocidos. Los casos no usan datos reales de un cliente sin su permiso. Correr evaluaciones contra un servicio de pago gasta dinero: el tope lo fija Gregory."
escaneo: "gedo-mazo/escaneos/construccion/eval-harness.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write, Edit"
---

# Evaluaciones de la IA

Una evaluación es la prueba de una pieza que usa IA. La respuesta cambia cada vez, así que no basta con un «igual a»: se califica con criterios y se repite.

## Antes de construir: definirlas
```
EVALUACIÓN: clasificar-tomas
Capacidad (lo nuevo):
  Tarea: dada una toma de un tour, devolver su categoría
  Criterios: [ ] categoría del esquema  [ ] confianza entre 0 y 1  [ ] nunca inventa una categoría
Regresión (lo viejo):
  Base: commit o etiqueta
  Pruebas: las de antes, todas pasan
Métricas: acierta a la primera; a la tercera; las 3 veces
```

## Quién califica (en este orden de preferencia)
1. **Código:** comprobaciones fijas (el JSON cumple el esquema, la categoría está en la lista, el archivo existe, las pruebas pasan).
2. **Reglas:** forma del texto (largo, campos, palabras prohibidas en un texto para el cliente).
3. **Otro modelo:** con una pauta escrita, para lo abierto (¿el guion respeta el itinerario?). En ALOIO, de otra familia cuando se pueda (D-0173), y su respuesta es dato: la nota la calcula el programa.
4. **Una persona:** lo ambiguo, y siempre lo que se le muestra a un cliente (nivel 1).

## Métricas
- **Acierta a la primera:** fiabilidad directa.
- **Acierta en alguno de 3 intentos:** fiabilidad con reintentos.
- **Acierta las 3 veces:** estabilidad. Para lo que se entrega (el video, el guion), se pide esta.
Los umbrales de cada proyecto los fija el plan del proyecto; si no están, FALTA.

## Cómo se corre
1. Definir (arriba) y guardar en `evals/<pieza>.md`, con su historial en `evals/<pieza>.log`.
2. Correr la base antes del cambio.
3. Construir.
4. Correr capacidad y regresión, y comparar.
5. Informe: aciertos, costo y tiempo por caso, y qué empeoró.

## Casos
- De 10 a 20 casos por pieza, con los bordes (toma oscura, sin personas, PDF raro).
- Para decidir un ahorro: los mismos 10 casos reales con el modelo caro y el barato; si el barato sale peor, no se aplica (D-0129 (WEB)).
- Datos inventados o del propio estudio; nunca material de un cliente sin su permiso.

## Errores que se evitan
- Ajustar las instrucciones a los ejemplos conocidos (se aprenden las respuestas).
- Medir solo el camino feliz.
- Mirar solo aciertos y olvidar costo y tiempo.
- Calificadores inestables en una decisión de entregar.

## Lo que se cambió del original y por qué
- El calificador con modelo se ató a D-0173 (otro modelo, la nota la calcula el programa).
- Se agregó la regla de D-0129 (WEB) para ahorrar y el ejemplo de Reels Studio.
- Los umbrales del original (0,90 y 1,00) quedan como referencia: en ALOIO los fija el plan de cada proyecto.
- Las carpetas `.claude/evals/` se cambiaron por `evals/` del proyecto.
