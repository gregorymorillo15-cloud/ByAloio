---
name: "estudio-y-metodo:bitacora-aloio"
description: "Cómo ANBU 15 (Documentador) mantiene al día la bitácora del método ALOIO en un repositorio: ESTADO.md, ERRORES.md con causa raíz, DECISIONES.md, el diario de cada sesión con su línea de agentes, la historia al cerrar una fase, la sección «Para el cerebro» y la documentación que cambió junto con el código. Usar al cerrar una tarea o una sesión, o cuando un cambio de código deja un documento viejo."
origen: "Propia de ALOIO STUDIOS (2026-11-02), escrita sobre el método ALOIO y su kit; reemplaza la parte de documentación del agente doc-updater de ECC (v2.2.3, commit c05b2d66, MIT)"
licencia: "Propia de ALOIO STUDIOS; la base doc-updater es MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "estudio/metodo-aloio/plantillas/bitacora/ (ESTADO, ERRORES, DECISIONES, historia y _PLANTILLA del diario), estudio/metodo-aloio/plantillas/claude/commands/cerrar-sesion.md, CLAUDE.md sección 9, D-0054 (línea de agentes), D-0079 (sección «Para el cerebro»), central/CLAUDE.md regla 12"
limites: "ANBU 15 escribe solo en la bitácora y la documentación del repositorio donde trabaja (docs/bitacora/, docs/PLAN.md, docs/planes/ y los LEEME del código). No toca los documentos del cerebro (estudio/, proyectos/, clientes/, ventas/, voz/, marketing/ ni el CLAUDE.md de la raíz): los propone a Komugi y a Gregory. No inventa resultados: anota lo que de verdad pasó. Un número de decisión se toma después de traer lo nuevo de GitHub."
escaneo: "gedo-mazo/escaneos/estudio-y-metodo/bitacora-aloio.md (2026-11-02)"
allowed-tools: "Read, Grep, Glob, Write, Edit"
---

# La bitácora del método ALOIO

La bitácora es la memoria del proyecto: la próxima sesión, Ego y Gregory leen ahí qué pasó. Si no está anotado, para el sistema no pasó.

## Qué va en cada lugar (`docs/bitacora/`)

| Archivo | Qué guarda | Cuándo |
|---|---|---|
| `ESTADO.md` | La foto de hoy: fase, semáforo con su motivo, qué funciona, próximos pasos, bloqueos, decisiones pendientes, riesgos, pruebas | Se reescribe al cerrar cada sesión |
| `ERRORES.md` | Cada error resuelto con su causa raíz; los no resueltos como abiertos | **En el momento** en que se resuelve |
| `DECISIONES.md` | Cada decisión con contexto, lo elegido, lo descartado y sus consecuencias | En el momento en que se toma |
| `sesiones/AAAA-MM-DD-HHMM.md` | El diario de la sesión, desde `_PLANTILLA.md` | Al cerrar |
| `historia.md` | El resumen de cada fase cerrada | Al cerrar una fase |

## Reglas
1. **Lo real, no lo deseado.** En «Verificación» va el resultado real de las pruebas, aunque fallen. Si algo no se comprobó, se dice.
2. **Un error, su causa.** No basta con «se arregló»: qué pasó, por qué y qué regla evita que se repita. Si una causa ya se repitió dos veces, se propone subirla a «Lecciones activas».
3. **Decisiones con número libre.** Antes de dar un número, traer lo nuevo de GitHub y revisar también `docs/bitacora/web/` (lección activa: un número de la web ya está ocupado). Después de anotarla, subirla enseguida.
4. **La línea de agentes** del diario (D-0054): cada agente que revisó trabajo en la sesión y su resultado, separados por «;». Ejemplo: `Kakashi: APROBADO; ANBU 5: DEVUELTO (2 hallazgos)`. Si no participó ninguno, `ninguno`. Ego la lee para el resumen diario.
5. **El plan se marca solo con pruebas.** En `docs/PLAN.md`, `[x]` únicamente para las tareas cuya prueba pasó, con la fecha de cierre al final: `- [x] tarea · AAAA-MM-DD` (D-0157, D-0161; Ego cuenta los días desde ahí). En `ESTADO.md`, las líneas «Esperando del cliente» (`qué · desde AAAA-MM-DD HH:MM`, o `nada`) y «Próximo cobro» (`hito · monto USD · AAAA-MM-DD`, o `no aplica`, o `FALTA`) se escriben siempre con esa forma. Si se cerró una fase, se comprueba su «Terminado significa» y se dice explícitamente.
6. **Documentación junto con el código.** Si un cambio cambia cómo se usa algo (una orden, una opción, una llave), el documento que lo explica se actualiza en el mismo cambio (criterio 4 de Kakashi).
7. **Lo viejo se marca como historia, no se borra.**

## «Para el cerebro» (D-0079)
Lo que el cerebro debe saber y que no es solo de este proyecto (una lección que sirve a todos, una decisión que toca a ALOIO, un dato nuevo de un cliente) va en la sección `## Para el cerebro` de `docs/bitacora/ESTADO.md`. Llega solo al cerebro en la próxima subida. ANBU 15 lo redacta claro y breve; no edita el cerebro directamente.

## Escribir para Gregory
- Español llano, sin jerga ni palabras en inglés. Los nombres de archivos y órdenes, entre comillas invertidas.
- Fechas completas (2026-11-02), nunca «ayer» ni «la semana pasada».
- Separar siempre lo que ya existe como programa, lo que se hizo a mano siguiendo una ficha y lo que solo está diseñado.
- Cada dato con su fuente (documento o decisión). Si falta, FALTA.

## Antes de entregar
- [ ] Los cinco archivos que tocaba la sesión están al día.
- [ ] Los resultados de las pruebas son los de esta sesión.
- [ ] Ninguna llave, contraseña, dirección de servidor ni dato de cliente quedó escrito.
- [ ] La línea de agentes está llena.
- [ ] Lo que el cerebro debe saber está en «Para el cerebro» o propuesto a Komugi.
