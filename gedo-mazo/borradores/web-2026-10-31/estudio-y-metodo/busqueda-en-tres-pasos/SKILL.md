---
name: "estudio-y-metodo:busqueda-en-tres-pasos"
description: "Cómo busca un agente en su memoria, en conversaciones pasadas o en el cerebro sin cargar todo: lista corta, contexto alrededor y detalle solo de lo elegido. Usar siempre que haya que recordar algo de antes: un cliente que vuelve, un error que ya pasó, qué se prometió."
origen: "Idea propia de ALOIO tomada de Claude-Mem (thedotmack/claude-mem v15.7.0, flujo search, timeline, get_observations; D-0150 (WEB) idea 1). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Idea de Claude-Mem (Apache 2.0, núcleo abierto), solo citada."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-claude-mem.md; D-0081 (búsqueda en conversaciones de Ego); D-0083 (responder desde el cerebro con INDICE.md)"
limites: "El ahorro de unas diez veces lo dice el autor de Claude-Mem; en ALOIO se mide con el registro de gasto de Ego, no se da por hecho. Si los tres pasos no encuentran nada, el agente dice que no lo encontró; no rellena."
escaneo: "pendiente"
---

# Búsqueda en tres pasos

## Los pasos
1. **Lista corta.** Buscar con pocas palabras y pedir solo un renglón por resultado: número, tipo, fecha y una frase. Nada de textos completos.
2. **Contexto.** De los resultados que parecen servir, mirar qué pasaba antes y después (el mismo día, el mismo cliente, la misma conversación).
3. **Detalle.** Abrir completos solo los recuerdos elegidos, todos en un solo pedido.

## Ejemplo
Gregory pregunta por Telegram: «¿qué le prometimos a Best Vacations sobre el filtro de WhatsApp?».
1. Ego busca «Best Vacations filtro WhatsApp» y ve 6 renglones.
2. Mira el contexto de los 2 que hablan de una promesa.
3. Abre esos 2 y responde citando sus números.

## Reglas
- Empezar siempre por el mapa (`INDICE.md` en el cerebro, `MEMORIA.md` en la memoria del agente) antes de abrir nada (D-0083).
- Citar los números de lo que se usó en la respuesta (`estudio-y-metodo:memoria-de-agente`).
- Si no aparece, decir «no lo encontré» y qué se buscó.

## Quién la usa
Ego, Komugi, Sakura, Shoko, Gon, Hinata, Killua, Kite y los ocho jefes (ver `asignacion-por-agente.md`).
