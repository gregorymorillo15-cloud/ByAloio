# Lo que cambia en el plan: todo lo decidido en la web, junto y ordenado

_Preparado en claude.ai (WEB) el 2026-11-02 a pedido de Gregory. Junta en un solo lugar las listas «Para aplicar en VS Code» de las decisiones D-0116 (WEB) a D-0148 (WEB) y los errores E-0016 (WEB) a E-0019 (WEB) (30 archivos en `docs/bitacora/web/`). No reemplaza a esos archivos: cada línea cita su decisión, y el detalle está allí._

**Cómo se usa (agente de VS Code):** aplicar en el orden de las secciones. Marcar `[x]` cada línea al aplicarla y, al final, marcar «Sí» en la tabla de `docs/bitacora/web/LEEME.md`. Lo que ya se hizo desde la web está marcado como hecho. Si una línea choca con algo que se cambió en la PC, preguntarle a Gregory antes.

---

## 0. Primero (antes de programar nada)
- [x] Copiar a `docs/bitacora/DECISIONES.md` las decisiones D-0116 (WEB) a D-0148 (WEB), con su «(WEB)» y su número (regla en `docs/bitacora/web/LEEME.md`). D-0134 (WEB), punto 4, queda resuelto por D-0139 (WEB).
- [x] Copiar a `docs/bitacora/ERRORES.md` los errores E-0016 (WEB) a E-0019 (WEB) de `errores-2026-10-31.md` y E-0020 (WEB) de `errores-2026-11-02.md` (este último explica E-0018 de la PC y la deja resuelta). Los números que choquen con los de la PC (D-0119 (WEB), D-0120 (WEB), E-0016 a E-0018 (WEB)) reciben el siguiente libre y se anota el viejo (regla de Gregory del 2026-11-02).
- [x] `CLAUDE.md` del cerebro, sección 7 y reglas:
  - «(10-31) Terminó la etapa de agregar revisiones; ahora construir la primera versión y probarla con trabajo real» (D-0135 (WEB)).
  - «Todo se construye listo para ISO 27001, 42001 y 27701 (mapa en `estudio/cumplimiento-iso.md`); nunca decir "certificado" sin certificado» (D-0145 (WEB)).
  - Las preferencias nuevas del diario `docs/bitacora/sesiones/2026-10-31-2118-web.md`.
- [ ] **Kit del método v1 → v1.1** (hecho en la PC como **v3**, D-0152; falta subir `REGULARIZAR-METODO-ALOIO.md` a los proyectos con el «sí» de Gregory) (D-0137 (WEB), D-0141 (WEB), D-0145 (WEB)): el paso 6b de `iniciar-sesion.md` (ya en la plantilla), `AGENTS.md` y `GEMINI.md` (ya en la plantilla y en los cuatro proyectos), y la plantilla `cumplimiento-iso.md` (ya creada). Falta: subir la versión, actualizar `docs/metodo-aloio/README.md` y dejar `REGULARIZAR-METODO-ALOIO.md` en cada proyecto.
- [x] `docs/bitacora/ESTADO.md` (D-0125, D-0128, D-0131, D-0132, D-0135 (WEB)): etapa de revisiones cerrada y foco en Ego v1, probado con Best Vacations Tours, J-ROD y ADJUDICADO; ideas a futuro con enlace a `estudio/ideas/` (Kage Bunshin, Domvicio con su pregunta legal, ALOIO Academy, auditoría de agentes, preparación ISO); CASBI en la tabla de proyectos y en «Decisiones pendientes» («reencauzar»); Freqtrade como decisión pendiente de Gregory.

## 1. `docs/PLAN.md`

### Reglas generales (tabla de piezas)
- [ ] Los agentes siguen en papel hasta tener una tarea real; la primera vez que una tarea los necesita se construyen con la **receta fija**: ficha al archivo de agentes, skills por SkillSpector, examen de 3 a 5 preguntas, marcar «activo» en `estudio/fichas/estado-de-construccion.md`, avisar a Gregory. Lo aprueba Kakashi (nivel 2). Una vez activos, se quedan (D-0134, D-0135, D-0136, D-0137 (WEB)).
- [ ] En Construcción, **un solo ANBU escribe el código**; los demás revisan o leen (D-0140 (WEB)).

