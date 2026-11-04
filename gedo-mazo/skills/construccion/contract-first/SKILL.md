---
name: "construccion:contract-first"
description: "Cómo ANBU 2 (Arquitecto) fija primero el contrato entre dos piezas (qué mensajes se mandan, con qué forma y qué errores) y después se construye cada lado contra ese contrato, con una sola fuente de verdad y pruebas de los dos lados. Usar cuando dos piezas se hablan: la pantalla y el motor de Reels Studio por líneas JSON, Ego y GitHub, una API y quien la usa."
origen: "ECC (affaan-m/ECC), skill contract-first, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 2 (gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-construccion-seguridad-desmonte.md); construccion:hexagonal-architecture; JSON Schema (json-schema.org) y zod como formas de escribir el contrato que ya usan los proyectos"
limites: "ANBU 2 propone el contrato; no lo cambia en un proyecto con arquitectura aprobada sin pasar por Kakashi. Un cambio que rompe a quien ya lo usa sube a Kakashi con su plan de migración. Agregar una herramienta para generar tipos es nivel 1."
escaneo: "gedo-mazo/escaneos/construccion/contract-first.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Primero el contrato

Ejemplo real: en Reels Studio, la app (Electron) le manda al motor (Python) mensajes por líneas JSON. Si la pantalla espera `"estado": "listo"` y el motor manda `"status": "done"`, los dos lados pasan sus propias pruebas y la app igual falla. El contrato evita eso.

## El contrato
Un solo archivo que manda (un esquema JSON, un archivo `zod` compartido o un `openapi.yaml`), guardado en el repositorio. Dice:
- cada mensaje o pedido, con sus campos, tipos y cuáles son obligatorios;
- las respuestas, incluidas las de error y su forma;
- un ejemplo de cada uno;
- la versión del contrato.

## Cómo se trabaja
1. **Quién usa y quién da:** qué pieza pide y cuál responde; quién es dueño de cada dato.
2. **Qué necesita quien usa:** la tarea concreta («renderizar este video y avisar el avance»), no la forma de la base de datos.
3. **El contrato más chico que sirve:** solo los campos que hacen falta.
4. **Tipos de cada lado sacados del contrato**, no escritos a mano por separado.
5. **Probar a quien da:** que sus respuestas reales cumplen el esquema (no solo que «compila»).
6. **Probar a quien usa:** con respuestas de ejemplo tomadas del contrato.

## Cambiar un contrato
Nunca se cambia el código primero y el contrato después.
1. Se propone el cambio y a quién afecta.
2. Se cambia el archivo del contrato.
3. Se revisa con los dos lados.
4. Se vuelven a sacar los tipos y los ejemplos.
5. Se cambian los dos lados.
6. Se corren las pruebas de los dos lados.
- **Agregar** un campo opcional: se comprueba que lo viejo sigue funcionando.
- **Romper** (quitar, renombrar, cambiar el tipo): versión nueva o plan de migración; nunca se reusa un campo con otro significado (lección de E-0005 y E-0006 del cerebro).

## Lo que se señala
- La forma interna de la base de datos devuelta tal cual a quien usa.
- Varias copias del contrato (un documento, el tipo de la pantalla, el del motor, un ejemplo suelto) que pueden cambiar cada una por su lado.
- Un `as` que fuerza un tipo en vez de validar lo que llegó.
- Un campo renombrado en un lado sin tocar el contrato.
- El contrato escrito después de construir.

## Lista para terminar
- [ ] Un solo archivo de contrato, con versión y ejemplos.
- [ ] Errores con su forma.
- [ ] Tipos de cada lado sacados de él.
- [ ] Pruebas de quien da y de quien usa.
- [ ] Lo viejo sigue funcionando, o hay plan de migración aprobado.

## Lo que se cambió del original y por qué
- Se agregó el ejemplo de Reels Studio (mensajes por líneas JSON) y la lección de no reusar un campo.
- Se quitaron los ejemplos largos de OpenAPI y de equipos separados: en ALOIO los dos lados suelen ser del mismo proyecto.
