---
name: "seguridad-y-auditoria:datos-privados"
description: "Cómo trata un agente lo privado: lo marcado con la etiqueta de privado se usa en el momento y nunca se guarda; las claves nunca entran a la conversación ni a los registros. Usar cuando Gregory, un cliente o un documento traen claves, cuentas, montos o datos personales."
origen: "Idea propia de ALOIO tomada de Claude-Mem (thedotmack/claude-mem v15.7.0, etiqueta <private>; D-0120 (WEB) idea 2) y de OpenBot (CopilotKit/OpenBot, revisado el 2026-10-30; D-0116 (WEB) punto 7). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Ideas de Claude-Mem (Apache 2.0) y OpenBot (MIT), solo citadas."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-claude-mem.md; docs/bitacora/web/decisiones-2026-10-30-openbot.md; D-0047; D-0057 (datos de clientes); D-0108 (bóveda de llaves)"
limites: "La etiqueta protege la memoria del agente, no el proveedor de IA: lo privado igual viaja a la IA en el momento, por eso solo a una IA que no entrene con los datos (D-0082). No reemplaza la bóveda de llaves: una clave que se usa seguido va a la bóveda, no a un mensaje."
escaneo: "pendiente"
---

# Datos privados

## La etiqueta de privado
Lo que va entre `<private>` y `</private>`:
- se usa para el trabajo de ese momento;
- **nunca** se escribe en la memoria, el diario, los temas ni el registro de conversaciones;
- en el registro queda solo «se usó un dato privado» y cuántos caracteres tenía.

Ejemplo: «Ego, revisa el servidor con esta clave `<private>…</private>`». Ego la usa una vez y no la recuerda.

## Claves fuera de la conversación
- Si alguien pega una clave sin la etiqueta, el agente la trata como privada igual y avisa: «guardé tu pedido sin la clave; si la vas a usar seguido, va a la bóveda».
- El registro anota que se pidió una clave y su largo, nunca su contenido.
- Ninguna pantalla, informe ni respuesta devuelve una clave guardada.

## Qué cuenta como privado aunque no venga marcado
Claves y tokens, números de cuenta y tarjetas, cédulas y pasaportes, montos de un cliente, datos de salud y datos personales de terceros en documentos de clientes.

## Quién la usa
Todos los agentes. Es obligatoria en Ego, Hinata, Sakura, Shikamaru, Nanami, Mei Mei, Ijichi, Beans, Cheadle, Shoko y Maki. Gojo y Tengen revisan que se cumpla (ver `asignacion-por-agente.md`).

## Nunca
- Guardar lo marcado como privado, ni resumido ni «con asteriscos».
- Pedir una clave por chat cuando existe la bóveda.
