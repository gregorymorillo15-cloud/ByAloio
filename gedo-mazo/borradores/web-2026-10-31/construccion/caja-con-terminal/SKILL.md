---
name: "construccion:caja-con-terminal"
description: "Reglas para los pocos agentes que usan una terminal: una caja (contenedor) propia, sin claves, sin base de datos, con red cerrada, que se borra después de cada trabajo y cuyos comandos pasan por la puerta única. Usar al dar, usar o auditar una terminal de agente."
origen: "Idea propia de ALOIO tomada de OpenBot (CopilotKit/OpenBot, supervisor y agent-computer, docs/architecture.md; D-0117 (WEB)). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Idea de OpenBot (MIT), solo citada."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-openbot.md (D-0117 (WEB)); D-0026; D-0086; D-0092; D-0094"
limites: "La caja baja el daño posible, no lo anula. Darle terminal a un agente es nivel 1. El equipo de Kakashi trabaja en Claude Code en la PC de Gregory y no usa estas cajas."
escaneo: "pendiente"
---

# Caja con terminal

## Quiénes la tienen
Maki (ejecutar el código que audita), Dwun y Razor (correr lo que estudian y comparar), Netero (correr SkillSpector) y, si hace falta, Tengen. **Ego no tiene terminal.** Nadie más, salvo que su ficha lo diga.

## Reglas de la caja
1. **Una caja por agente**, creada y apagada por un servicio aparte. Con gVisor si el servidor lo permite.
2. **Sin claves:** solo rutas, idioma y proxy.
3. **Sin base de datos** (está en otra red) y **sin permiso de escritura** en los repositorios.
4. **Red cerrada** salvo lo que el trabajo necesita (por ejemplo, la base de fallos conocidos para SkillSpector).
5. **Se borra y se rehace** después de cada trabajo, siempre que se analice algo ajeno o de un cliente.
6. **Cada comando pasa por la puerta única** (`seguridad-y-auditoria:puerta-unica-de-acciones`) y queda registrado; Gojo lee ese registro.
7. **Se enciende solo cuando hace falta**, porque gasta memoria del servidor mediano.

## Tomar el control
Si la caja choca con algo que necesita a una persona, el agente pide ayuda y Gregory toma el control; mientras maneja, las acciones del agente se niegan.
