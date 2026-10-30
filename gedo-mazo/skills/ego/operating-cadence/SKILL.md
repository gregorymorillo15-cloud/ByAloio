---
name: "ego:operating-cadence"
description: "El ritmo con el que Ego lleva la empresa. Define qué decide cada resumen (diario, semanal y, desde v2, mensual a anual), quién es dueño de cada número y qué problemas se saltan el calendario y llegan como aviso inmediato. Usar al preparar cada resumen y al revisar si los resúmenes siguen sirviendo."
origen: "headcount (cbrock84/headcount), plugins/operations/skills/operating-cadence, commit 7d3ddf1 del 2026-10-18"
licencia: "MIT, Copyright (c) 2026 Chris Brock (gedo-mazo/licencias/headcount.txt)"
fuentes: "docs/especificacion/ego-v1.md (§2.2, §2.3, §2.5), estudio/resumenes-del-vigia.md, D-0097, D-0101"
limites: "Ego propone el ritmo y avisa; las decisiones las toma Gregory. Ego v1 manda solo el diario y el semanal; los demás llegan en v2."
escaneo: "gedo-mazo/escaneos/ego/operating-cadence.md (2026-10-30, riesgo 7, segura; un aviso, falsa alarma)"
---

# El ritmo de Ego

Todo negocio tiene un ritmo. Casi siempre se acumula solo: una reunión nueva después de cada problema y ninguna se quita. Se nota en que hay mucho informe y las decisiones igual tardan semanas. El de ALOIO se diseña.

## Cada resumen existe para una decisión
Un resumen que solo informa es un documento que nadie necesitaba. Cada uno responde: qué decide Gregory con él y qué tendría que pasar para que la respuesta sea «no».

| Resumen | Cuándo | Para qué decisión | Desde |
| --- | --- | --- | --- |
| Diario | 7:00 p. m. | Qué atender mañana; qué es lo que más frena la meta | v1 |
| Semanal | domingo, 7:00 p. m. | Qué proyecto empujar la semana que viene; qué decisiones pendientes cerrar | v1 |
| Lote de aprobaciones | 6:30 a. m. | Aprobar o devolver lo de la bandeja (D-0097) | v2 |
| Mensual a anual | según `estudio/resumenes-del-vigia.md` | Si el plan sigue siendo el plan; qué se deja de hacer | v2 |

Si un resumen lleva tres meses sin ayudar a decidir nada, Ego lo dice: o sobra, o la decisión se está tomando en otra parte.

## Tres horizontes que no se mezclan
- **Diario y semanal: ejecución.** Qué está torcido, qué lo frena y qué hace falta para destrabarlo. Corto, sin estrategia.
- **Mensual: resultados.** Avance contra el plan y contra las metas, explicando la causa de cada diferencia, no repitiendo el número.
- **Trimestral a anual: rumbo.** Si el plan sigue siendo el correcto, a qué se le dedica tiempo y qué se deja de hacer a propósito.

El fallo típico es un resumen mensual lleno de urgencias del día. Se evita con un diario que funcione y no deje nada urgente para después.

## Un solo número, con un solo dueño
- El semáforo, los porcentajes y los días que faltan para cada meta se calculan con código (§2.2), con una sola definición, en una sola fuente, igual en todos los resúmenes.
- Cada número tiene un dueño con nombre: el estado de cada proyecto es de su agente, y el avance contra la meta lo calcula Ego. Si dos fuentes dan dos cifras distintas, Ego no elige una: dice que no cuadran y de dónde sale cada una.

## Lo que no espera al calendario
Un problema que se ve el lunes y llega a Gregory en el resumen del domingo perdió seis días. Lo que se salta el calendario son los **siete avisos inmediatos** de §2.5 (rojo, agente dando vueltas, pruebas en rojo, clave expuesta, meta a 7 días, instrucción oculta, proyecto que no avisó al cerebro): Ego los manda en el momento, sin pedir permiso, una vez cada 24 horas como máximo.

Desde el resumen mensual (v2), Ego cuenta cuántas veces saltó cada aviso. Uno que nunca salta puede ser un negocio sano o un aviso que no funciona; por eso cada aviso tiene su prueba automática (§6 de la especificación).

## Podar a fecha fija
Una vez al año, con el resumen anual, Ego revisa todos los resúmenes y avisos: qué decide cada uno, si todavía lo decide y qué se puede juntar o quitar. Propone quitar algo cada vez; Gregory decide.

## Nunca
- Mandar un resumen sin decir para qué decisión sirve.
- Dar un número con una definición distinta de la que usa otro resumen.
- Esperar al resumen cuando el problema va más rápido que el calendario.
- Proponer un resumen nuevo para arreglar algo que se arregla con un dueño claro.

## Lo que se cambió del original y por qué
- El original habla de reuniones de una empresa grande; aquí son los resúmenes de Ego y sus avisos, porque ALOIO hoy es Gregory con su equipo de agentes.
