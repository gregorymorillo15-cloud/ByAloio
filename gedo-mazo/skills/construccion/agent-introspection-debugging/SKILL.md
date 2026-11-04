---
name: "construccion:agent-introspection-debugging"
description: "Cómo ANBU 10 (Cazador de fallas silenciosas) investiga a un agente que falla en bucle, gasta sin avanzar, repite la misma herramienta o se desvía de su tarea: anota la falla antes de reintentar, la compara con patrones conocidos, prueba la acción más chica que confirme la causa y deja un informe. Usar cuando un agente o una corrida automática no avanza."
origen: "ECC (affaan-m/ECC), skill agent-introspection-debugging, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 10; docs/bitacora/ERRORES.md (cada error con su causa); construccion:verification-loop"
limites: "ANBU 10 solo reporta; la acción de recuperación la hace quien corre el agente. No promete arreglos que la herramienta no puede hacer de verdad. Lo de alto riesgo o bloqueado por algo externo sube a una persona."
escaneo: "gedo-mazo/escaneos/construccion/agent-introspection-debugging.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Cuando un agente no avanza

## Fase 1 · Anotar la falla (antes de reintentar)
```
Tarea:
Meta en curso:
Error (tipo, mensaje):
Último paso que salió bien:
Última herramienta u orden que falló:
Patrón repetido:
Supuestos del entorno por comprobar (carpeta, rama, servicio, archivos):
```

## Fase 2 · Causa, comparando con lo conocido

| Patrón | Causa probable | Qué mirar |
|---|---|---|
| Tope de llamadas o la misma orden repetida | Ciclo sin salida | Las últimas llamadas, buscando repetición |
| Contexto lleno, razonamiento peor | Notas sin límite, planes repetidos, registros enormes pegados | Qué se repite o sobra en el contexto |
| Conexión rechazada o tiempo agotado | Servicio caído o puerto equivocado (por ejemplo, el túnel de omniroute cerrado) | Salud del servicio, dirección y puerto |
| Error 429 o cuota | Tormenta de reintentos | Cuántos reintentos y con qué espera |
| Archivo que no aparece después de escribirlo | Carpeta o rama equivocada | `git status`, la ruta real, `pwd` |
| Pruebas que siguen fallando tras el «arreglo» | Hipótesis equivocada | Aislar la prueba exacta y volver a pensar |

Preguntas: ¿es de lógica, de estado, de entorno o de una regla? ¿Perdió la meta real? ¿Pasa siempre o a veces? ¿Cuál es la acción más chica y reversible que confirma la causa?

## Fase 3 · Recuperar con lo mínimo
- Parar los reintentos y escribir la hipótesis.
- Recortar el contexto a la meta, los bloqueos y la evidencia.
- Mirar el estado real (archivos, rama, procesos).
- Reducir a una orden, un archivo o una prueba.
- Observar en vez de suponer.
- Subir a una persona si es arriesgado o depende de algo externo.

## Fase 4 · Informe
```
Causa encontrada:
Evidencia:
Acción de recuperación y resultado:
Qué cambiar para que no se repita (va a ERRORES.md con su causa):
```

## Lo que se cambió del original y por qué
- Se agregó el ejemplo del túnel de omniroute y que la lección va a `ERRORES.md`.
- Se quitaron referencias a otras skills de ECC que no están en Gedo Mazo.
