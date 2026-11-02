---
name: "seguridad-y-auditoria:puerta-unica-de-acciones"
description: "Cómo pasa toda acción de un agente por una sola puerta que aplica las reglas, deja registro antes de actuar y respeta la aprobación sellada de Gregory; y qué puede y qué no puede hacer Ego sobre los demás agentes. Usar al diseñar, construir o auditar cualquier acción con efecto."
origen: "Idea propia de ALOIO tomada de OpenBot (CopilotKit/OpenBot, docs/architecture.md y server/src/approvals/; D-0116 (WEB) puntos 1 a 5 y 9) y de OpenMausBot (milind-soni/OpenMausBot, docs/mcp-server.md; D-0149 (WEB) punto 5). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Ideas de OpenBot (MIT) y OpenMausBot (Apache 2.0, fuera de enterprise/), solo citadas."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-openbot.md; docs/bitacora/web/decisiones-2026-10-30-openmausbot.md; D-0051; D-0057"
limites: "Es el diseño de la puerta, no la puerta: el programa lo construye Construcción en la entrega en que Ego empiece a aprobar o ejecutar (D-0051) y lo audita Maki. Hasta entonces, las reglas de D-0057 se cumplen por instrucción."
escaneo: "pendiente"
---

# Puerta única de acciones

## Orden fijo
1. Identificar el destino (qué herramienta, qué archivo, qué página, qué persona).
2. Aplicar las reglas: **las de negar primero**, después las de permitir.
3. **Escribir el registro** de la decisión.
4. Solo entonces actuar. Si la acción falla, un segundo registro.

Sin reglas no se permite nada. Una regla de negar con error niega; una de permitir con error no permite.

## Qué mira una regla
Herramienta, agente, quién lo inició (persona, tarea programada, otro agente, sistema), página o servidor de destino, archivo, comando y si la herramienta escribe o solo lee. **Herramienta desconocida = escritura** (nivel 1) hasta que se clasifique.

## Cuatro comportamientos
Hacerlo sin preguntar (nivel 3) · hacerlo solo si Gregory lo pidió con esas palabras en ese encargo · preguntar antes (niveles 1 y 2) · pasarlo a Gregory para que lo haga él.

## Aprobación sellada
Lo que Gregory aprueba se sella con una huella (SHA-256) de la acción exacta: agente, herramienta, efecto, alcance, datos y destino. Si algo cambia entre la aprobación y la ejecución, no vale y se vuelve a pedir. Respuestas posibles: permitir una vez, permitir siempre (crea una regla: nivel 1), negar, «lo hice yo». Si Gregory ya negó algo en una conversación, no se vuelve a pedir.

## Límites de Ego sobre los agentes
Ego puede **ver, encargar, esperar e interrumpir**. Nunca **aprueba en nombre de Gregory, borra, toca claves ni enciende cajas con terminal**. Así, si alguien engaña a Ego, lo peor que puede hacer es encargar trabajo.

## Tomar el control
Si un agente choca con un inicio de sesión o un código de verificación, pide ayuda; Gregory toma el control y lo devuelve; los tres momentos quedan registrados. Mientras Gregory maneja, las acciones del agente se niegan.

## Quién la usa
Ego (la obedece), Gojo y Tengen (leen su registro), Maki (la audita), ANBU 2 y ANBU 9 (la diseñan y revisan), Kakashi (la exige en todo lo que construye).
