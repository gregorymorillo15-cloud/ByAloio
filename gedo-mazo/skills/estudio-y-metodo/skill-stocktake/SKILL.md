---
name: "estudio-y-metodo:skill-stocktake"
description: "Cómo Komugi revisa la calidad de las skills de Gedo Mazo: si cada una sirve, está al día, no repite a otra y la usa algún agente, con un veredicto y su motivo. Usar cuando entra un lote de skills, en la revisión mensual de Gedo Mazo o cuando una skill parece repetida o vieja."
origen: "ECC (affaan-m/ECC), skill skill-stocktake, versión v2.2.3 (commit c05b2d66); sus programas no se copiaron"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "gedo-mazo/CATALOGO.md (la aduana), ficha de Komugi (cuida Gedo Mazo, D-0053), skills-demas-agentes.md (qué agente usa cada skill), D-0094 y D-0123 (WEB)"
limites: "Solo revisa gedo-mazo/skills/. Propone veredictos en un informe en tablero/; retirar, juntar o cambiar una skill es nivel 1 y lo aprueba Gregory. No vuelve a escanear: el escaneo es de Netero y Tengen (SkillSpector)."
escaneo: "gedo-mazo/escaneos/estudio-y-metodo/skill-stocktake.md (2026-11-02)"
allowed-tools: "Read, Grep, Glob"
---

# El inventario de Gedo Mazo

Revisa todas las skills de Gedo Mazo con una lista fija y criterio propio. Dos formas: **rápida** (solo lo que cambió desde la última revisión) y **completa**.

## Qué revisa
Solo `gedo-mazo/skills/<departamento>/<skill>/SKILL.md`. Al empezar, dice qué carpetas encontró y cuántas skills hay en cada una.

## Las dos formas

| Forma | Cuándo | Qué mira |
|---|---|---|
| Rápida | Ya hay un informe anterior en `tablero/` | Solo las skills que cambiaron desde la fecha de ese informe (`git log --since` sobre `gedo-mazo/skills/`) |
| Completa | No hay informe anterior, entró un lote grande o lo pide Gregory | Todas |

## Paso 1: inventario
Listar cada skill con su nombre, para quién es (su fila en `CATALOGO.md`), qué agentes la usan según `skills-demas-agentes.md` y las fichas, y la fecha de su último cambio.

| Skill | Agentes que la usan | Último cambio | De qué trata |
|---|---|---|---|

## Paso 2: juicio de calidad
Cada skill se revisa contra esta lista:

- [ ] ¿Repite lo que ya dice otra skill?
- [ ] ¿Repite lo que ya dice `CLAUDE.md`, una ficha o una decisión?
- [ ] ¿Sus referencias técnicas siguen vigentes (herramientas, órdenes, versiones fijas)?
- [ ] ¿La usa algún agente, o la va a usar en la fase que viene?
- [ ] ¿Tiene encabezado completo y su informe de escaneo? (lo comprueba `node scripts/revisar-gedo-mazo.js`)

Veredictos:

| Veredicto | Qué significa |
|---|---|
| Se queda | Sirve y está al día |
| Mejorar | Vale la pena, pero necesita un cambio concreto |
| Poner al día | Algo que nombra quedó viejo (comprobar en la fuente oficial) |
| Retirar | Floja, vieja o cuesta más de lo que da; pasa a `reserva.md` con su motivo |
| Juntar con [X] | Repite mucho a otra; decir con cuál y qué se pasa |

El juicio es de conjunto, no una suma de puntos. Lo que se mira:
- **Que se pueda usar:** pasos, ejemplos u órdenes que permiten actuar enseguida.
- **Que encaje:** nombre, cuándo usarla y contenido dicen lo mismo; ni muy amplia ni muy estrecha.
- **Que sea única:** su valor no lo da ya otra skill, una ficha o `CLAUDE.md`.
- **Que esté al día con ALOIO:** en español, adaptada al método y a RD (D-0111), sin versiones sin fijar.

**El motivo tiene que bastar para decidir**, sin ir a buscar nada:
- Nunca «sin cambios» a secas: repetir la prueba de fondo.
- **Retirar:** (1) qué falla, (2) qué cubre lo mismo.
  - Mal: «sobra».
  - Bien: «repite el paso 3 de `ego:knowledge-ops` (cómo buscar en tres pasos) y ningún agente la nombra en su ficha; nada propio se pierde».
- **Juntar:** con cuál y qué parte se pasa.
- **Mejorar:** qué sección cambia y cómo.
- **Se queda** (cambio solo de fecha): repetir por qué se quedó.

## Paso 3: tabla resumen

| Skill | Agentes | Veredicto | Motivo |
|---|---|---|---|

## Paso 4: qué se propone
1. **Retirar o juntar:** por cada una, qué problema hay, qué la reemplaza y qué se afecta (agentes, fichas, otras skills que la nombran).
2. **Mejorar:** el cambio y su porqué; Gregory decide si se hace.
3. **Poner al día:** el texto nuevo con la fuente consultada.

Todo va en un informe en `tablero/` con la fecha; retirar o juntar es nivel 1 y lo aprueba Gregory, una por una. Lo que se retira pasa a `reserva.md` con su motivo y su fila se quita del catálogo; nunca se pierde el informe de escaneo.

## Notas
- La revisión es igual para todas, vengan de ECC, de headcount, de Hermes o sean propias.
- Ninguna skill se retira o se junta sin el «sí» de Gregory.
- La original traía tres programas para el inventario; no se copiaron. Aquí el inventario se hace leyendo el catálogo y con `git log`, y las cuentas con código cuando hagan falta (D-0129 (WEB)).