### Gedo Mazo (pieza 0)
- [ ] Crear `gedo-mazo/falsas-alarmas.md` y agregar al paso 2 de la aduana de `CATALOGO.md`: «comparar contra `falsas-alarmas.md`; la línea roja va siempre a Gojo» (D-0123 (WEB)).
- [ ] Antes de escanear los borradores de `gedo-mazo/borradores/web-2026-10-31/`: agregarles `allowed-tools` en el encabezado (D-0123 (WEB)); completar `memoria-de-agente` con sus tres capas (D-0126 (WEB)) y `reporte-sin-adivinar` con el ejemplo de citas exactas (D-0128 (WEB)).
- [ ] Pasar por la aduana los borradores de la web (13, más `radar-de-ideas`) y moverlos a `gedo-mazo/skills/<departamento>/<skill>/`; entrar es nivel 1 (D-0122, D-0124, D-0125 (WEB)).
- [ ] Escribir en borradores y pasar por la aduana: `estudio-y-metodo:leer-documentos` (anydoc, D-0138 (WEB)); `estudio-y-metodo:glosario`, `estudio-y-metodo:explicamelo-otra-vez`, `construccion:asistente-paso-a-paso` (Windows) y `construccion:buscar-fallas-dificiles` (D-0130 (WEB)).
- [ ] Orkas: escanear la primera tanda de 12 skills y después `video-craft`, y llevarlas a Gregory en el lote (D-0127 (WEB)).
- [ ] Cambiar skills que ya entraron (vuelven a pasar por la aduana): `ego/cost-aware-llm-pipeline` (paso «estimar antes de gastar», D-0126 (WEB)) y `ego/decision-questionnaire` (dos ideas del punto 5, D-0130 (WEB)).
- [ ] `gedo-mazo/ORIGEN.md` y `gedo-mazo/licencias/`: `mattpocock/skills` (MIT, commit 4ae2317) y Orkas (MIT, commit 53894cf) (D-0127, D-0130 (WEB)).
- [ ] `gedo-mazo/reserva.md`: copiar todas las filas de `gedo-mazo/borradores/web-2026-10-31/reserva-web.md` (incluye Lightpanda, OpenBot, Agent Beacon y Graphify; D-0121, D-0130, D-0144, D-0146 (WEB)).

### En Claude Code desde la PC (no esperan a Ego)
- [ ] **Revisar el código de IA ya programado** (D-0129 (WEB), sección 5A, pasos 1 a 6): `ai_models` de `central/`, lo que registra `central/ego/db.py`, §2.10 de la especificación, el respaldo de modelos de Pixel Fund y las llamadas a la IA en los proyectos.
- [ ] `scripts/indice-cerebro.js`: agregar la lista de títulos de los documentos largos, sin IA, con su prueba (D-0133 (WEB)).
- [ ] Crear `estudio/aprendizaje/ciclos.md` con su plantilla; primer tema: «no reutilizar un campo para dos cosas distintas» (D-0124 (WEB)).
- [ ] Confirmar si la PC de CERTV tiene Git Bash (D-0130 (WEB)).
- [ ] Pruebas en ADJUDICADO (las aplica su agente; ver sección 6): anydoc con 3 pliegos (D-0138 (WEB)) y Graphify con el código (D-0146 (WEB)).

