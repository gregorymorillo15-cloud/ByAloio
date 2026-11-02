---
name: "ego:incidentes-y-escalamientos"
description: "Qué pasa cuando el trabajo de un agente falla, se queda quieto o espera algo que solo una persona puede dar: el aviso llega primero a su jefe, que reintenta, corrige o sube a Ego, y Ego le dice a Gregory en una o dos frases qué falta. Usar en Ego y en los ocho jefes."
origen: "Idea propia de ALOIO tomada de OpenMausBot (milind-soni/OpenMausBot, docs/team-incidents.md y docs/team-escalations.md; D-0119 (WEB) puntos 1 y 7). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Idea de OpenMausBot (Apache 2.0, fuera de enterprise/), solo citada."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-openmausbot.md; D-0033; D-0034; D-0057; D-0074"
limites: "El jefe nunca resuelve lo que solo Gregory puede dar (una clave, un permiso, una aprobación de nivel 1): lo nombra y se detiene. Los 20 minutos de quietud son el valor de OpenMausBot; en ALOIO se ajustan con el uso."
escaneo: "pendiente"
---

# Incidentes y escalamientos

## Qué cuenta
- **Incidente:** el trabajo falló (error), no arrancó, o lleva **20 minutos** sin actividad.
- **Escalamiento:** el trabajo espera algo que solo una persona da: una respuesta del cliente, un documento, una clave, una aprobación.
- **Bandera propia:** el agente mismo levanta la mano: «no puedo seguir sin X».

## Camino
1. El aviso va al **jefe del área**, en su hilo de incidentes, con: quién, qué trabajo, qué dijo al detenerse, lo último que se pidió y lo último que respondió. Empieza con «Aviso automático de ALOIO, no de Gregory» (`seguridad-y-auditoria:sobre-de-contenido-externo`).
2. El jefe decide, en este orden:
   - si ya se resolvió, lo dice en una frase y para;
   - **reintentar** donde se quedó (misma conversación, mismos archivos), anotando quién lo pidió y por qué;
   - **reasignar** con instrucciones corregidas;
   - si solo Gregory puede resolverlo, **sube a Ego**.
3. Ego le escribe a Gregory por Telegram **una o dos frases**: qué falta y dónde contestar. Si es nivel 2, va en el lote diario de las 6:30 (D-0097); si es urgente o nivel 1, al momento.

## Nada se pierde
Si el jefe está ocupado, el aviso espera en cola y se atiende en cuanto se libere. Si el tope de gasto de Ego se acabó (D-0042), el aviso llega igual, sin IA, con los datos tal cual.

## Medición
Cada incidente queda como recuerdo tipo `error-arreglado` o `pendiente` (`estudio-y-metodo:memoria-de-agente`). Netero los cuenta por agente en su informe mensual de calidad (D-0074).

## Quién la usa
Ego y los ocho jefes: Kakashi, Jiraiya, Shikamaru, Nanami, Kurapika, Netero, Gojo y Ging. Todos los demás agentes saben levantar la bandera propia.
