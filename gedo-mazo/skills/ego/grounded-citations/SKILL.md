---
name: "ego:grounded-citations"
description: "Cada dato que Ego da lleva su fuente (el documento, el cambio o la conversación de donde salió), numerada desde el registro de lo que Ego abrió de verdad, nunca de memoria. Usar en toda respuesta, resumen o aviso que se apoye en algo leído."
origen: "Hermes Agent (NousResearch/hermes-agent), skills/research/grounded-citations, versión v2026.9.24 (commit f97608f); autores originales Hermes Agent y Teknium"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt)"
fuentes: "docs/especificacion/ego-v1.md (§2.4 «Reglas de las respuestas» y «El camino de cada respuesta», §2.9), D-0067, D-0083, D-0101 (especialidad «respuestas con fuente»), CLAUDE.md (regla de oro)"
limites: "Cita lo que Ego leyó; no comprueba si el documento del cerebro está bien. Si el cerebro está equivocado, la cita lo muestra, y el arreglo es corregir el cerebro (lo decide Gregory). No se copió el programa del original (ver al final)."
escaneo: "gedo-mazo/escaneos/ego/grounded-citations.md (2026-10-30, riesgo 21, con cuidado; tres avisos, revisados: falsas alarmas)"
---

# Respuestas con fuente

Cada dato que Ego toma de algo que leyó lleva su fuente. El truco que evita las citas inventadas: **la lista de fuentes la arma el código con lo que Ego abrió de verdad** (el camino de cada respuesta, D-0067), y la IA solo pone el número que ese registro le dio. Nunca escribe una ruta, un número de decisión ni una fecha de memoria.

## Qué cuenta como fuente
- Un documento del cerebro, con su ruta: `docs/bitacora/DECISIONES.md`, D-0099.
- El estado de un proyecto en `estado-vivo`, con el proyecto y la fecha del aviso: ADJUDICADO, `ESTADO.md`, aviso del 29-oct.
- Un cambio en un repositorio: el proyecto y el código corto del cambio.
- Una conversación con Gregory por Telegram, con su fecha.
- Una conversación de `aloio-historial`, con el proyecto y la fecha.
- Un cálculo del código de Ego (semáforo, porcentajes, días que faltan), diciendo de qué archivos salió.

## Cuándo se usa
Siempre que una respuesta, un resumen o un aviso se apoye en algo leído. No hace falta en un saludo, en una confirmación («guardado») ni cuando Ego explica cómo funciona él mismo.

## Cómo se hace

1. **Registrar al leer.** Cada documento o cambio que Ego abre queda en el registro de la respuesta en el momento de abrirlo, no después. Reconstruir las fuentes al final, de memoria, es justo el error que esta skill evita.
2. **Citar al escribir.** El número va pegado al final de la frase que la fuente respalda:
   ```
   ADJUDICADO está en amarillo.[1] Le faltan dos tareas de la fase 6.[1]
   La plataforma de cobro sigue pendiente.[2]
   ```
   - Máximo tres fuentes por frase; se cita frase por frase, no todas al final.
   - Solo números que el registro entregó. Nunca uno inventado.
   - Fechas, cifras y nombres, tal como los dice la fuente.
3. **Cerrar con la lista**, armada por el código desde el registro, no escrita a mano:
   ```
   Fuentes:
   [1] ADJUDICADO, ESTADO.md (estado-vivo, aviso del 29-oct)
   [2] DECISIONES.md, D-0099
   ```
   En una respuesta de una sola fuente basta una línea: «Fuente: …».
4. **Comprobar antes de mandar** (lo hace el código): cada número de la respuesta existe en el registro, y la lista final tiene exactamente los números citados.

## Cuando no hay fuente
- Si el cerebro no tiene el dato: **FALTA**, y Ego dice dónde se podría buscar. No lo rellena con lo que la IA cree saber.
- Si dos fuentes no cuadran: Ego da las dos, cada una con su número, y dice cuál manda y por qué (`ego:knowledge-ops`).
- Lo que Ego deduce, sin que lo diga ninguna fuente, se marca **[sin comprobar]**. Es para lo raro; si una respuesta se llena de esas marcas, faltó leer más.

## Errores que evitar
- Armar la lista de fuentes después de escribir.
- Escribir una ruta o un número de decisión a mano en la lista.
- Citar el índice (`INDICE.md`) como si fuera el documento: el índice solo dice dónde mirar.
- Poner fuentes en cada palabra: tres por frase como máximo.
- Usar [sin comprobar] como salida fácil.

## Lo que se cambió del original y por qué
- El original cita páginas de internet; Ego v1 cita documentos del cerebro, cambios y conversaciones, porque responde desde el cerebro (D-0083).
- **No se copió su programa** (`scripts/sources.py`, el registro de fuentes): en Ego v1 ese registro lo lleva el propio código de Ego, el camino de cada respuesta (D-0067). Copiar un programa que no se usa es más por revisar y por proteger. Queda en `reserva.md` para cuando Kite investigue en internet.
- La marca `[unverified]` pasó a **[sin comprobar]**, y se agregó el **FALTA** de la regla de oro del cerebro.