### Ego v1
- [ ] **Fase 1, primera tarea:** construir ANBU 1, 4, 5, 9 y 15 con la receta (D-0137 (WEB)).
- [ ] **Fase 1:** los documentos que no son Markdown se leen convertidos con anydoc (D-0138 (WEB)); la búsqueda puede limitarse a una carpeta (D-0133 (WEB)).
- [ ] **Antes de la fase en que Ego responde preguntas (fase 4):** el **examen de Ego**: unas 20 preguntas reales sacadas del cerebro, revisor con IA de 0 a 1 con aprobado o reprobado, y revisión de Gregory; incluye preguntas sobre algo dicho antes de un resumen. Se pasa antes de cambiar modelo, instrucciones o personalidad (D-0134, D-0139, D-0140 (WEB)).
- [ ] **Fase 4:** estimar antes de gastar (D-0126 (WEB), punto 1); modelo según la tarea, con la regla de la calidad primero (D-0129 (WEB)); resumen de conversaciones largas con lo importante pasado antes a `tablero/ego/por-pasar-al-cerebro.md` (D-0139 (WEB)); resultados grandes a un archivo y freno contra vueltas en círculo (D-0139 (WEB)); avisos de madurez y de hallazgo de ideas a futuro en el resumen diario (D-0125 (WEB)); avisos de lo que las reglas para robots dejaron fuera (D-0143 (WEB)).
- [ ] **Fase 5b:** el punto 2 de D-0126 (WEB).
- [ ] **Fase 6 (servidor):** contratar el servidor pequeño aparte para Obscura (nivel 1, gasto) y la prueba de Obscura y Lightpanda con las cinco tareas de D-0121 (WEB); Obscura siempre con `--stealth` y `--obey-robots` (D-0121, D-0142, D-0143 (WEB)).
- [ ] Ubicar en sus entregas los puntos 1, 2, 4 y 6 de D-0119 (WEB) (incidentes al jefe, vigilante sin IA, personalidad en archivo, equipo desde archivo).

### Ego v2 y siguientes
- [ ] Ego compara cada encargo con las fichas y construye el agente que esté en papel (D-0136 (WEB)).
- [ ] Encargos con cuatro partes (objetivo, cómo se entrega, herramientas y fuentes, hasta dónde llega) y esfuerzo según lo que se pide (D-0140 (WEB)).
- [ ] `/iniciar-sesion` del cerebro, cuando Ego funcione: revisar `tablero/ego/por-pasar-al-cerebro.md` (D-0139 (WEB)).

### Cumplimiento ISO (bloque nuevo)
- [ ] Las 12 piezas de `estudio/cumplimiento-iso.md`, empezando por las que también pide la DGII: 2 (políticas), 7 (continuidad) y 8 (datos personales) (D-0145 (WEB)).
- [ ] **Antes del primer cliente:** las políticas de prioridad 1 (seguridad, uso de IA, continuidad, privacidad pública, encargado de tratamiento, términos, diagnóstico y confidencialidad), las legales revisadas por un abogado dominicano (D-0147 (WEB)).

## 2. `docs/especificacion/ego-v1.md`
- [ ] **Seguridad (§3):** confirmar que trae la puerta única, la aprobación sellada, las cuatro respuestas, «quién lo inició», el sobre de contenido de afuera, las claves fuera de la conversación y los límites de tareas programadas (D-0116, D-0117, D-0118 (WEB)); el modo sigiloso de Obscura sin aprobación (D-0143 (WEB)). **FALTA decidir:** el plazo de guardado del registro (D-0116 (WEB), punto 12).
- [ ] **Memoria (§2.7):** búsqueda en tres pasos, etiqueta «privado», recuerdos con número y tipo (D-0120 (WEB)); memoria en archivos legibles (D-0119 (WEB), punto 3); skills `memoria-de-agente`, `busqueda-en-tres-pasos`, `datos-privados`, `sobre-de-contenido-externo` (D-0122 (WEB)).
- [ ] **Búsqueda (§2.9):** limitada a una carpeta (D-0133 (WEB)).
- [ ] **Conversaciones largas (§2.10):** las seis reglas de D-0139 (WEB) y que lo de clientes, decisiones, montos y fechas no se comprime (D-0129 (WEB)).
- [ ] **Lectura (§2.1):** documentos convertidos con anydoc (D-0138 (WEB)).
- [ ] **Comprobaciones (§6):** el examen de Ego (D-0134, D-0140 (WEB)).
- [ ] **Bandeja:** las dos líneas del punto 4 de D-0130 (WEB) en cada pedido de nivel 1.
- [ ] **Inventario de sistemas de IA** (pieza 4 del mapa ISO) desde el registro de construcción (D-0145 (WEB)).
- [ ] `central/CLAUDE.md`: errores que dicen qué hacer (D-0134 (WEB)).

