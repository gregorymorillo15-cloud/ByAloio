---
name: "finanzas:vigilancia-normativa-rd"
description: "Vigilar las páginas oficiales de República Dominicana (DGII, Consultoría Jurídica, Congreso, Tribunal Constitucional, TSS, Trabajo, ONAPI) y registrar cada cambio en leyes, normas, avisos y tasas, marcando cuando una norma menor contradice a una ley. Usar en la revisión semanal y mensual de Ijichi y Beans, o cuando Gregory pregunta si algo cambió."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: headcount (commit 7d3ddf1) legal-risk:regulatory-compliance, y Hermes (commit 6bb377a5) watchers y document-to-action-items"
licencia: "Propia de ALOIO STUDIOS; oficios de base MIT (gedo-mazo/licencias/)"
fuentes: "estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md y su informe (§5: jerarquía, sentencias, fuentes y rutina); Constitución de 2024; Código Tributario art. 34 y 38"
limites: "Solo lee y avisa; no cambia ninguna regla de los agentes ni ninguna skill: todo cambio es nivel 1 (D-0057). No interpreta la ley en un caso concreto: eso es del contador o el abogado."
escaneo: "pendiente"
---

# Vigilancia de las normas de República Dominicana

Se usa **junto con `regulatory-compliance`** (el mapa de obligaciones y la vigilancia como programa), **`watchers`** (revisar páginas y avisar solo de lo nuevo) **y `document-to-action-items`** (sacar de un documento sus obligaciones y fechas con su cita). Esta skill dice dónde mirar en RD y cómo ordenar lo que aparece.

## Qué vale más
1. Constitución (proclamada el 27-oct-2024). Solo una ley puede crear impuestos (art. 243).
2. Leyes del Congreso (Código Tributario 11-92, Ley 30-26, Ley 32-23, Ley 479-08, Ley 172-13).
3. Decretos y reglamentos (587-24, 265-19, 293-11, el de la Ley 30-26).
4. Normas generales de la DGII (art. 34 del Código Tributario).
5. Avisos, resoluciones y consultas de la DGII.

Una consulta formal (art. 38) obliga a la DGII solo con quien la hizo. El foro de ayuda de la DGII orienta, no obliga. El Tribunal Constitucional ya anuló normas de la DGII que iban más allá de la ley (por ejemplo, TC/1003/23 según el informe; **verificar** cada sentencia antes de citarla).

## Dónde mirar y cada cuánto
| Fuente | Qué buscar | Cada cuánto |
| --- | --- | --- |
| DGII: avisos informativos | prórrogas, fechas de e-CF, instrucciones | cada lunes |
| DGII: normas generales y resoluciones | retenciones, exenciones, topes por inflación | cada lunes, y siempre en enero |
| DGII: portal de facturación electrónica | marco legal, formatos, proveedores autorizados | cada dos semanas |
| DGII: consultas públicas | borradores de normas antes de firmarse | cada dos semanas |
| Consultoría Jurídica y Presidencia | texto oficial de leyes y decretos | cada dos semanas y con cada promulgación |
| Senado y Cámara de Diputados | proyectos en trámite (reforma laboral, sociedades) | cada mes |
| Tribunal Constitucional | sentencias sobre normas de la DGII | cada mes |
| Trabajo, TSS, MICM, ONAPI, INDOTEL | salario mínimo, topes, trámites, certificados digitales | cada mes |

Palabras para buscar: «30-26», «305-2», «309», «e-CF», «32-23», «587-24», «02-2026», «RST», «anticipos», «microempresa», «salario mínimo», «172-13», «479-08».

## Cómo registra cada cambio
Una fila en `tablero/finanzas/cambios-normativos.md` (propuesta) con: fecha, norma y número, enlace oficial, nivel (1 a 5), qué cambia para ALOIO, a qué skill afecta y una marca **«contradice a la ley»** cuando una norma menor va más allá de una mayor. Lo nuevo llega a Nanami o a Kurapika y, si toca una regla, a Gregory como pedido de nivel 1.

## Proyectos que hay que seguir (octubre de 2026)
- Reglamento del régimen simplificado con los topes nuevos de la Ley 30-26.
- Reforma del Código de Trabajo (reintroducida el 27-ago-2026; no es ley).
- Reforma de la Ley 479-08 (permitiría aportar trabajo como capital; no es ley).
- Reglamento del ITBIS en aduanas para informales.

## Nunca
- Dar por vigente algo que solo salió en un blog o en el foro de la DGII.
- Cambiar una skill o una regla porque apareció una norma nueva, sin la aprobación de Gregory.
