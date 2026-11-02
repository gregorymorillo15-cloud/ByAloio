---
name: "estudio-y-metodo:config-gc"
description: "La limpieza periódica del cerebro y de Gedo Mazo: encontrar lo que solo se ha ido sumando y ya está viejo, repetido, suelto o sin uso, y proponerlo uno por uno en un informe. Usar en la revisión semanal del cerebro, después de que entre un lote grande de skills o decisiones, o cuando Gregory pida ordenar el cerebro."
origen: "ECC (affaan-m/ECC), skill config-gc, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "ficha de Komugi (revisión semanal del cerebro), CLAUDE.md sección 7 (cada semana se buscan reglas viejas o contradictorias), D-0053 (Gedo Mazo), decisión de Gregory del 2026-11-02 que la acepta cambiada"
limites: "Solo revisa el cerebro (este repositorio) y Gedo Mazo. Nunca la carpeta de configuración de Claude de la PC, los repositorios de los proyectos ni nada fuera de este repositorio. No borra, no mueve ni renombra nada: propone en un informe y cada cosa la aprueba Gregory (nivel 1). Nunca borra historia."
escaneo: "gedo-mazo/escaneos/estudio-y-metodo/config-gc.md (2026-11-02; la original tuvo avisos altos por entrar a la carpeta de Claude; esta versión no entra)"
allowed-tools: "Read, Grep, Glob"
---

# La limpieza del cerebro

Viene de la recogida de basura de los programas: cada cierto tiempo se busca lo que ya nadie usa, lo repetido o lo vencido. La diferencia es que **aquí siempre decide una persona. Komugi nunca borra por su cuenta.**

## Cuándo
- En la revisión semanal del cerebro (domingo, antes del resumen semanal; ficha de Komugi).
- Después de que entre un lote grande (por ejemplo, decenas de skills a Gedo Mazo o varias decisiones de la web juntas): es justo cuando aparecen las repeticiones.
- Cuando Gregory pida ordenar el cerebro.

**No es para:** el código de Ego (eso es de Construcción), las conversaciones guardadas en `aloio-historial` ni los repositorios de los proyectos (esos cambios los hace el agente de cada proyecto, D-0038).

## La idea
1. **Lo que solo se suma se pudre.** Decisiones, pendientes, skills y avisos solo se agregan; sin revisión, se ponen viejos sin que nadie lo note.
2. **Poco y seguido, mejor que una gran limpieza.** Cada revisión propone un lote pequeño (unas 20 cosas como máximo).
3. **Cada tipo de cosa tiene sus señales.** No se usa la misma regla para todo.
4. **Lo viejo se marca como historia, no se borra** (criterio 3 de Netero).
5. **Un sí por cada cosa.** Nada de «¿apruebas las 15?».
6. **Queda registro:** el informe dice qué se propuso, por qué y cómo se deshace.

## Qué se revisa

| # | Qué | Dónde | Señales de que está viejo o repetido |
|---|---|---|---|
| 1 | Pendientes | `ESTADO.md` («Próximos pasos», «Decisiones pendientes», «Bloqueos») | Marcado «Resuelto» hace más de un mes y todavía en la lista; pendiente que una decisión posterior ya cerró; el mismo pendiente en dos sitios |
| 2 | Reglas | `CLAUDE.md` sección 7 y `docs/bitacora/ERRORES.md` («Lecciones activas») | Dos reglas que se contradicen; regla que una decisión nueva cambió; lección que ya no aplica |
| 3 | FALTA | Todo el cerebro | FALTA que otro documento ya responde; FALTA sin dueño |
| 4 | Enlaces | Todo el cerebro | Ruta a un documento que ya no existe o cambió de nombre (lo revisa `node scripts/indice-cerebro.js --revisar`) |
| 5 | Gedo Mazo | `gedo-mazo/CATALOGO.md`, `ORIGEN.md`, `reserva.md`, `skills/` | Skill en la tabla sin carpeta, o carpeta sin fila; dos skills que hacen lo mismo; skill que ningún agente usa (lo revisa `node scripts/revisar-gedo-mazo.js`) |
| 6 | Registro de agentes | `estudio/fichas/estado-de-construccion.md` | Agente «activo» cuya ficha cambió después de construirlo; estado que no cuadra con lo que existe en `.claude/agents/` |
| 7 | Documentos quietos | Todo el cerebro | Documentos que nadie toca hace mucho (fecha del último cambio en `git log`) y que dicen algo que ya cambió |
| 8 | Ideas a futuro | `estudio/ideas/` | Idea que ya se convirtió en proyecto o decisión y sigue como idea |

## Cómo se hace
1. **Buscar** en lo que se revisa (todo o lo que Gregory nombre). Por cada cosa: dónde está, qué tipo es, qué señal la marcó y desde cuándo.
2. **Ordenar** por seguridad: roto o suelto, primero; solo viejo, al final. Máximo unas 20 por revisión.
3. **Escribir el informe** en `tablero/`, con una tabla numerada y, por cada cosa, la prueba (cita del documento y de la decisión que la deja vieja) y el cambio exacto que se propone.
4. **Gregory decide una por una.** Puede parar cuando quiera.
5. **Lo aprobado lo aplica el agente de la sesión:** se marca como historia o se mueve a su sitio, citando la decisión. Borrar de verdad solo si Gregory lo pide expresamente.
6. **Cerrar el informe** con lo que se aprobó, lo que quedó y la fecha sugerida de la próxima revisión.

## Lo que no se hace
- **Aprobar en lote.** Una cosa, una decisión.
- **Borrar a la primera.** Lo viejo se marca como historia.
- **Creer que viejo es muerto.** Un documento quieto puede ser de temporada (impuestos, el cierre de año). La edad es una señal, no un veredicto: por eso decide Gregory.
- **Juntar dos documentos que se contradicen recortando.** Se leen los dos, se queda lo que dice la decisión más nueva y se cita.
- **Salirse del cerebro y de Gedo Mazo.** Nunca la carpeta de Claude de la PC ni otros repositorios.

## Buenas prácticas
- Revisar después de cada lote grande, no solo por calendario.
- Si dos skills se repiten, proponer quedarse con la que tiene mejor descripción de cuándo usarla.
- Los pendientes resueltos son lo que más rinde por minuto: una lista limpia se lee rápido.
- Guardar los informes de `tablero/` para siempre: «¿cuándo quitamos esto y por qué?» se pregunta más de lo que parece.

## Skills que van juntas
- `estudio-y-metodo:skill-stocktake`: juzga la *calidad* de cada skill; esta revisa si *sobra*. Primero esta, después aquella sobre lo que queda.
- `estudio-y-metodo:rules-distill`: lo que se repite en varias skills puede volverse regla.
- `estudio-y-metodo:data-governance`: un dato, un dueño, un solo lugar.