## 3. Fichas (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/`)
| Agente | Qué se agrega | Decisión |
| --- | --- | --- |
| Ego | Puntos 2 y 4 de D-0130 | D-0130 |
| Los ocho jefes | Incidentes al jefe; forma de reportar en cuatro categorías | D-0119, D-0116 |
| Kakashi | Aprueba construir agentes con la receta; un solo ANBU escribe; consultar `ERRORES.md` antes de actuar; puntos 2, 3 y 4 de D-0130; punto 6 de D-0119 | D-0136, D-0140, D-0133, D-0130, D-0119 |
| Regla común de Construcción | Leer documentos con anydoc; un solo ANBU escribe; consultar `ERRORES.md` | D-0138, D-0140, D-0133 |
| ANBU 2 y ANBU 3 | Graphify en prueba | D-0146 |
| ANBU 12 / ANBU 15 | Punto 6 / punto 3 de D-0130 | D-0130 |
| ANBU 14 | Lightpanda u Obscura; SEO y GEO de Orkas; idea 3 de ziwei | D-0121, D-0142, D-0127, D-0128 |
| Netero | Dueño del examen, del ciclo de aprendizaje y de la lista de falsas alarmas; auditoría interna, inventario de IA y objetivos (ISO); terminal; idea 3 de Claude-Mem; punto 6 de D-0119 | D-0134, D-0124, D-0123, D-0145, D-0117, D-0120, D-0119 |
| Komugi | Títulos en el índice; anydoc; glosario; memoria (idea 1); radar; inventario de activos (ISO); punto 6 de D-0119 | D-0133, D-0138, D-0130, D-0120, D-0125, D-0145, D-0119 |
| Kite | Dueño del radar de ideas y de las vigilancias de Hermes y del blog de Anthropic; Lightpanda u Obscura; búsqueda por carpeta; anydoc; ayuda en el ciclo | D-0125, D-0140, D-0121, D-0142, D-0133, D-0138, D-0124 |
| Neji | Radar de ideas; Lightpanda u Obscura; SEO y GEO de Orkas | D-0125, D-0121, D-0142, D-0127 |
| Nobara, Ijichi, Beans | Lightpanda u Obscura (Ijichi: también forma de reportar) | D-0121, D-0142, D-0116 |
| Sakura | Lightpanda u Obscura; anydoc; SEO y GEO; hallazgos con texto fijo; punto 5 de D-0130; etiqueta «privado» | D-0121, D-0142, D-0138, D-0127, D-0128, D-0130, D-0120 |
| Shikamaru | anydoc; etiqueta «privado» | D-0138, D-0120 |
| Hinata | Etiqueta «privado»; memoria en archivos | D-0120, D-0119 |
| Gon y Shoko | Búsqueda por carpeta; memoria en archivos; búsqueda en tres pasos | D-0133, D-0119, D-0120 |
| Jiraiya y Sai | Ciclos cerrados como evidencia de venta (Sai: también recrear video de Orkas) | D-0124, D-0127 |
| Nanami y Mei Mei | Etiqueta «privado» (Mei Mei: también forma de reportar) | D-0120, D-0116 |
| Kurapika | Dueño de las políticas y de piezas ISO; idea 3 de Claude-Mem | D-0147, D-0145, D-0120 |
| Cheadle | Licencia de Lightpanda; forma de reportar; contratos y encargado de tratamiento | D-0121, D-0116, D-0145, D-0147 |
| Gojo | Línea roja de SkillSpector; lee el registro de la puerta única y de las cajas; riesgos y continuidad (ISO); idea 3 de Claude-Mem; auditoría de agentes como servicio futuro | D-0123, D-0116, D-0145, D-0120, D-0144 |
| Maki | Lightpanda u Obscura; terminal; auditoría de agentes como servicio futuro | D-0121, D-0142, D-0117, D-0144 |
| Tengen | Comprobar que Lightpanda u Obscura no envían datos; vigilante sin IA; medición de falsas alarmas; terminal; revisa la etiqueta «privado»; continuidad (ISO) | D-0121, D-0142, D-0119, D-0123, D-0117, D-0120, D-0145 |
| Ging | Casos de Desmonte: Hermes, OpenBot, OpenMausBot, Claude-Mem, ziwei-doushu y OpenViking (cerrado por licencia); Graphify en prueba; Obscura con sigilo fijo | D-0116, D-0119, D-0120, D-0128, D-0133, D-0146, D-0143 |
| Dwun y Razor | Obscura con sigilo fijo; terminal (Dwun: también Graphify) | D-0143, D-0117, D-0146 |

