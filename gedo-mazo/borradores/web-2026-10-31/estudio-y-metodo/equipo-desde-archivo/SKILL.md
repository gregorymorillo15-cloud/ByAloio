---
name: "estudio-y-metodo:equipo-desde-archivo"
description: "Cómo una ficha aprobada se convierte en el agente real: la ficha y la personalidad viven en archivos que el sistema lee para crear o cambiar agentes, con una pantalla de revisión antes; el agente lee sus propios archivos sin pedir permiso. Usar al crear, cambiar o copiar agentes."
origen: "Idea propia de ALOIO tomada de OpenMausBot (milind-soni/OpenMausBot, importar equipos desde un archivo, SOUL.md y docs/approval-levels.md; D-0149 (WEB) puntos 4 y 6). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Idea de OpenMausBot (Apache 2.0, fuera de enterprise/), solo citada."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-openmausbot.md; D-0050 (cada repositorio lleva su equipo en .claude/agents/); D-0053; D-0114"
limites: "Crear o cambiar un agente desde su archivo es nivel 1 (cambio de reglas, D-0057). El formato exacto del archivo lo define Construcción con Netero; aquí van las reglas."
escaneo: "pendiente"
---

# Equipo desde archivo

## La ficha es el agente
- Cada agente tiene en Gedo Mazo su **archivo de ficha** (nombre, jefe, misión, skills, herramientas, permisos, tareas programadas) y su **archivo de personalidad**.
- El sistema crea o cambia el agente **leyendo esos archivos**. No hay dos versiones: si cambia la ficha, cambia el agente.
- Antes de crear o cambiar, se muestra **una pantalla de revisión** con lo que va a pasar. Gregory aprueba.

## Leer sus propios archivos
El agente lee su ficha, su personalidad, sus skills y su memoria **sin pedir permiso**, pero solo con lecturas simples de archivos dentro de su carpeta. Cualquier comando con algo más (tuberías, variables, un segundo comando) pide aprobación como siempre.

## Usos
- **Construcción:** los 15 ANBU se copian a `.claude/agents/` de cada repositorio desde sus fichas (D-0050), y así funcionan igual en la PC y en una sesión en la nube.
- **Personas que se contraten:** ven el mismo archivo que usa el agente de su área.
- **Clientes (a futuro):** un cliente que compra «empresa automatizada» recibe su equipo como archivo.

## Quién la usa
Netero (puerta de Gedo Mazo), Komugi (cuida los archivos), Kakashi (equipo de construcción) y Ego (todas las fichas).
