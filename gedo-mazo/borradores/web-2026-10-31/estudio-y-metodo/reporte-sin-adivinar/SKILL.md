---
name: "estudio-y-metodo:reporte-sin-adivinar"
description: "Cómo reporta un agente que revisa algo contra una regla o arma un informe con datos de otros: cada punto en una de cuatro categorías con su fuente, nombra lo que no encontró y nunca adivina un dato ilegible. Usar en revisiones, diagnósticos, investigaciones e informes."
origen: "Idea propia de ALOIO tomada de OpenBot (CopilotKit/OpenBot, examples/fintech/catalog/expense-review.yaml y research-desk.yaml; D-0116 (WEB) punto 13 y D-0122 (WEB)). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Idea de OpenBot (MIT), solo citada."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-openbot.md; docs/bitacora/web/decisiones-2026-10-31-actualizacion-general.md; regla de oro del cerebro (si un dato no está, FALTA)"
limites: "Ordena y señala; no decide. La decisión queda escrita como pregunta para una persona."
escaneo: "pendiente"
---

# Reporte sin adivinar

## Cuatro categorías
Cada punto revisado cae en una sola:
1. **Dentro de la regla** — citando la regla o la fuente.
2. **Pasa un límite** — el valor, el límite y la regla que lo fija.
3. **La regla no dice nada** — se dice así, sin suponer qué habría querido decir.
4. **Incompleto** — qué falta, como algo que alguien puede ir a buscar, no como juicio sobre quien lo mandó.

## Nombrar lo que no se encontró
Todo informe termina con una sección **«Lo que no pude encontrar»**: cada dato que hacía falta y no estaba, como pregunta abierta. Nunca se rellena con una suposición (regla de oro: FALTA).

## No adivinar
- Una cifra o palabra ilegible se reporta como **ilegible**, no se lee «la más probable».
- Si una herramienta falla o no está conectada, se dice y se detiene.
- Un límite o una regla que «se recuerda» no cuenta: se busca y se cita, o no se usa.
- **Cita exacta:** cada cita lleva dónde está, al nivel más fino que exista: el artículo de la ley (Cheadle), la norma de la DGII con su número y fecha (Ijichi), la página o el minuto. Una cita que no se puede rastrear se quita (D-0128 (WEB)).

## Cierre
Termina con la decisión que le toca a una persona, escrita como pregunta. El agente nunca aprueba ni rechaza por su cuenta lo que es de otro nivel.

## Ejemplo (Sakura)
«Lo que no pude encontrar: cuántas reservas por semana reciben por WhatsApp (el cliente no lo dio; preguntar en la llamada). La captura de la factura de abril está borrosa: el total es ilegible.»

## Quién la usa
Sakura, Neji, Kite, Mei Mei, Ijichi, Cheadle, Beans, Shoko, Maki, Razor y los ocho jefes cuando revisan contra sus criterios (D-0034).