**Nota sobre Obscura (D-0142 y D-0143 (WEB)):** las cuatro preguntas del modo sigiloso **quedaron sin efecto**; en las fichas va solo la regla del punto 5 de D-0143 (informar lo que las reglas para robots dejaron fuera y proponer alternativas).

## 4. Otros documentos del cerebro
- [ ] `estudio/fichas/README.md`: enlazar `estudio/fichas/estado-de-construccion.md` (D-0136, D-0137 (WEB)).
- [ ] `estudio/metodologia.md`: la regla de buscar en las fichas quién hace cada tarea y si está construido (D-0136 (WEB)); la plantilla ISO en cada proyecto (D-0145 (WEB)).
- [ ] `estudio/plan-sistema-aloio.md`: sección de ideas a futuro (D-0125 (WEB)); las dos vigilancias semanales activas, Hermes y el blog de Anthropic (D-0140 (WEB)); el bloque ISO (D-0145, D-0147 (WEB)).
- [ ] `estudio/servicios-y-precios.md`: el ciclo de aprendizaje como diferenciador (D-0124 (WEB)); páginas hechas con datos y plantillas con reglas (D-0128 (WEB)); auditoría de agentes de IA (D-0144 (WEB)); preparación ISO (D-0145 (WEB)). Precios: FALTA.
- [ ] `estudio/costos-fijos.md`: el servidor de Obscura cuando se contrate (D-0143 (WEB)).
- [ ] Revisar si CASBI tiene repositorio y si debe entrar al cerebro en vivo (D-0128 (WEB)).
- [ ] `gedo-mazo/reserva.md`: Soup, en espera hasta que se retome la idea de modelos propios (D-0148 (WEB)). No cambia `docs/PLAN.md` ni la especificación de Ego.

## 5. Ya hecho desde la web (solo comprobar)
- `estudio/fichas/estado-de-construccion.md`; pasos 3b y 6b de `/iniciar-sesion` (cerebro y plantilla del kit) (D-0137 (WEB)).
- `AGENTS.md` y `GEMINI.md` en el cerebro, la plantilla y los cuatro proyectos (D-0141 (WEB)).
- `estudio/cumplimiento-iso.md` (con la lista de políticas), la plantilla `cumplimiento-iso.md` y las ideas nuevas en `estudio/ideas/` (D-0132, D-0144, D-0145, D-0147 (WEB)), incluida `modelos-propios.md` (D-0148 (WEB)).
- Tarea programada semanal del blog de Anthropic (D-0140 (WEB)).

## 6. En los otros proyectos (los aplica el agente de cada uno)
- **ADJUDICADO:** notas en `docs/bitacora/del-cerebro/`: prueba de anydoc con 3 pliegos (D-0138 (WEB)) y prueba de Graphify con el código (D-0146 (WEB)).
- **Pixel Fund:** sala de Freqtrade como decisión abierta en `docs/09-decisiones-abiertas.md` y en su `ESTADO.md`; las ideas del punto 4 en el plan del fondo (la 2 va con E-0034) (D-0131 (WEB)).
- **Reels Studio:** proponer la comparación de Orkas con `desmontar-referencia` (D-0127 (WEB)).
- **Todos:** traer la versión 1.1 del kit cuando llegue `REGULARIZAR-METODO-ALOIO.md` (sección 0).

## 7. Lo que espera una decisión de Gregory
- Plazo de guardado del registro de acciones (D-0116 (WEB), punto 12).
- Monto desde el que Ego pregunta antes de gastar (D-0126 (WEB)).
- Lista de modelos con sus precios para la configuración, de la lista oficial vigente (D-0129 (WEB)).
- Sala de Freqtrade: aprobar o no, qué exchange y cuánto dura la simulación; si se analiza Qlib (D-0131 (WEB)).
- Los tres límites de Obscura: cuentas ajenas, muros de pago y captchas (D-0143 (WEB)).
- Si lo nuevo que aparezca se anota en `estudio/ideas/para-despues.md` sin revisarlo (D-0135 (WEB)).
- Nombres de las ideas nuevas (auditoría de agentes, preparación ISO) y de Kage Bunshin.
- Domvicio: qué juegos, dinero real o fichas, para quién y dónde está lo avanzado (D-0132 (WEB)).
