---
name: "estudio-y-metodo:ciclo-de-aprendizaje"
description: "Cómo aprende ALOIO de lo que le pasa: detectar un problema que se repite, proponer una solución (skill, regla o cambio de ficha), pasarla por la aduana, llevarla a la aprobación de Gregory y medir si el problema desapareció. Usar en la revisión mensual de Netero y cada vez que una causa se repite dos veces o más."
origen: "Skill propia de ALOIO (D-0124 (WEB)). Une piezas ya aprobadas: growth-log (ECC), skill-authoring (headcount), rules-distill y skill-comply (ECC), las lecciones activas de la bitácora y la medición de Tengen (D-0123 (WEB))."
licencia: "Propia de ALOIO STUDIOS."
fuentes: "docs/bitacora/web/decisiones-2026-10-31-ciclo-de-aprendizaje.md; D-0047; D-0057; D-0074; D-0094; D-0123 (WEB); docs/bitacora/ERRORES.md (Lecciones activas)"
limites: "Propone y prueba; nunca instala. Toda solución que cambie Gedo Mazo, una ficha, una regla o el CLAUDE.md es nivel 1 y la aprueba Gregory. Ninguna solución puede relajar una protección de la línea roja."
escaneo: "pendiente"
---

# Ciclo de aprendizaje

Dueño: **Netero**. Lo ayudan Komugi (reglas y memoria), Tengen (medición), Gojo (línea roja) y Kite (si la solución existe afuera).

## 1. Detectar
Un tema entra al ciclo cuando pasa una de estas cosas:
- una causa de error se repite **dos veces o más** (Lecciones activas de `docs/bitacora/ERRORES.md`);
- un mismo tipo de recuerdo `error-arreglado` aparece en varios agentes (`estudio-y-metodo:memoria-de-agente`);
- un incidente se repite con el mismo agente o la misma herramienta (`ego:incidentes-y-escalamientos`);
- un tipo de aviso de SkillSpector sale siempre igual (D-0123 (WEB), punto 6);
- un jefe devuelve el mismo tipo de fallo varias veces (D-0034);
- Gregory corrige lo mismo más de una vez (`growth-log`, D-0047).

Cada tema se anota en `estudio/aprendizaje/ciclos.md` con número `C-0001`, fecha, evidencia (los números de recuerdo, errores o informes) y su estado.

## 2. Proponer
Netero elige la solución más pequeña que lo arregla de raíz, en este orden:
1. una línea en una ficha o en una regla (con `rules-distill`);
2. una entrada en una lista existente (por ejemplo `gedo-mazo/falsas-alarmas.md`);
3. una skill nueva (con `skill-authoring`); si ya existe afuera, Kite la busca y entra como cualquier otra.

Toda propuesta dice: el problema con su evidencia, la solución, a qué agentes toca y **cómo se va a saber que funcionó**.

## 3. Probar
Antes de la aprobación, `skill-comply` pone a prueba la solución con casos reales del problema: tiene que pasar los casos que antes fallaban sin romper los que pasaban.

## 4. Aduana
Si es una skill, pasa por SkillSpector (D-0094) con la lista de falsas alarmas y la línea roja (D-0123 (WEB)).

## 5. Aprobar
Llega a Gregory en el lote: problema, evidencia, solución, prueba y escaneo. Gregory aprueba, pide cambios o descarta (nivel 1).

## 6. Medir
Un mes después, Tengen y Netero miden si el problema volvió. Si no volvió, el ciclo se cierra como **resuelto** con su número. Si volvió, se reabre con la evidencia nueva.

## Línea roja
Ninguna solución puede:
- dejar de revisar un aviso de la línea roja (claves, envío de datos afuera, conexión a servidores, ejecutar algo descargado, dejar algo corriendo a escondidas);
- bajar el nivel de aprobación de una acción;
- desactivar una prueba para que pase;
- darle a un agente un permiso o una herramienta nueva sin decirlo.

Si la única forma de arreglar algo es tocar una de estas, Netero lo presenta como **decisión de Gregory**, con Gojo, no como mejora.

## Calendario
- **Mensual:** con el informe de calidad de Netero (D-0074): temas nuevos, ciclos abiertos, ciclos cerrados y cuántos resueltos se mantuvieron.
- **Al momento:** si el problema es de seguridad, Gojo lo abre sin esperar al mes.

## Para ventas
Cada ciclo cerrado es evidencia: problema, solución y medición antes y después. Lo que se diga a un cliente sobre este ciclo sale de esos números, nunca de una promesa (regla del cerebro y D-0073).
