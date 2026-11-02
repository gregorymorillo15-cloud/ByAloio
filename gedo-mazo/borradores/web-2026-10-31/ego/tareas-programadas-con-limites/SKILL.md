---
name: "ego:tareas-programadas-con-limites"
description: "Reglas para crear y vigilar tareas que corren solas (resúmenes, vigilancias, revisiones): mínimo de tiempo entre ejecuciones, máximo de tareas activas, aviso a la primera falla y apagado tras diez fallas seguidas. Usar cuando un agente crea, cambia o revisa una tarea programada."
origen: "Idea propia de ALOIO tomada de OpenBot (CopilotKit/OpenBot, docs/routines.md; D-0116 (WEB) punto 8). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Idea de OpenBot (MIT), solo citada."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-openbot.md; D-0042 (tope de Ego); D-0097 (lote diario)"
limites: "Los números (15 minutos, 20 tareas, 10 fallas) son los de OpenBot; en ALOIO se ajustan con el uso y cambiarlos es nivel 1."
escaneo: "pendiente"
---

# Tareas programadas con límites

## Reglas
1. **Permiso por agente:** crear tareas programadas es un permiso que se da agente por agente (nivel 1).
2. **Mínimo 15 minutos** entre ejecuciones de una misma tarea.
3. **Máximo 20 tareas activas** en toda la central.
4. **Primera falla después de un éxito:** un solo aviso al jefe del área (`ego:incidentes-y-escalamientos`).
5. **Diez fallas seguidas:** la tarea se apaga sola y avisa. Solo una persona la vuelve a encender, y el conteo empieza de cero.
6. **Ejecuciones perdidas** mientras el servidor estaba apagado **se saltan**, no se repiten todas de golpe.
7. Cada ejecución registra **quién la inició: «tarea programada»**, para que la puerta única pueda negarle lo que solo Gregory en persona puede pedir.

## Antes de crear una
- ¿Puede correr **sin IA** (un guion fijo, como los de Lightpanda o el vigilante de Tengen)? Entonces sin IA.
- ¿Cuánto gasta al mes contra el tope de 50 USD? Se anota al crearla.

## Quién la usa
Ego (resumen diario y lote de las 6:30), Kite (vigilancia de Hermes y ECC), Ijichi y Beans (páginas oficiales), Tengen (escaneos), Netero (informe mensual), Komugi (revisión semanal del cerebro).
