---
name: "estudio-y-metodo:rules-distill"
description: "Cómo Komugi encuentra un principio que se repite en varias skills o en varios errores y lo propone como regla del CLAUDE.md o de las lecciones activas. Usar en la revisión mensual de reglas, después de un inventario de skills, cuando Ego propone un aprendizaje para todos o cuando las reglas se quedan cortas frente a lo que de verdad se hace."
origen: "ECC (affaan-m/ECC), skill rules-distill, versión v2.2.3 (commit c05b2d66); sus programas no se copiaron"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "ficha de Komugi (aprendizajes de Ego para todos, D-0047), CLAUDE.md sección 7 (los patrones se proponen como regla), docs/bitacora/ERRORES.md (Lecciones activas)"
limites: "Nunca cambia una regla por su cuenta: propone y Gregory aprueba cada una (nivel 1). No reescribe reglas que una decisión fijó: si una regla choca con una decisión, avisa. No toca los repositorios de los proyectos."
escaneo: "gedo-mazo/escaneos/estudio-y-metodo/rules-distill.md (2026-11-02)"
allowed-tools: "Read, Grep, Glob"
---

# De lo que se repite, una regla

Lee las skills de Gedo Mazo, las lecciones de `ERRORES.md` y los aprendizajes de Ego, encuentra los principios que aparecen en **varios** de ellos y los propone como regla: añadir a una regla que ya existe, corregir una que quedó corta o crear una nueva.

Se reparte el trabajo así: **la recolección es completa y fija** (se listan todas las fuentes, sin saltarse ninguna) y **el juicio lo pone la IA** leyendo todo junto.

## Dónde viven las reglas en ALOIO
- `CLAUDE.md` del cerebro: las reglas de siempre; la sección 7 guarda lo que Gregory ha pedido.
- `docs/bitacora/ERRORES.md`, «Lecciones activas»: causas que se repitieron dos veces o más.
- `central/CLAUDE.md`: reglas del código de Ego (las propone Construcción; aquí solo se avisa).
- Las fichas de los agentes: reglas de un solo puesto.

## Cuándo
- Una vez al mes, o después de que entre un lote de skills.
- Después de un inventario de skills (`estudio-y-metodo:skill-stocktake`) que deje ver patrones.
- Cuando Ego propone un aprendizaje que sirve a todos los agentes (ficha de Komugi).

## Paso 1: inventario (completo)
Listar todas las fuentes: las skills de `gedo-mazo/skills/`, las entradas de `ERRORES.md`, `tablero/ego/aprendizajes.md` si existe, y los encabezados de `CLAUDE.md` sección 7. Decir cuántas de cada una se leyeron:

```
Reglas a partir de lo que se repite · paso 1
Skills leídas: N · Errores leídos: M · Reglas actuales: K encabezados
```

## Paso 2: leer todo junto y decidir
Las reglas actuales son cortas: se leen completas, sin filtrar por palabras. Si hay muchas skills, se agrupan por tema y cada grupo se lee junto con todas las reglas.

**Un principio entra como candidato solo si cumple las cuatro:**
1. **Aparece en dos fuentes o más.** Lo que sale en una sola se queda donde está.
2. **Cambia una conducta:** se puede escribir como «haz X» o «no hagas Y», no como «X es importante».
3. **Tiene un riesgo claro:** qué sale mal si se ignora, en una frase.
4. **No está ya en las reglas**, ni siquiera con otras palabras.

Después de leer todos los grupos, se juntan los candidatos repetidos y se vuelve a comprobar la regla de «dos fuentes o más» con todo junto.

**Veredicto de cada candidato:**

| Veredicto | Qué significa | Qué se le muestra a Gregory |
|---|---|---|
| Añadir | Va dentro de una regla que ya existe | Dónde y el texto |
| Corregir | Una regla actual está mal o se quedó corta | Dónde, por qué, antes y después |
| Sección nueva | Va en un documento que ya existe, en sección propia | Dónde y el texto |
| Regla nueva | Necesita su propio sitio | Dónde y el texto completo |
| Ya está | Lo cubre una regla, aunque con otras palabras | El motivo, en una línea |
| Muy particular | Debe quedarse en su skill o ficha | Cuál |

**Así se escribe bien:**

```
Añadir a docs/bitacora/ERRORES.md, «Lecciones activas»:
«Toda orden para la terminal de Gregory va en PowerShell, o en las dos versiones.»
Fuentes: E-0024 y la sección 7 de CLAUDE.md (2026-11-02). Riesgo: Gregory recibe un error
que no entiende y se frena su trabajo.
```

**Así no:** «Añadir una regla sobre terminales».

## Paso 3: Gregory revisa
Informe en `tablero/` con la tabla:

```
| # | Principio | Veredicto | Dónde | Seguridad (alta, media, baja) |
```

y, debajo, por cada candidato: sus fuentes, su riesgo y el texto propuesto. Gregory responde por número: **aprobar**, **cambiar** el texto o **saltar**. Lo aprobado lo aplica el agente de la sesión, citando la fecha y las fuentes.

**Nunca se cambia una regla sola. Siempre con la aprobación de Gregory.**

Al cerrar, el informe anota qué se aplicó y qué se saltó, con la fecha.

## Principios
- **Qué, no cómo:** la regla dice qué hacer; los pasos y ejemplos se quedan en las skills.
- **Enlazar de vuelta:** la regla nombra la skill o el error de donde sale.
- **Recolección completa, juicio de la IA.**
- **Freno contra lo abstracto:** el triple filtro (dos fuentes, cambia una conducta, riesgo claro) evita reglas vagas.
- La original traía dos programas para el inventario; no se copiaron. Aquí el inventario se hace con `INDICE.md`, el catálogo y una búsqueda en el repositorio.
