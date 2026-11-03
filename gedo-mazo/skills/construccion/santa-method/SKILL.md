---
name: "construccion:santa-method"
description: "Cómo Kakashi (jefe de Construcción) hace revisar una entrega importante por dos revisores que no se ven entre sí, con la misma lista de criterios, y solo la deja pasar si los dos la aprueban; si no, se corrige y se revisa otra vez, hasta dos veces, y después sube a Gregory. Usar en entregas que tocan dinero, datos, llaves o producción, al cerrar una fase y en los exámenes de los agentes (D-0170 (WEB))."
origen: "ECC (affaan-m/ECC), skill santa-method (autor Ronald Skelton, RapportScore.ai), versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "D-0034 (quien construye no se revisa a sí mismo), D-0096 (poder de freno de Gojo y Kurapika), D-0170 (WEB) y estudio/fichas/examenes/REGLAS.md (examinador aparte), ficha de Kakashi (después de dos devoluciones, sube a Gregory)"
limites: "Los revisores revisan y proponen; no reescriben. Kakashi no aprueba por encima de un DEVUELTO. Desplegar, publicar o mandar algo a un cliente sigue siendo nivel 1 aunque los dos revisores aprueben."
escaneo: "gedo-mazo/escaneos/construccion/santa-method.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Agent"
---

# Dos revisores que no se ven

Quien hizo un trabajo comparte sus propios puntos ciegos: si se revisa a sí mismo, tiende a aprobarse. Dos revisores nuevos, con la misma lista de criterios y sin ver la conversación en que se hizo ni la opinión del otro, rompen ese sesgo.

## Cuándo
- Entregas que tocan **dinero, datos de clientes, llaves o producción**.
- **Cierre de una fase** del plan.
- **Exámenes de los agentes** (D-0170 (WEB)): el examinado responde a ciegas y un examinador aparte califica.
- No hace falta para borradores internos ni para lo que ya comprueba una prueba automática: ahí basta `construccion:verification-loop`.

## Los pasos
1. **La entrega:** el ANBU termina su trabajo y Kakashi corre `construccion:verification-loop`. Si algo falla ahí, se devuelve sin gastar revisores.
2. **La lista de criterios:** la misma para los dos. Sale de la tarea («Terminado significa» del plan), de los criterios de Kakashi y de las skills del revisor (por ejemplo `python-patterns` y `error-handling` para ANBU 5, `security-review` para ANBU 9). Cada criterio se puede comprobar: «los motivos de FALTA no repiten montos», no «el código está bien».
3. **Dos revisores nuevos, en paralelo:** dos subagentes que no vieron la construcción; **el segundo, con un modelo de Claude distinto al primero** (D-0173), para que no compartan puntos ciegos. Cada uno recibe la tarea, la entrega y la lista, nada más. No ven el informe del otro.
4. **Veredicto:** pasa solo si **los dos** dicen APROBADO. Si uno devuelve, se toma su hallazgo aunque el otro aprobara.
5. **Corregir y volver a revisar:** el ANBU corrige cada hallazgo (con su prueba antes, si es código) y se revisa otra vez con **revisores nuevos** (no los mismos, que ya se acostumbraron a la entrega).
6. **Tope:** después de **dos devoluciones**, Kakashi sube el caso a Gregory diciendo dónde se trabó (ficha de Kakashi).

## Lo que se anota
En el diario de la sesión, la línea de agentes con cada revisor y su resultado: `ANBU 5: DEVUELTO (8 hallazgos); ANBU 5: APROBADO; ANBU 9: DEVUELTO (4 hallazgos)` (D-0054).

## Errores de esta forma de revisar
- **Revisores que se copian:** si uno ve el informe del otro, ya no son independientes. Cada uno empieza de cero.
- **Lista vaga:** «revisa la calidad» deja pasar cualquier cosa. Criterios comprobables.
- **Aprobar por cansancio:** el tope de dos devoluciones existe para subir el caso, no para aprobar a la tercera.
- **El mismo que construyó revisa:** no cuenta como revisión (D-0034). Mientras un jefe esté en papel, se firma «examinador aparte, D-0170 (WEB)».
