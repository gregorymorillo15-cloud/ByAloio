---
name: "ego:weekly-review-planning"
description: "La revisión semanal de Ego: qué se cumplió, qué se está atrasando, qué está quieto o esperando, y qué conviene empujar la semana que viene. Arma el resumen semanal del domingo a las 7:00 p. m. Usar cada domingo y cuando Gregory pida «cómo fue la semana»."
origen: "Hermes Agent (NousResearch/hermes-agent), skills/productivity/weekly-review-planning, versión v2026.9.24 (commit f97608f); autor original Ben Barclay"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt)"
fuentes: "docs/especificacion/ego-v1.md (§2.3, §2.7), CLAUDE.md (metas), estudio/resumenes-del-vigia.md"
limites: "Ego propone el plan de la semana; no cambia tareas, planes ni fechas de ningún proyecto. Lo que propone cambiar lo decide Gregory."
escaneo: "gedo-mazo/escaneos/ego/weekly-review-planning.md (2026-10-30, riesgo 7, segura; un aviso, falsa alarma)"
---

# Revisión semanal de Ego

Es una tarea concreta que se repite cada domingo a las 7:00 p. m., no una teoría de productividad.

## Cuándo se usa
- El domingo a las 7:00 p. m., para el resumen semanal.
- «¿Cómo fue la semana?», «¿qué se está atrasando?», «¿qué empujo la semana que viene?».

No se usa para el resumen diario: ese lo arma `ego:chief-of-staff`.

## Pasos

### 1. Fijar de dónde y de cuándo
La semana que terminó (lunes a domingo, hora de República Dominicana) y las dos que vienen. Fuentes: `estado-vivo`, el cerebro y la memoria de Ego. Si dos fuentes no cuadran, se dice cuál manda (`ego:knowledge-ops`). Termina cuando cada conflicto tiene su fuente ganadora.

### 2. Lo que pasó en la semana
Por proyecto: tareas cerradas, fases cerradas, cambio de semáforo, decisiones tomadas, lo que hizo el equipo de construcción. Termina cuando cada proyecto tiene su línea, o se dice que no se movió.

### 3. Lo que viene
Metas con fecha (las de `CLAUDE.md`: primer cliente antes del 25 de noviembre de 2026, etc.), vencimientos y decisiones pendientes de Gregory, para las dos semanas siguientes. Termina cuando lo que vence está ordenado por fecha.

### 4. Proyectos quietos o confusos
Para cada proyecto: qué quiere lograr, cuál es la siguiente tarea, quién la tiene, qué la frena y cuándo fue el último avance de verdad. Se marcan los que no tienen siguiente tarea, los que pasaron su fecha y los que dicen cosas contradictorias. Termina cuando cada proyecto tiene siguiente tarea o está en pausa a propósito.

### 5. Lo que espera a alguien
Lo que Gregory prometió y lo que otros le deben (un cliente, Yan, un proveedor). Que nadie haya dicho nada **no** significa que esté hecho. Termina cuando cada espera tiene dueño y fecha para volver a mirarla.

### 6. Un plan que quepa en la semana
Pocas metas para la semana, ordenadas por consecuencia, fecha, lo que depende de ellas y esfuerzo. Gregory tiene empleo y ALOIO es un ingreso adicional: no se llena cada hora libre. Termina cuando el plan cabe y dice qué se deja para después.

### 7. Limpieza de aprendizajes
Con `ego:conversation-analyzer`: juntar lo repetido y proponer quitar lo contradictorio o viejo (§2.7).

## Forma del resumen semanal
Ordenado por urgencia: primero lo que está en rojo y lo de clientes.
1. En rojo o en riesgo.
2. Lo cumplido.
3. Lo que espera a alguien.
4. Proyectos quietos o confusos.
5. Metas y decisiones pendientes de Gregory.
6. Lo que se construyó que sirve para mostrar a clientes.
7. Lo que Ego propone para la semana que viene.
8. Lo que Ego no pudo revisar.

Se manda por Telegram y se guarda en `tablero/AAAA-MM-DD-semanal.md`.

## Errores que evitar
- Pasar todo lo que no se terminó a la semana siguiente como si todo fuera urgente.
- Dar por activo un proyecto que no tiene siguiente tarea.
- Cambiar o borrar en silencio un compromiso de Gregory.
- Tomar el silencio de alguien como trabajo terminado.

## Comprobación
- [ ] Se cubrió la semana que pasó y las dos que vienen, o se dice qué faltó.
- [ ] Cada proyecto quieto o en espera lleva su fuente (archivo o cambio).
- [ ] Ego no cambió nada fuera de `tablero/`.
- [ ] El plan dice lo que se deja para después, no solo lo elegido.

## Lo que se cambió del original y por qué
- Calendario, correo, Notion y Obsidian: Ego v1 no los usa; lee `estado-vivo` y el cerebro.
- «Aplicar los cambios aprobados» (paso 7 del original): en v1 Ego no cambia nada en los proyectos; se reemplazó por la limpieza semanal de aprendizajes, que sí le toca.
