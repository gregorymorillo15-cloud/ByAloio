# Índice del cerebro de ALOIO

Mapa de todo el cerebro, rehecho por `scripts/indice-cerebro.js` (no se edita a mano; D-0083).
**Cómo se usa (agentes y personas):** lee este índice, elige los documentos que tu pregunta necesita, ábrelos y sigue sus enlaces solo si hace falta. No leas el cerebro entero. El estado de cada proyecto, al momento, está en la rama `estado-vivo` (`proyectos/<proyecto>/ESTADO.md`, D-0079).

516 documentos. Entre paréntesis: cuántos documentos lo citan; «FALTA» cuenta los datos por completar.

## (raíz)
- `AGENTS.md` (19) · **Instrucciones para agentes de IA (Codex, Cursor, Gemini CLI y otros)** · Este repositorio es de ALOIO STUDIOS. Las instrucciones completas están en CLAUDE.md, en esta misma carpeta: léelo entero antes de hacer nada y síguelo como si…
  → `CLAUDE.md`, `.claude/commands/iniciar-sesion.md`, `.claude/commands/cerrar-sesion.md`
- `CLAUDE.md` (98) · FALTA 2 · **ALOIO · el cerebro** · Archivo principal del cerebro de ALOIO STUDIOS. Aquí van las reglas y lo que se usa en casi todas las sesiones; el detalle vive en sus documentos y se encuentr…
  → `clientes/criterios-de-aceptacion.md`, `estudio/empresa.md`, `estudio/servicios-y-precios.md`, `estudio/costos-fijos.md`, `estudio/formalizacion.md`, `estudio/organigrama-empresa.md`, `estudio/ego.md`, `ventas/objeciones.md`, `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/cumplimiento-iso.md`, `estudio/plan-sistema-aloio.md`, `docs/PLAN.md`, `estudio/metodologia.md`, `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `docs/bitacora/ERRORES.md`, `docs/bitacora/historia.md`, `estudio/capacidades.md`
- `GEMINI.md` (13) · **Instrucciones para Gemini CLI** · Gemini CLI carga este archivo y, con las dos líneas de abajo, también las instrucciones del proyecto. No copies aquí su contenido: se mantiene en CLAUDE.md (la…
  → `CLAUDE.md`, `AGENTS.md`
- `README.md` (1) · FALTA 1 · **ALOIO HQ** · Repositorio central y privado de ALOIO STUDIOS (la firma de sus soluciones es «by Aloio»): el cerebro del estudio y el control de todos sus proyectos.
  → `CLAUDE.md`

## .claude
- `.claude/agents/anbu-1-planificador.md` (1) · FALTA 1 · **ANBU 1 · Planificador** · name: anbu-1-planificador
  → `CLAUDE.md`, `central/CLAUDE.md`, `docs/PLAN.md`, `docs/especificacion/ego-v1.md`, `gedo-mazo/skills/construccion/blueprint/SKILL.md`, `gedo-mazo/skills/construccion/search-first/SKILL.md`
- `.claude/agents/anbu-10-cazador-de-fallas-silenciosas.md` (1) · **ANBU 10 · Cazador de fallas silenciosas** · name: anbu-10-cazador-de-fallas-silenciosas
  → `CLAUDE.md`, `gedo-mazo/skills/construccion/error-handling/SKILL.md`, `gedo-mazo/skills/construccion/loop-design-check/SKILL.md`, `gedo-mazo/skills/construccion/agent-introspection-debugging/SKILL.md`, `gedo-mazo/skills/construccion/click-path-audit/SKILL.md`
- `.claude/agents/anbu-12-resolvedor-de-errores.md` (1) · **ANBU 12 · Resolvedor de errores** · name: anbu-12-resolvedor-de-errores
  → `CLAUDE.md`, `gedo-mazo/skills/construccion/systematic-debugging/SKILL.md`, `gedo-mazo/skills/construccion/error-handling/SKILL.md`, `gedo-mazo/skills/construccion/python-debugpy/SKILL.md`, `gedo-mazo/skills/construccion/node-inspect-debugger/SKILL.md`
- `.claude/agents/anbu-13-probador-web.md` (1) · **ANBU 13 · Probador web** · name: anbu-13-probador-web
  → `CLAUDE.md`, `gedo-mazo/skills/construccion/e2e-testing/SKILL.md`, `gedo-mazo/skills/construccion/browser-qa/SKILL.md`, `gedo-mazo/skills/construccion/dogfood/SKILL.md`, `gedo-mazo/skills/construccion/adversarial-ux-test/SKILL.md`, `gedo-mazo/skills/construccion/accessibility/SKILL.md`
- `.claude/agents/anbu-15-documentador.md` (0) · FALTA 1 · **ANBU 15 · Documentador** · name: anbu-15-documentador
  → `CLAUDE.md`, `central/CLAUDE.md`, `gedo-mazo/skills/estudio-y-metodo/bitacora-aloio/SKILL.md`, `estudio/metodo-aloio/plantillas/claude/commands/cerrar-sesion.md`, `docs/PLAN.md`
- `.claude/agents/anbu-2-arquitecto.md` (1) · FALTA 2 · **ANBU 2 · Arquitecto** · name: anbu-2-arquitecto
  → `CLAUDE.md`, `gedo-mazo/skills/construccion/solution-architecture/SKILL.md`, `gedo-mazo/skills/construccion/contract-first/SKILL.md`, `gedo-mazo/skills/construccion/hexagonal-architecture/SKILL.md`, `gedo-mazo/skills/construccion/agentic-engineering/SKILL.md`, `gedo-mazo/skills/construccion/agent-harness-construction/SKILL.md`, `gedo-mazo/skills/construccion/prompt-caching-strategy/SKILL.md`, `gedo-mazo/skills/construccion/spike/SKILL.md`, `gedo-mazo/skills/ego/cost-aware-llm-pipeline/SKILL.md`, `docs/bitacora/DECISIONES.md`
- `.claude/agents/anbu-4-guia-de-pruebas.md` (1) · FALTA 2 · **ANBU 4 · Guía de pruebas** · name: anbu-4-guia-de-pruebas
  → `CLAUDE.md`, `central/CLAUDE.md`, `gedo-mazo/skills/construccion/tdd-workflow/SKILL.md`, `gedo-mazo/skills/construccion/python-testing/SKILL.md`, `gedo-mazo/skills/construccion/ai-regression-testing/SKILL.md`, `gedo-mazo/skills/construccion/eval-harness/SKILL.md`, `gedo-mazo/skills/construccion/react-testing/SKILL.md`
- `.claude/agents/anbu-5-revisor-python.md` (1) · FALTA 1 · **ANBU 5 · Revisor de Python** · name: anbu-5-revisor-python
  → `CLAUDE.md`, `central/CLAUDE.md`, `gedo-mazo/skills/construccion/python-patterns/SKILL.md`, `gedo-mazo/skills/construccion/error-handling/SKILL.md`
- `.claude/agents/anbu-7-revisor-web.md` (1) · FALTA 1 · **ANBU 7 · Revisor web** · name: anbu-7-revisor-web
  → `CLAUDE.md`, `gedo-mazo/skills/construccion/react-patterns/SKILL.md`, `gedo-mazo/skills/construccion/frontend-patterns/SKILL.md`, `gedo-mazo/skills/construccion/accessibility/SKILL.md`, `gedo-mazo/skills/construccion/react-performance/SKILL.md`, `gedo-mazo/skills/construccion/vite-patterns/SKILL.md`, `gedo-mazo/skills/construccion/frontend-design-direction/SKILL.md`, `gedo-mazo/skills/construccion/make-interfaces-feel-better/SKILL.md`, `gedo-mazo/skills/construccion/design-system/SKILL.md`
- `.claude/agents/anbu-8-revisor-de-base-de-datos.md` (1) · FALTA 1 · **ANBU 8 · Revisor de base de datos** · name: anbu-8-revisor-de-base-de-datos
  → `CLAUDE.md`, `gedo-mazo/skills/construccion/sqlite-patterns/SKILL.md`, `gedo-mazo/skills/construccion/database-migrations/SKILL.md`, `gedo-mazo/skills/construccion/postgres-patterns/SKILL.md`
- `.claude/agents/anbu-9-revisor-seguridad.md` (0) · **ANBU 9 · Revisor de seguridad** · name: anbu-9-revisor-seguridad
  → `CLAUDE.md`, `central/CLAUDE.md`, `gedo-mazo/skills/construccion/security-review/SKILL.md`, `gedo-mazo/skills/construccion/agent-security-hardening/SKILL.md`
- `.claude/agents/dwun-desmontador.md` (1) · **Dwun · Desmontador** · name: dwun-desmontador
  → `CLAUDE.md`, `gedo-mazo/skills/desmonte/desmonte-en-limpio/SKILL.md`, `gedo-mazo/skills/desmonte/codebase-onboarding/SKILL.md`, `gedo-mazo/skills/construccion/search-first/SKILL.md`
- `.claude/agents/ging.md` (1) · FALTA 2 · **Ging · Jefe de Desmonte** · description: "Ging, jefe de Desmonte de ALOIO. Usar ante cualquier pedido de tomar algo de otra herramienta o de rehacer una herramienta ajena (por ejemplo, la…
  → `CLAUDE.md`, `gedo-mazo/skills/desmonte/desmonte-en-limpio/SKILL.md`, `gedo-mazo/skills/construccion/search-first/SKILL.md`, `gedo-mazo/skills/construccion/verification-loop/SKILL.md`, `gedo-mazo/skills/construccion/santa-method/SKILL.md`
- `.claude/agents/kakashi.md` (4) · FALTA 1 · **Kakashi · Jefe de Construcción** · description: "Kakashi, jefe de Construcción de ALOIO. Usar al final de cada tarea de código para aprobar o devolver el cambio con sus cinco criterios (comproba…
  → `CLAUDE.md`, `central/CLAUDE.md`, `gedo-mazo/skills/construccion/verification-loop/SKILL.md`, `gedo-mazo/skills/construccion/santa-method/SKILL.md`, `gedo-mazo/skills/construccion/conventional-commit-review/SKILL.md`, `estudio/fichas/examenes/REGLAS.md`, `estudio/fichas/estado-de-construccion.md`
- `.claude/agents/komugi.md` (4) · FALTA 3 · **Komugi · Memoria del cerebro** · description: "Komugi, Memoria del cerebro de ALOIO (departamento de Estudio y método, jefe Netero). Usar para llevar una decisión aprobada a los documentos del…
  → `CLAUDE.md`, `estudio/capacidades.md`, `gedo-mazo/CATALOGO.md`, `gedo-mazo/skills/estudio-y-metodo/growth-log/SKILL.md`, `gedo-mazo/skills/estudio-y-metodo/config-gc/SKILL.md`, `gedo-mazo/skills/estudio-y-metodo/skill-stocktake/SKILL.md`, `gedo-mazo/skills/estudio-y-metodo/rules-distill/SKILL.md`, `gedo-mazo/skills/estudio-y-metodo/context-and-decisions/SKILL.md`, `gedo-mazo/skills/estudio-y-metodo/data-governance/SKILL.md`, `docs/bitacora/DECISIONES.md`
- `.claude/commands/cerrar-sesion.md` (6) · **cerrar-sesion** · description: Cierra la sesión guardando memoria, errores, decisiones y estado (método ALOIO)
  → `docs/bitacora/ERRORES.md`, `docs/bitacora/DECISIONES.md`, `estudio/plan-sistema-aloio.md`, `docs/PLAN.md`, `docs/bitacora/historia.md`, `docs/bitacora/ESTADO.md`, `docs/bitacora/estado-detalle.md`
- `.claude/commands/iniciar-sesion.md` (7) · **iniciar-sesion** · description: Inicia una sesión de trabajo con el método ALOIO
  → `docs/metodo-aloio/README.md`, `docs/bitacora/web/LEEME.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`, `docs/bitacora/ERRORES.md`, `estudio/plan-sistema-aloio.md`, `docs/PLAN.md`, `estudio/fichas/estado-de-construccion.md`, `estudio/fichas/examenes/REGLAS.md`

## central
- `central/CLAUDE.md` (29) · **central/ · el código de la central de ALOIO** · Aquí se construye Ego (y después la bandeja, los agentes y la oficina). Las reglas del CLAUDE.md de la raíz siguen valiendo; estas se suman cuando se trabaja e…
  → `CLAUDE.md`, `docs/especificacion/ego-v1.md`, `docs/PLAN.md`, `docs/bitacora/DECISIONES.md`
- `central/THIRD_PARTY_NOTICES.md` (5) · **Avisos de licencia de terceros** · Código de otros proyectos copiado dentro de central/, con su licencia, el archivo y la versión de donde salió (especificación §3, D-0081).
- `central/ego/personalidad.md` (4) · FALTA 3 · **Personalidad de Ego** · Aprobado por Gregory el 2026-10-30, por ahora (D-0114). Cambiar este archivo es nivel 1: lo aprueba Gregory (especificación §2.11). Sale de D-0063 y D-0101, si…
- `central/oficina/cerebro/LEEME.md` (3) · FALTA 7 · **El cerebro con la araña** · Página animada donde los documentos de este repositorio forman un cerebro de puntos y la araña lo recorre leyendo, uniendo enlaces y marcando los FALTA. Aspect…
  → `estudio/referencias/arana-cerebro.md`, `CLAUDE.md`
- `central/oficina/edificio/LEEME.md` (3) · **La central de ALOIO · el edificio** · Maqueta 3D del edificio de la oficina, vista desde arriba con paredes bajas. Diseño y reparto de salas: docs/especificacion/oficina-3d.md. Aspecto aprobado por…
  → `docs/especificacion/oficina-3d.md`
- `central/oficina/personajes/LEEME.md` (6) · **Personajes de la oficina · los seis jefes** · Aspecto gráfico de los agentes jefe de la oficina 3D de ALOIO, aprobado por Gregory el 2026-10-28 (D-0059). Los apodos son de anime (D-0056); cada personaje es…
  → `docs/especificacion/oficina-3d.md`
- `central/tests/casos/cerebro/CLAUDE.md` (1) · **Cerebro de prueba de Ego** · Copia de mentira, solo para las pruebas de las metas (fase 2, paso 9). La línea de metas está copiada tal cual del CLAUDE.md real del cerebro (sección 2).
  → `CLAUDE.md`
- `central/tests/casos/cerebro/clientes/README.md` (1) · **Clientes (de mentira, para las pruebas de Ego)** · Nombres y montos inventados; no son clientes reales. Forma de la tabla según D-0157, punto 5.
- `central/tests/casos/vivo/proyectos/cliente-al-dia/ESTADO.md` (0) · **Estado del proyecto** · Última actualización: 2026-11-02 18:30 · por: cierre de sesión de Claude Code
  → `docs/PLAN.md`
- `central/tests/casos/vivo/proyectos/cliente-al-dia/LEEME.md` (0) · **Por qué da lo que da · cliente-al-dia** · Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.
- `central/tests/casos/vivo/proyectos/cliente-al-dia/PLAN.md` (0) · **Plan del proyecto** · Caso de prueba de Ego (inventado): reservas en línea para la Repostería Dulce Ejemplo.
- `central/tests/casos/vivo/proyectos/cliente-al-dia/vivo.md` (0) · **cliente-al-dia · estado en vivo** · - Último aviso: 2026-11-02 18:35 -0400
- `central/tests/casos/vivo/proyectos/cliente-quieto/ESTADO.md` (0) · **Estado del proyecto** · Última actualización: 2026-11-01 11:10 · por: cierre de sesión de Claude Code
  → `docs/PLAN.md`
- `central/tests/casos/vivo/proyectos/cliente-quieto/LEEME.md` (0) · **Por qué da lo que da · cliente-quieto** · Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.
- `central/tests/casos/vivo/proyectos/cliente-quieto/PLAN.md` (0) · **Plan del proyecto** · Caso de prueba de Ego (inventado): inventario para la Ferretería Tornillo Ejemplo.
- `central/tests/casos/vivo/proyectos/cliente-quieto/vivo.md` (0) · **cliente-quieto · estado en vivo** · - Último aviso: 2026-11-01 11:15 -0400
- `central/tests/casos/vivo/proyectos/fechas-raras/ESTADO.md` (0) · FALTA 1 · **Estado del proyecto** · Última actualización: 2026-11-01 11:00 · por: cierre de sesión de Claude Code
  → `docs/PLAN.md`
- `central/tests/casos/vivo/proyectos/fechas-raras/LEEME.md` (0) · FALTA 2 · **Por qué da lo que da · fechas-raras** · Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.
  → `docs/PLAN.md`
- `central/tests/casos/vivo/proyectos/fechas-raras/PLAN.md` (0) · **Plan del proyecto** · Caso de prueba de Ego (inventado): cotizador para la Mueblería Caoba Ejemplo.
- `central/tests/casos/vivo/proyectos/fechas-raras/vivo.md` (0) · **fechas-raras · estado en vivo** · - Último aviso: 2026-11-01 11:05 -0400
- `central/tests/casos/vivo/proyectos/propio-hueco/ESTADO.md` (0) · **Estado del proyecto** · Última actualización: 2026-11-03 20:00 · por: cierre de sesión de Claude Code
  → `docs/PLAN.md`
- `central/tests/casos/vivo/proyectos/propio-hueco/LEEME.md` (0) · **Por qué da lo que da · propio-hueco** · Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.
- `central/tests/casos/vivo/proyectos/propio-hueco/PLAN.md` (0) · **Plan del proyecto** · Caso de prueba de Ego (inventado): un producto propio de recordatorios.
- `central/tests/casos/vivo/proyectos/propio-hueco/vivo.md` (0) · **propio-hueco · estado en vivo** · - Último aviso: 2026-11-03 20:05 -0400
- `central/tests/casos/vivo/proyectos/propio-vueltas/ESTADO.md` (0) · **Estado del proyecto** · Última actualización: 2026-11-04 12:00 · por: cierre de sesión de Claude Code
  → `docs/PLAN.md`
- `central/tests/casos/vivo/proyectos/propio-vueltas/LEEME.md` (0) · **Por qué da lo que da · propio-vueltas** · Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.
- `central/tests/casos/vivo/proyectos/propio-vueltas/PLAN.md` (0) · **Plan del proyecto** · Caso de prueba de Ego (inventado): un producto propio de facturas.
- `central/tests/casos/vivo/proyectos/propio-vueltas/vivo.md` (0) · **propio-vueltas · estado en vivo** · - Último aviso: 2026-11-04 12:05 -0400
- `central/tests/casos/vivo/proyectos/sin-plan/ESTADO.md` (0) · FALTA 1 · **Estado del proyecto** · Última actualización: 2026-11-03 16:00 · por: cierre de sesión de Claude Code
  → `docs/PLAN.md`
- `central/tests/casos/vivo/proyectos/sin-plan/LEEME.md` (0) · FALTA 1 · **Por qué da lo que da · sin-plan** · Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.
- `central/tests/casos/vivo/proyectos/sin-plan/vivo.md` (0) · **sin-plan · estado en vivo** · - Último aviso: 2026-11-03 16:05 -0400
- `central/tests/casos/vivo/proyectos/vacio/ESTADO.md` (0) · **ESTADO**
- `central/tests/casos/vivo/proyectos/vacio/LEEME.md` (0) · FALTA 3 · **Por qué da lo que da · vacio** · Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.
- `central/tests/casos/vivo/proyectos/vacio/PLAN.md` (0) · FALTA 1 · **Plan del proyecto** · Caso de prueba de Ego (inventado): un producto propio que se acaba de crear.
- `central/tests/casos/vivo/proyectos/vacio/vivo.md` (0) · **vacio · estado en vivo** · - Último aviso: 2026-11-03 09:05 -0400

## clientes
- `clientes/README.md` (5) · **Clientes** · Una ficha por cliente: qué se acordó, qué se entregó y qué sigue. Archivo: cliente-nombre.md.
- `clientes/criterios-de-aceptacion.md` (6) · **Criterios para aceptar o rechazar un cliente** · Regla de Gregory (2026-10-26): no hay tipo de negocio que no se atienda de antemano. Todos se evalúan. Si decide no tomar un cliente, explica por qué, y la raz…

## docs/PLAN.md
- `docs/PLAN.md` (78) · FALTA 2 · **Plan de construcción de la central de ALOIO** · Método ALOIO (estudio/metodologia.md). Cada fase termina solo cuando se cumple su «Terminado significa». No se empieza una fase sin cerrar la anterior, salvo q…
  → `estudio/metodologia.md`, `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `estudio/plan-sistema-aloio.md`, `docs/bitacora/ESTADO.md`, `gedo-mazo/CATALOGO.md`, `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`, `central/ego/personalidad.md`, `central/THIRD_PARTY_NOTICES.md`, `docs/planes/2026-10-30-fase-1.md`, `docs/planes/2026-11-02-fase-2.md`

## docs/bitacora
- `docs/bitacora/DECISIONES.md` (67) · FALTA 57 · **Decisiones** · Servicios a clientes (automatización, software, IA; ej. J-ROD y Best Vacations Tours) y productos propios (ADJUDICADO por suscripción; Pixel Fund para capital…
  → `CLAUDE.md`, `estudio/resumenes-del-vigia.md`, `estudio/plan-sistema-aloio.md`, `estudio/ego.md`, `estudio/metodologia.md`, `docs/bitacora/historia.md`, `docs/PLAN.md`, `estudio/costos-fijos.md`, `estudio/formalizacion.md`, `docs/especificacion/ego-v1.md`, `estudio/agentes-por-departamento.md`, `estudio/investigaciones/2026-10-28-ecc.md`, `clientes/criterios-de-aceptacion.md`, `estudio/fichas/README.md`, `central/oficina/personajes/LEEME.md`, `central/CLAUDE.md`, `estudio/referencias/arana-cerebro.md`, `central/oficina/cerebro/LEEME.md`, `docs/especificacion/oficina-3d.md`, `central/oficina/edificio/LEEME.md`, `estudio/investigaciones/2026-10-29-hermes-agent.md`, `estudio/empresa.md`, `gedo-mazo/ORIGEN.md`, `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`, `central/ego/personalidad.md`, `estudio/servicios-y-precios.md`, `docs/bitacora/web/decisiones-2026-10-30-openbot.md`, `docs/planes/2026-10-30-fase-1.md`, `estudio/metodo-aloio/regularizar/v2.md`, `docs/bitacora/web/decisiones-2026-10-30-lightpanda.md`, `gedo-mazo/reserva.md`, `docs/bitacora/web/decisiones-2026-10-31-actualizacion-general.md`, `gedo-mazo/borradores/web-2026-10-31/asignacion-por-agente.md`, `docs/bitacora/web/decisiones-2026-10-31-falsas-alarmas.md`, `docs/bitacora/web/decisiones-2026-10-31-ciclo-de-aprendizaje.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/ciclo-de-aprendizaje/SKILL.md`, `docs/bitacora/web/decisiones-2026-10-31-ideas-a-futuro.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/radar-de-ideas/SKILL.md`, `docs/bitacora/ESTADO.md`, `estudio/ideas/kage-bunshin.md`, `docs/bitacora/web/decisiones-2026-10-31-ideas-deeptutor-para-ego.md`, `gedo-mazo/borradores/web-2026-10-31/reserva-web.md`, `estudio/ideas/aloio-academy.md`, `gedo-mazo/skills/ego/cost-aware-llm-pipeline/SKILL.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/memoria-de-agente/SKILL.md`, `docs/bitacora/web/decisiones-2026-10-31-orkas.md`, `docs/bitacora/web/decisiones-2026-10-31-ziwei.md`, `proyectos/casbi.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/reporte-sin-adivinar/SKILL.md`, `docs/bitacora/web/decisiones-2026-10-31-ahorro-de-ia.md`, `gedo-mazo/CATALOGO.md`, `docs/bitacora/web/decisiones-2026-10-31-mattpocock-skills.md`, `docs/bitacora/web/decisiones-2026-10-31-freqtrade.md`, `docs/bitacora/web/decisiones-2026-10-31-domvicio-y-openviking.md`, `estudio/ideas/domvicio.md`, `estudio/ideas/LEEME.md`, `docs/bitacora/web/decisiones-2026-10-31-harness-engineering.md`, `AGENTS.md`, `docs/bitacora/web/decisiones-2026-10-31-cierre-de-revisiones.md`, `docs/bitacora/web/decisiones-2026-10-31-construir-agentes.md`, `estudio/fichas/estado-de-construccion.md`, `docs/bitacora/web/decisiones-2026-10-31-agentes-al-iniciar-sesion.md`, `estudio/metodo-aloio/plantillas/claude/commands/iniciar-sesion.md`, `docs/metodo-aloio/README.md`, `docs/bitacora/web/decisiones-2026-10-31-anydoc.md`, `docs/bitacora/web/decisiones-2026-10-31-deepseek-harness.md`, `docs/bitacora/web/decisiones-2026-10-31-multiagente-y-blog-anthropic.md`, `GEMINI.md`, `docs/bitacora/web/decisiones-2026-11-01-agents-md.md`, `docs/bitacora/web/decisiones-2026-11-01-obscura.md`, `docs/bitacora/web/decisiones-2026-11-01-agent-beacon.md`, `estudio/ideas/auditoria-de-agentes-de-ia.md`, `docs/bitacora/web/decisiones-2026-11-01-iso.md`, `estudio/cumplimiento-iso.md`, `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`, `estudio/ideas/preparacion-iso-para-clientes.md`, `docs/bitacora/web/decisiones-2026-11-02-graphify.md`, `docs/bitacora/web/decisiones-2026-11-02-politicas.md`, `docs/bitacora/web/decisiones-2026-11-02-soup.md`, `estudio/ideas/modelos-propios.md`, `docs/bitacora/web/decisiones-2026-10-30-openmausbot.md`, `docs/bitacora/web/decisiones-2026-10-30-claude-mem.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`, `estudio/metodo-aloio/regularizar/v3.md`, `estudio/metodo-aloio/README.md`, `docs/bitacora/web/decisiones-2026-11-02-contexto.md`, `docs/bitacora/web/LEEME.md`, `gedo-mazo/escaneos/estudio-y-metodo/config-gc.md`, `clientes/README.md`, `docs/planes/2026-11-02-fase-2.md`, `estudio/metodo-aloio/regularizar/v4.md`, `estudio/fichas/examenes/REGLAS.md`, `estudio/ideas/pruebas-de-intrusion.md`, `estudio/investigaciones/2026-11-03-free-claude-code.md`, `proyectos/reels-studio.md`, `estudio/metodo-aloio/pc/PC-NUEVA.md`, `estudio/investigaciones/2026-10-30-prompts-leyes-rd.md`, `estudio/metodo-aloio/plantillas/seccion-claude.md`, `estudio/investigaciones/2026-11-05-prompt-etapa-cero.md`, `estudio/investigaciones/2026-11-06-etapa-cero-comprobacion.md`, `docs/planes/2026-11-05-revision-pasos-7-9.md`, `docs/bitacora/web/decisiones-2026-11-06-skills-blender.md`, `docs/bitacora/web/decisiones-2026-11-06-claude-code-setup.md`, `docs/propuestas/2026-11-06-etapa-cero/metodologia-etapa-cero.md`, `estudio/investigaciones/2026-11-06-kits-diagnostico.md`, `docs/bitacora/web/decisiones-2026-11-06-etapa-cero-aprobada.md`, `estudio/referencias/agentes-ia-3d.md`, `docs/bitacora/web/decisiones-2026-11-07-blender-y-threejs.md`, `docs/bitacora/web/decisiones-2026-11-07-logo-design-skill.md`, `docs/bitacora/estado-detalle.md`, `estudio/metodo-aloio/plantillas/bitacora/ESTADO.md`, `docs/bitacora/sesiones/_PLANTILLA.md`, `.claude/commands/cerrar-sesion.md`, `docs/bitacora/web/decisiones-2026-11-07-sesiones-sin-perdida.md`, `docs/planes/2026-12-18-revision-paso-10.md`
- `docs/bitacora/ERRORES.md` (17) · FALTA 9 · **Bitácora de errores** · Cada error resuelto se anota en el momento, con su causa raíz. Leer las lecciones activas al iniciar cada sesión.
  → `docs/planes/2026-12-18-revision-paso-10.md`, `docs/planes/2026-11-05-revision-pasos-7-9.md`, `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `proyectos/egos.md`, `docs/bitacora/web/LEEME.md`, `gedo-mazo/CATALOGO.md`, `estudio/formalizacion.md`
- `docs/bitacora/ESTADO.md` (25) · **Estado del proyecto** · Última actualización: 2026-12-18 17:30 · por: cierre de la sesión 2026-12-18 13:58 (rama del 2026-11-13 unida; pasos 7 a 10 de la fase 2 de Ego hechos; D-0194…
  → `docs/PLAN.md`, `docs/planes/2026-11-02-fase-2.md`, `docs/planes/2026-11-13-ganchos-p11.md`
- `docs/bitacora/estado-detalle.md` (4) · FALTA 5 · **Estado del proyecto · detalle** · Copia completa, tal cual, del ESTADO.md del 2026-11-05 (cierre de la sesión 15:18), hecha el 2026-11-13 al pasar al ESTADO corto (D-0192 (WEB), punto 1). Es hi…
  → `docs/PLAN.md`, `docs/planes/2026-11-05-revision-pasos-7-9.md`, `docs/planes/2026-11-02-fase-2.md`, `estudio/cumplimiento-iso.md`, `estudio/fichas/estado-de-construccion.md`, `.claude/agents/komugi.md`, `estudio/fichas/examenes/komugi.md`, `.claude/agents/kakashi.md`, `docs/planes/2026-10-30-fase-1.md`, `estudio/modelos-gratis.md`, `docs/especificacion/oficina-3d.md`, `estudio/organigrama-empresa.md`, `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `docs/bitacora/sesiones/2026-11-05-1518.md`, `docs/bitacora/sesiones/2026-11-05-0959.md`, `docs/bitacora/sesiones/2026-11-03-1631.md`, `docs/bitacora/sesiones/2026-11-03-1125.md`, `docs/bitacora/sesiones/2026-11-03-0948.md`, `docs/bitacora/sesiones/2026-11-03-0932.md`, `docs/bitacora/sesiones/2026-11-03-0927.md`, `docs/bitacora/sesiones/2026-11-02-1500.md`, `docs/bitacora/sesiones/2026-11-02-1421.md`, `docs/bitacora/sesiones/2026-11-02-1401.md`, `docs/bitacora/sesiones/2026-11-02-1234.md`, `docs/bitacora/sesiones/2026-11-02-1154.md`, `docs/bitacora/sesiones/2026-11-02-1127.md`, `docs/bitacora/sesiones/2026-11-02-1053.md`, `docs/bitacora/sesiones/2026-11-02-1010.md`, `docs/bitacora/sesiones/2026-11-02-0941.md`, `docs/bitacora/sesiones/2026-11-02-0913.md`, `docs/bitacora/sesiones/2026-10-30-1746.md`, `docs/bitacora/sesiones/2026-10-30-1745.md`, `docs/bitacora/sesiones/2026-10-30-1001.md`, `docs/bitacora/sesiones/2026-10-30-1715.md`, `docs/bitacora/sesiones/2026-10-30-1405.md`, `docs/bitacora/sesiones/2026-10-30-1055.md`, `docs/bitacora/sesiones/2026-10-30-0945.md`, `docs/bitacora/sesiones/2026-10-28-0859.md`, `docs/bitacora/sesiones/2026-10-28-1130.md`, `docs/bitacora/sesiones/2026-10-28-1330.md`, `docs/bitacora/sesiones/2026-10-29-1340.md`, `docs/bitacora/sesiones/2026-10-29-1630.md`, `docs/bitacora/sesiones/2026-10-29-1950.md`, `estudio/plan-sistema-aloio.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`, `proyectos/reels-studio.md`, `estudio/fichas/examenes/REGLAS.md`, `gedo-mazo/CATALOGO.md`, `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`, `estudio/metodologia.md`, `proyectos/casbi.md`, `estudio/vigilancia/anthropic-blog/2026-11-02.md`, `estudio/formalizacion.md`, `docs/bitacora/historia.md`, `docs/planes/2026-10-30-fase-0.md`, `gedo-mazo/ORIGEN.md`, `estudio/ego.md`, `estudio/investigaciones/2026-10-28-ecc.md`, `central/oficina/personajes/LEEME.md`, `central/oficina/cerebro/LEEME.md`
- `docs/bitacora/historia.md` (14) · **Historia de ALOIO** · Cómo se construyó ALOIO, incluido lo que se intentó y no funcionó. Sirve para revisar el camino y para la metodología y el portafolio (D-0039). Se completa al…
- `docs/bitacora/sesiones/2026-10-26.md` (0) · **Sesión 2026-10-26** · Entrevista ARAÑA (una pregunta a la vez) y construcción del cerebro: formalización, cliente ideal, productos propios y sus metas, organigramas y panel, prompts…
  → `CLAUDE.md`
- `docs/bitacora/sesiones/2026-10-27-noche.md` (0) · **Sesión 2026-10-27 (segunda, noche)** · - Se leyó y filtró la primera parte de la investigación operativa de Gemini (seis áreas). Se guardó completa con su filtro (D-0040).
  → `estudio/ego.md`, `estudio/formalizacion.md`
- `docs/bitacora/sesiones/2026-10-27.md` (0) · **Sesión 2026-10-27** · - Se explicó qué obtendremos al terminar el sistema y Gregory aclaró su visión: empresa operada por agentes, con humanos que aprueban y una oficina gráfica (D-…
  → `estudio/agentes-por-departamento.md`, `estudio/referencias/agentes-ia-3d.md`
- `docs/bitacora/sesiones/2026-10-28-0859.md` (1) · **Sesión 2026-10-28 08:59** · - Objetivo acordado con Gregory: seguir la etapa cero de la central (D-0048). Primero revisar el repositorio ECC que Gregory quería mostrar; después organigram…
  → `estudio/investigaciones/2026-10-28-ecc.md`, `estudio/fichas/README.md`, `estudio/ego.md`, `estudio/organigrama-empresa.md`, `estudio/agentes-por-departamento.md`, `CLAUDE.md`, `docs/PLAN.md`
- `docs/bitacora/sesiones/2026-10-28-1130.md` (1) · **Sesión 2026-10-28 11:30** · - Objetivo acordado con Gregory: trabajar solo en los personajes de la oficina: los agentes ya nombrados (los seis jefes), a nivel gráfico, con Blender y el ki…
- `docs/bitacora/sesiones/2026-10-28-1330.md` (1) · **Sesión 2026-10-28 13:30** · - Objetivo acordado con Gregory: la oficina de ALOIO en 3D (estructura de la foto de referencia) y sus personajes: Ego y los primeros agentes.
  → `docs/especificacion/oficina-3d.md`
- `docs/bitacora/sesiones/2026-10-29-1340.md` (1) · FALTA 1 · **Sesión 2026-10-29 13:40** · - Objetivo acordado con Gregory: revisar lo nuevo de los repositorios (cerebro, oficina y personajes) y responder sus preguntas sobre para qué sirve el cerebro…
- `docs/bitacora/sesiones/2026-10-29-1630.md` (1) · **Sesión 2026-10-29 16:30** · - Objetivo acordado con Gregory: trabajar a fondo el organigrama (departamentos, agentes, funciones, skills y tareas); luego, lo que fue trayendo: agentes con…
  → `docs/PLAN.md`
- `docs/bitacora/sesiones/2026-10-29-1950.md` (1) · **Sesión 2026-10-29 19:50** · - Objetivo acordado con Gregory: hablar de los agentes que faltaban por definir y de la seguridad (no había departamento); traer la skill de auditoría de Cloud…
  → `CLAUDE.md`, `docs/PLAN.md`
- `docs/bitacora/sesiones/2026-10-30-0945.md` (1) · **Sesión 2026-10-30 09:45** · - Objetivo acordado con Gregory: ver los departamentos y las skills de Gedo Mazo, poner al día las fichas y cerrar lo que faltaba de la etapa cero de la centra…
- `docs/bitacora/sesiones/2026-10-30-1001.md` (1) · **Sesión 2026-10-30 10:01** · - Objetivo acordado con Gregory: empezar la etapa 1 por la pieza 0: instalar SkillSpector con sus protecciones, crear Gedo Mazo y meter las skills que Ego v1 n…
- `docs/bitacora/sesiones/2026-10-30-1055.md` (1) · **Sesión 2026-10-30 10:55** · - Objetivo acordado con Gregory: empezar la etapa 1: poner al día la especificación de Ego v1 y su plan por entregas; además, preparar el paso a VS Code y la i…
  → `docs/PLAN.md`
- `docs/bitacora/sesiones/2026-10-30-1405.md` (1) · **Sesión 2026-10-30 14:05** · - Objetivo acordado con Gregory: apoyar desde la nube el trabajo de la PC en la pieza 0: pasar al repositorio lo que solo estaba en documentos de Claude y filt…
  → `estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md`
- `docs/bitacora/sesiones/2026-10-30-1715.md` (1) · **Sesión 2026-10-30 17:15** · - Objetivo acordado con Gregory: dejar definidas las skills de República Dominicana con las dos investigaciones.
- `docs/bitacora/sesiones/2026-10-30-1745.md` (1) · **Sesión 2026-10-30 17:45** · - Objetivo acordado con Gregory: pieza 0, revisión automática del catálogo de Gedo Mazo; después las plantillas de diagnóstico y propuesta. Gregory cambió el r…
  → `gedo-mazo/CATALOGO.md`, `docs/planes/2026-10-30-fase-0.md`
- `docs/bitacora/sesiones/2026-10-30-1746.md` (1) · **Sesión 2026-10-30 17:46** · - Objetivo acordado con Gregory: fase 1 de Ego v1: lectura del cerebro y de los proyectos (opción elegida frente a escanear skills de Gedo Mazo).
  → `docs/planes/2026-10-30-fase-1.md`
- `docs/bitacora/sesiones/2026-10-31-1050-web.md` (1) · **Sesión 2026-10-31 10:50 (web, claude.ai)** · - Objetivo acordado con Gregory: revisar los repositorios que trae (qué se aprovecha para ALOIO, sus agentes, sus productos y sus ideas a futuro) y dejar lo ap…
  → `CLAUDE.md`, `docs/bitacora/web/errores-2026-10-31.md`, `gedo-mazo/reserva.md`
- `docs/bitacora/sesiones/2026-10-31-1338-web.md` (1) · **Sesión 2026-10-31 13:38 (web, claude.ai)** · - Objetivo acordado con Gregory: revisar los repositorios que trae (ziwei-doushu y mattpocock/skills), decidir qué se aprovecha y definir dónde se ahorra IA si…
  → `proyectos/casbi.md`, `docs/bitacora/web/errores-2026-10-31.md`, `gedo-mazo/reserva.md`
- `docs/bitacora/sesiones/2026-10-31-1625-web.md` (1) · **Sesión 2026-10-31 16:25 (web, claude.ai)** · - Objetivo acordado con Gregory: revisar los repositorios que trajo (Freqtrade, Qlib y Evolution API) y decir qué se aprovecha, sobre todo para Pixel Fund.
  → `proyectos/egos.md`, `docs/bitacora/web/decisiones-2026-10-31-freqtrade.md`
- `docs/bitacora/sesiones/2026-10-31-2118-web.md` (2) · **Sesión 2026-10-31 21:18 (web, claude.ai)** · - Objetivo acordado con Gregory: buscar lo que hubiera de Domvicio; revisar Claude Code Game Studios, OpenViking y awesome-harness-engineering; comparar la arq…
  → `AGENTS.md`, `estudio/ideas/domvicio.md`, `estudio/ideas/LEEME.md`, `GEMINI.md`, `estudio/ideas/aloio-academy.md`, `docs/bitacora/web/LEEME.md`, `estudio/fichas/estado-de-construccion.md`, `docs/bitacora/web/decisiones-2026-10-31-domvicio-y-openviking.md`, `docs/bitacora/web/decisiones-2026-10-31-harness-engineering.md`, `docs/bitacora/web/decisiones-2026-10-31-cierre-de-revisiones.md`, `docs/bitacora/web/decisiones-2026-10-31-construir-agentes.md`, `docs/bitacora/web/decisiones-2026-10-31-agentes-al-iniciar-sesion.md`, `docs/bitacora/web/decisiones-2026-10-31-anydoc.md`, `docs/bitacora/web/decisiones-2026-10-31-deepseek-harness.md`, `docs/bitacora/web/decisiones-2026-10-31-multiagente-y-blog-anthropic.md`, `docs/bitacora/web/decisiones-2026-11-01-agents-md.md`, `docs/bitacora/web/decisiones-2026-11-01-obscura.md`, `docs/bitacora/web/decisiones-2026-11-01-agent-beacon.md`, `docs/bitacora/web/decisiones-2026-11-01-iso.md`, `estudio/cumplimiento-iso.md`, `docs/bitacora/web/decisiones-2026-11-02-graphify.md`, `docs/bitacora/web/decisiones-2026-11-02-politicas.md`, `docs/bitacora/web/decisiones-2026-11-02-soup.md`, `estudio/ideas/modelos-propios.md`, `CLAUDE.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`
- `docs/bitacora/sesiones/2026-11-02-0913.md` (1) · FALTA 1 · **Sesión 2026-11-02 09:13** · - Objetivo acordado con Gregory: pasar al registro las decisiones y errores de la web con los números corregidos y aplicar la parte «Primero» de docs/bitacora/…
  → `docs/bitacora/web/lo-que-cambia-en-el-plan.md`, `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`
- `docs/bitacora/sesiones/2026-11-02-0941.md` (1) · **Sesión 2026-11-02 09:41** · - Objetivo acordado con Gregory: cerrar la fase 1 de Ego con la llave de GitHub y la lectura real; si quedaba tiempo, construir a Komugi.
  → `docs/PLAN.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`
- `docs/bitacora/sesiones/2026-11-02-1010.md` (1) · **Sesión 2026-11-02 10:10** · - Objetivo acordado con Gregory: construir a Komugi (Memoria del cerebro) con la receta de D-0136 (WEB).
  → `.claude/agents/komugi.md`, `estudio/fichas/examenes/komugi.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`
- `docs/bitacora/sesiones/2026-11-02-1053.md` (1) · **Sesión 2026-11-02 10:53** · - Objetivo acordado con Gregory: avanzar por lo más lógico y prioritario, como Kakashi: construir los ANBU 1, 4, 5, 9 y 15 que pide la fase 2 de Ego (D-0136 (W…
  → `central/CLAUDE.md`
- `docs/bitacora/sesiones/2026-11-02-1127.md` (1) · **Sesión 2026-11-02 11:27** · - Objetivo acordado con Gregory: dejar lista la fase 2 de Ego (cálculos): resolver los siete datos que faltaban, terminar los exámenes de ANBU 1, 5 y 9, instal…
  → `docs/planes/2026-11-02-fase-2.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`
- `docs/bitacora/sesiones/2026-11-02-1154.md` (1) · **Sesión 2026-11-02 11:54** · - Objetivo acordado con Gregory: programar la fase 2 de Ego (cálculos) empezando por los pasos 1 (cobertura en la revisión de cada sesión) y 2 (el hueco del ca…
  → `CLAUDE.md`, `estudio/metodo-aloio/regularizar/v4.md`, `docs/bitacora/web/lo-que-cambia-en-el-plan.md`
- `docs/bitacora/sesiones/2026-11-02-1234.md` (1) · **Sesión 2026-11-02 12:34** · - Objetivo acordado con Gregory: primero, la copia de sus conversaciones de claude.ai en el historial del cerebro (D-0080); después, seguir con la fase 2 de Eg…
  → `docs/bitacora/web/lo-que-cambia-en-el-plan.md`
- `docs/bitacora/sesiones/2026-11-02-1401.md` (1) · **Sesión 2026-11-02 14:01** · - Objetivo acordado con Gregory: primero, la copia de su historial de Gemini con el criterio de D-0160; después, el paso 5 de la fase 2 de Ego. En el camino, G…
  → `clientes/README.md`, `docs/PLAN.md`
- `docs/bitacora/sesiones/2026-11-02-1421.md` (1) · **Sesión 2026-11-02 14:21** · - Objetivo acordado con Gregory: subir el kit v4 a los cuatro proyectos («sí» de Gregory) y hacer el paso 5 de la fase 2 de Ego; después siguió con el paso 6.
- `docs/bitacora/sesiones/2026-11-02-1500.md` (1) · FALTA 6 · **Sesión 2026-11-02 15:00** · - Objetivo acordado con Gregory: paso 6 de la fase 2 de Ego (leer del ESTADO.md de cada proyecto lo que se espera del cliente y el próximo cobro), con sus cuat…
- `docs/bitacora/sesiones/2026-11-02-web.md` (1) · **Sesión 2026-11-02 (web, claude.ai)** · - Objetivo: seguir en la nube con lo que Gregory fue trayendo: Soup, las decisiones de la web que VS Code no veía, el medidor de contexto, Recordly, el histori…
  → `docs/bitacora/web/LEEME.md`, `estudio/fichas/examenes/REGLAS.md`, `CLAUDE.md`
- `docs/bitacora/sesiones/2026-11-03-0927.md` (1) · **Sesión 2026-11-03 09:27** · - Objetivo acordado con Gregory: traer lo nuevo de GitHub y «actualizar todo»: pasar y aplicar las decisiones de la web que llegaron; confirmar la ventana de 1…
  → `docs/bitacora/web/LEEME.md`, `CLAUDE.md`
- `docs/bitacora/sesiones/2026-11-03-0932.md` (1) · FALTA 1 · **Sesión 2026-11-03 09:32** · - Objetivo acordado con Gregory: revisar la exportación de claude.ai con las conversaciones de las últimas 20 horas antes de construir a Kakashi; decidir por e…
  → `estudio/ideas/pruebas-de-intrusion.md`
- `docs/bitacora/sesiones/2026-11-03-0948.md` (1) · **Sesión 2026-11-03 09:48** · - Objetivo acordado con Gregory: construir a Kakashi; después, a pedido de Gregory, revisar free-claude-code y dejar configurado un examinador de otro modelo p…
  → `.claude/agents/kakashi.md`, `estudio/investigaciones/2026-11-03-free-claude-code.md`, `estudio/modelos-gratis.md`
- `docs/bitacora/sesiones/2026-11-03-1125.md` (1) · FALTA 2 · **Sesión 2026-11-03 11:25** · - Objetivo acordado con Gregory: cerrar el paso 6 de la fase 2 de Ego (los 4 hallazgos de ANBU 9 y D-0171), con Kakashi aprobando; si sobraba tiempo, empezar e…
  → `CLAUDE.md`
- `docs/bitacora/sesiones/2026-11-03-1631.md` (1) · **Sesión 2026-11-03 16:31** · - Objetivo acordado con Gregory: construir todos los agentes y skills que pidió Reels Studio («Para el cerebro» del 2026-11-03) para que su sesión pueda seguir…
  → `proyectos/reels-studio.md`
- `docs/bitacora/sesiones/2026-11-05-0959.md` (1) · FALTA 1 · **Sesión 2026-11-05 09:59** · - Objetivo acordado con Gregory: incorporar lo que dejó Reels Studio «Para el cerebro», borrar las dos ramas viejas y cerrar el paso 6 de la fase 2 de Ego (res…
  → `estudio/metodo-aloio/pc/PC-NUEVA.md`, `docs/planes/2026-11-05-revision-pasos-7-9.md`
- `docs/bitacora/sesiones/2026-11-05-1518.md` (1) · FALTA 1 · **Sesión 2026-11-05 15:18** · - Objetivo acordado con Gregory: arreglar los pasos 7, 8 y 9 de la fase 2 de Ego (hechos con Gemini y devueltos, D-0184), con las pruebas de ANBU 4 primero, re…
  → `docs/planes/2026-11-05-revision-pasos-7-9.md`, `estudio/fichas/estado-de-construccion.md`
- `docs/bitacora/sesiones/2026-11-07-web.md` (1) · FALTA 1 · **Sesión 2026-11-07 (web, claude.ai)** · - Objetivo acordado con Gregory: revisar logo-design-skill; entender la comunicación entre agentes por archivos; revisar en el repositorio cómo abre y cierra l…
  → `docs/bitacora/web/LEEME.md`
- `docs/bitacora/sesiones/2026-11-13-0826.md` (0) · FALTA 1 · **Sesión 2026-11-13 08:26** · - Objetivo acordado con Gregory: pasar las seis decisiones de la web (D-0187 a D-0192) y aplicar sus listas: primero D-0192 (ESTADO corto con su comprobación y…
  → `docs/bitacora/web/LEEME.md`, `gedo-mazo/reserva.md`, `docs/especificacion/oficina-3d.md`, `estudio/metodologia.md`, `AGENTS.md`, `estudio/fichas/estado-de-construccion.md`, `CLAUDE.md`
- `docs/bitacora/sesiones/2026-12-18-1358.md` (0) · FALTA 1 · **Sesión 2026-12-18 13:58** · - Objetivo acordado con Gregory: trabajar en ALOIO (cerebro y Ego), no en los proyectos. Primero unir a main la rama del 2026-11-13 con la revisión de Kakashi;…
  → `docs/planes/2026-11-05-revision-pasos-7-9.md`
- `docs/bitacora/sesiones/_PLANTILLA.md` (3) · FALTA 1 · **Sesión AAAA-MM-DD HH:MM** · - Objetivo acordado con Gregory:
- `docs/bitacora/web/LEEME.md` (52) · **Decisiones tomadas en la web (claude.ai)** · Gregory también trabaja en el proyecto ALOIO de claude.ai, además de VS Code. Para que los números de decisión no choquen (pidió esta regla el 2026-10-30):
  → `docs/bitacora/DECISIONES.md`, `proyectos/casbi.md`, `estudio/ideas/domvicio.md`, `estudio/fichas/estado-de-construccion.md`, `estudio/ideas/auditoria-de-agentes-de-ia.md`, `estudio/cumplimiento-iso.md`, `estudio/ideas/modelos-propios.md`, `estudio/ideas/aloio-academy.md`, `estudio/fichas/examenes/REGLAS.md`, `estudio/metodologia.md`, `docs/bitacora/sesiones/2026-10-31-1050-web.md`, `docs/bitacora/sesiones/2026-10-31-1338-web.md`, `docs/bitacora/sesiones/2026-10-31-1625-web.md`, `docs/bitacora/sesiones/2026-10-31-2118-web.md`, `docs/bitacora/sesiones/2026-11-02-web.md`, `docs/bitacora/sesiones/2026-11-07-web.md`
- `docs/bitacora/web/decisiones-2026-10-30-claude-mem.md` (1) · **Decisiones de ALOIO del 30 de octubre de 2026: Claude-Mem (D-0120 (WEB))** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`
- `docs/bitacora/web/decisiones-2026-10-30-lightpanda.md` (1) · **Decisiones de ALOIO del 30 de octubre de 2026: Lightpanda (D-0121 (WEB))** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/PLAN.md`, `gedo-mazo/reserva.md`
- `docs/bitacora/web/decisiones-2026-10-30-openbot.md` (1) · FALTA 1 · **Decisiones de ALOIO del 30 de octubre de 2026: OpenBot (D-0116 (WEB) a D-0118 (…** · Tomadas en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Números elegidos después de revisar el repositorio (ram…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`
- `docs/bitacora/web/decisiones-2026-10-30-openmausbot.md` (1) · **Decisiones de ALOIO del 30 de octubre de 2026: OpenMausBot (D-0119 (WEB))** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama p…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-10-31-actualizacion-general.md` (1) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: actualización general de habilid…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `gedo-mazo/borradores/web-2026-10-31/asignacion-por-agente.md`
- `docs/bitacora/web/decisiones-2026-10-31-agentes-al-iniciar-sesion.md` (2) · **Decisiones de ALOIO del 31 de octubre de 2026: los agentes se construyen solos…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/fichas/estado-de-construccion.md`, `estudio/metodo-aloio/plantillas/claude/commands/iniciar-sesion.md`, `docs/metodo-aloio/README.md`, `docs/PLAN.md`, `estudio/fichas/README.md`
- `docs/bitacora/web/decisiones-2026-10-31-ahorro-de-ia.md` (1) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: dónde se ahorra IA y dónde no (D…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/especificacion/ego-v1.md`, `gedo-mazo/skills/ego/cost-aware-llm-pipeline/SKILL.md`, `gedo-mazo/CATALOGO.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-10-31-anydoc.md` (2) · **Decisiones de ALOIO del 31 de octubre de 2026: anydoc, documentos a Markdown an…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md, y para aplicar en adjudicado. Número elegido después de…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-10-31-ciclo-de-aprendizaje.md` (1) · **Decisiones de ALOIO del 31 de octubre de 2026: ciclo de aprendizaje (D-0124 (WE…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `CLAUDE.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/ciclo-de-aprendizaje/SKILL.md`, `estudio/servicios-y-precios.md`, `estudio/empresa.md`
- `docs/bitacora/web/decisiones-2026-10-31-cierre-de-revisiones.md` (2) · **Decisiones de ALOIO del 31 de octubre de 2026: se cierran las revisiones y se p…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/bitacora/ESTADO.md`, `CLAUDE.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-10-31-construir-agentes.md` (2) · **Decisiones de ALOIO del 31 de octubre de 2026: cómo sabe el equipo que hay que…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/fichas/estado-de-construccion.md`, `estudio/fichas/README.md`, `estudio/metodologia.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-10-31-deepseek-harness.md` (2) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: DeepSeek Harness y cómo resume E…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`
- `docs/bitacora/web/decisiones-2026-10-31-domvicio-y-openviking.md` (2) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: Domvicio y OpenViking (D-0132 (W…** · Tomadas en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Números elegidos después de revisar el repositorio (últ…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/ideas/domvicio.md`, `estudio/ideas/LEEME.md`
- `docs/bitacora/web/decisiones-2026-10-31-falsas-alarmas.md` (1) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: falsas alarmas de SkillSpector (…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`
- `docs/bitacora/web/decisiones-2026-10-31-freqtrade.md` (2) · **Decisiones de ALOIO del 31 de octubre de 2026: Freqtrade para Pixel Fund (D-013…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md, y a docs/09-decisiones-abiertas.md de egos-pixel-fund. N…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `CLAUDE.md`
- `docs/bitacora/web/decisiones-2026-10-31-harness-engineering.md` (2) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: awesome-harness-engineering (D-0…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `AGENTS.md`, `CLAUDE.md`, `central/CLAUDE.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-10-31-ideas-a-futuro.md` (1) · **Decisiones de ALOIO del 31 de octubre de 2026: ideas a futuro y radar de ideas…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/radar-de-ideas/SKILL.md`, `estudio/plan-sistema-aloio.md`, `docs/bitacora/ESTADO.md`, `estudio/ideas/kage-bunshin.md`
- `docs/bitacora/web/decisiones-2026-10-31-ideas-deeptutor-para-ego.md` (1) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: dos ideas de DeepTutor para Ego…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `gedo-mazo/borradores/web-2026-10-31/reserva-web.md`, `estudio/ideas/aloio-academy.md`, `docs/especificacion/ego-v1.md`, `docs/PLAN.md`, `gedo-mazo/skills/ego/cost-aware-llm-pipeline/SKILL.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/memoria-de-agente/SKILL.md`
- `docs/bitacora/web/decisiones-2026-10-31-mattpocock-skills.md` (1) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: skills de Matt Pocock (D-0130 (W…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `CLAUDE.md`, `estudio/ideas/aloio-academy.md`, `gedo-mazo/ORIGEN.md`, `gedo-mazo/reserva.md`, `gedo-mazo/borradores/web-2026-10-31/reserva-web.md`
- `docs/bitacora/web/decisiones-2026-10-31-multiagente-y-blog-anthropic.md` (2) · **Decisiones de ALOIO del 31 de octubre de 2026: el sistema de investigación de A…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/PLAN.md`, `estudio/ideas/LEEME.md`
- `docs/bitacora/web/decisiones-2026-10-31-orkas.md` (1) · **Decisiones de ALOIO del 31 de octubre de 2026: skills de Orkas (D-0127 (WEB))** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/ideas/aloio-academy.md`, `gedo-mazo/ORIGEN.md`
- `docs/bitacora/web/decisiones-2026-10-31-ziwei.md` (1) · FALTA 1 · **Decisiones de ALOIO del 31 de octubre de 2026: ziwei-doushu (D-0128 (WEB))** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `proyectos/casbi.md`, `docs/bitacora/ESTADO.md`, `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/reporte-sin-adivinar/SKILL.md`, `estudio/servicios-y-precios.md`
- `docs/bitacora/web/decisiones-2026-11-01-agent-beacon.md` (2) · FALTA 1 · **Decisiones de ALOIO del 1 de noviembre de 2026: Agent Beacon, a la reserva, y u…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/ideas/auditoria-de-agentes-de-ia.md`, `estudio/ideas/LEEME.md`, `gedo-mazo/reserva.md`, `gedo-mazo/borradores/web-2026-10-31/reserva-web.md`, `estudio/servicios-y-precios.md`
- `docs/bitacora/web/decisiones-2026-11-01-agents-md.md` (2) · **Decisiones de ALOIO del 1 de noviembre de 2026: AGENTS.md y GEMINI.md para otra…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `docs/metodo-aloio/README.md`
- `docs/bitacora/web/decisiones-2026-11-01-iso.md` (2) · **Decisiones de ALOIO del 1 de noviembre de 2026: construir listos para las ISO (…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/cumplimiento-iso.md`, `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`, `estudio/ideas/preparacion-iso-para-clientes.md`, `CLAUDE.md`, `estudio/metodologia.md`, `docs/PLAN.md`, `estudio/plan-sistema-aloio.md`
- `docs/bitacora/web/decisiones-2026-11-01-obscura.md` (2) · **Decisiones de ALOIO del 1 de noviembre de 2026: Obscura, navegador para los age…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/PLAN.md`, `estudio/costos-fijos.md`
- `docs/bitacora/web/decisiones-2026-11-02-aloio-academy.md` (0) · FALTA 1 · **Decisiones de ALOIO del 2 de noviembre de 2026: ALOIO Academy por entregas (D-0…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/cumplimiento-iso.md`, `estudio/ideas/aloio-academy.md`
- `docs/bitacora/web/decisiones-2026-11-02-contexto.md` (1) · **Decisiones de ALOIO del 2 de noviembre de 2026: aviso de contexto al 50 % (D-01…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama p…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/metodo-aloio/README.md`
- `docs/bitacora/web/decisiones-2026-11-02-examenes.md` (0) · **Decisiones de ALOIO del 2 de noviembre de 2026: exámenes más rigurosos y con ex…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/fichas/examenes/REGLAS.md`, `estudio/fichas/estado-de-construccion.md`, `.claude/commands/iniciar-sesion.md`
- `docs/bitacora/web/decisiones-2026-11-02-graphify.md` (2) · **Decisiones de ALOIO del 2 de noviembre de 2026: Graphify, mapa del código para…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md, y para aplicar en adjudicado. Número elegido después de…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `gedo-mazo/reserva.md`
- `docs/bitacora/web/decisiones-2026-11-02-historial-gemini.md` (0) · FALTA 1 · **Decisiones de ALOIO del 2 de noviembre de 2026: ideas del historial de Gemini y…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/ideas/LEEME.md`, `docs/bitacora/historia.md`, `CLAUDE.md`
- `docs/bitacora/web/decisiones-2026-11-02-politicas.md` (2) · **Decisiones de ALOIO del 2 de noviembre de 2026: las políticas de la empresa y d…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/cumplimiento-iso.md`, `estudio/ideas/preparacion-iso-para-clientes.md`, `docs/PLAN.md`, `estudio/plan-sistema-aloio.md`
- `docs/bitacora/web/decisiones-2026-11-02-soup.md` (2) · **Decisiones de ALOIO del 2 de noviembre de 2026: Soup, entrenar modelos propios…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/ideas/modelos-propios.md`, `gedo-mazo/reserva.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-11-02-umbral-350-mil.md` (0) · **Decisiones de ALOIO del 2 de noviembre de 2026: aviso de contexto a los 350 mil…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`
- `docs/bitacora/web/decisiones-2026-11-06-claude-code-setup.md` (1) · **Decisiones de ALOIO del 6 de noviembre de 2026: plugin claude-code-setup como s…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `CLAUDE.md`, `AGENTS.md`
- `docs/bitacora/web/decisiones-2026-11-06-etapa-cero-aprobada.md` (1) · **Decisiones de ALOIO del 6 de noviembre de 2026: la etapa cero completa entra al…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `estudio/investigaciones/2026-11-06-etapa-cero-comprobacion.md`, `docs/propuestas/2026-11-06-etapa-cero/metodologia-etapa-cero.md`, `estudio/metodologia.md`, `estudio/investigaciones/2026-11-06-kits-diagnostico.md`, `docs/bitacora/ESTADO.md`
- `docs/bitacora/web/decisiones-2026-11-06-skills-blender.md` (1) · **Decisiones de ALOIO del 6 de noviembre de 2026: skills propias de Blender, desp…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `gedo-mazo/reserva.md`, `docs/bitacora/ESTADO.md`, `docs/PLAN.md`
- `docs/bitacora/web/decisiones-2026-11-07-blender-y-threejs.md` (1) · FALTA 1 · **Decisiones de ALOIO del 7 de noviembre de 2026: Blender para fabricar, Three.js…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/especificacion/oficina-3d.md`, `estudio/referencias/agentes-ia-3d.md`, `central/oficina/personajes/LEEME.md`, `central/oficina/edificio/LEEME.md`
- `docs/bitacora/web/decisiones-2026-11-07-logo-design-skill.md` (1) · **Decisiones de ALOIO del 7 de noviembre de 2026: se adopta logo-design-skill (D-…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`
- `docs/bitacora/web/decisiones-2026-11-07-sesiones-sin-perdida.md` (1) · FALTA 2 · **Decisiones de ALOIO del 7 de noviembre de 2026: sesiones sin pérdida (D-0192 (W…** · Tomada en claude.ai (WEB). Para copiar a docs/bitacora/DECISIONES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (rama m…
  → `docs/bitacora/DECISIONES.md`, `docs/bitacora/web/LEEME.md`, `docs/bitacora/ESTADO.md`, `docs/bitacora/estado-detalle.md`, `estudio/metodo-aloio/plantillas/bitacora/ESTADO.md`, `docs/bitacora/sesiones/_PLANTILLA.md`, `.claude/commands/cerrar-sesion.md`, `AGENTS.md`, `GEMINI.md`, `.claude/commands/iniciar-sesion.md`
- `docs/bitacora/web/errores-2026-10-31.md` (2) · FALTA 2 · **Errores de la sesión web del 30 y 31 de octubre de 2026** · Para copiar a docs/bitacora/ERRORES.md en VS Code (desde la nube no se edita, para no chocar con la PC). Llevan «(WEB)» como las decisiones; si el número ya es…
  → `docs/bitacora/ERRORES.md`, `CLAUDE.md`
- `docs/bitacora/web/errores-2026-11-02-medidor.md` (0) · **Errores de la web del 2 de noviembre de 2026: el medidor de contexto (E-0041 (W…** · Para copiar a docs/bitacora/ERRORES.md según docs/bitacora/web/LEEME.md. Número elegido después de revisar el repositorio (última E-0040, a las 22:03 del 2026-…
  → `docs/bitacora/ERRORES.md`, `docs/bitacora/web/LEEME.md`
- `docs/bitacora/web/errores-2026-11-02.md` (0) · **Errores de la web del 2 de noviembre de 2026 (E-0020 (WEB))** · Para copiar a docs/bitacora/ERRORES.md según docs/bitacora/web/LEEME.md.
  → `docs/bitacora/ERRORES.md`, `docs/bitacora/web/LEEME.md`, `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `proyectos/egos.md`
- `docs/bitacora/web/lo-que-cambia-en-el-plan.md` (10) · FALTA 2 · **Lo que cambia en el plan: todo lo decidido en la web, junto y ordenado** · Preparado en claude.ai (WEB) el 2026-11-02 a pedido de Gregory. Junta en un solo lugar las listas «Para aplicar en VS Code» de las decisiones D-0116 (WEB) a D-…
  → `docs/bitacora/web/LEEME.md`, `docs/bitacora/DECISIONES.md`, `docs/bitacora/ERRORES.md`, `CLAUDE.md`, `estudio/cumplimiento-iso.md`, `docs/bitacora/sesiones/2026-10-31-2118-web.md`, `AGENTS.md`, `GEMINI.md`, `docs/metodo-aloio/README.md`, `docs/bitacora/ESTADO.md`, `docs/PLAN.md`, `estudio/fichas/estado-de-construccion.md`, `gedo-mazo/ORIGEN.md`, `gedo-mazo/reserva.md`, `gedo-mazo/borradores/web-2026-10-31/reserva-web.md`, `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `estudio/fichas/README.md`, `estudio/metodologia.md`, `estudio/plan-sistema-aloio.md`, `estudio/servicios-y-precios.md`, `estudio/costos-fijos.md`

## docs/especificacion
- `docs/especificacion/ego-v1.md` (17) · FALTA 3 · **Especificación de Ego v1** · Etapa cero, fase 2 del ciclo ALOIO. Aprobada por Gregory el 2026-10-27 (D-0046).
  → `docs/bitacora/DECISIONES.md`, `estudio/ego.md`, `docs/bitacora/ESTADO.md`, `CLAUDE.md`, `estudio/resumenes-del-vigia.md`, `docs/PLAN.md`, `clientes/README.md`, `central/ego/personalidad.md`, `central/THIRD_PARTY_NOTICES.md`, `estudio/investigaciones/2026-10-29-hermes-agent.md`
- `docs/especificacion/oficina-3d.md` (8) · FALTA 2 · **La central de ALOIO · oficina 3D en vivo · diseño** · Reparto de salas aprobado por Gregory el 2026-10-28 («está bien, iniciemos con él»); versión estática sobria aprobada el mismo día (D-0062). Resultado: central…
  → `CLAUDE.md`, `estudio/plan-sistema-aloio.md`, `central/oficina/edificio/LEEME.md`, `central/CLAUDE.md`

## docs/metodo-aloio
- `docs/metodo-aloio/README.md` (13) · **Método ALOIO en este repositorio** · El kit vive en estudio/metodo-aloio/ (este es el repositorio que lo distribuye). Versión aplicada aquí: VERSION.

## docs/planes
- `docs/planes/2026-10-30-fase-0.md` (4) · **Fase 0 de Ego v1 · Base del código · plan detallado** · Para el agente que construye: seguir con superpowers:executing-plans (o superpowers:subagent-driven-development), tarea por tarea, con pruebas primero. Las cas…
  → `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `central/ego/personalidad.md`, `central/THIRD_PARTY_NOTICES.md`, `docs/PLAN.md`
- `docs/planes/2026-10-30-fase-1.md` (5) · **Fase 1 de Ego v1 · Lectura del cerebro y de los proyectos · plan detallado** · Para el agente que construye: seguir con superpowers:executing-plans (o superpowers:subagent-driven-development), tarea por tarea, con pruebas primero. Las cas…
  → `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `docs/planes/2026-10-30-fase-0.md`, `central/THIRD_PARTY_NOTICES.md`, `estudio/costos-fijos.md`, `CLAUDE.md`, `docs/metodo-aloio/README.md`, `docs/PLAN.md`
- `docs/planes/2026-11-02-fase-2.md` (7) · FALTA 31 · **Fase 2 de Ego v1 · Cálculos · plan detallado** · Para el agente que construye: seguir con superpowers:executing-plans (o superpowers:subagent-driven-development), paso a paso, con pruebas primero. Las casilla…
  → `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `docs/PLAN.md`, `CLAUDE.md`, `docs/bitacora/ESTADO.md`, `clientes/README.md`, `docs/planes/2026-10-30-fase-0.md`, `estudio/metodo-aloio/plantillas/bitacora/ESTADO.md`, `gedo-mazo/skills/estudio-y-metodo/bitacora-aloio/SKILL.md`, `docs/metodo-aloio/README.md`, `central/tests/casos/cerebro/CLAUDE.md`, `central/tests/casos/cerebro/clientes/README.md`, `docs/planes/2026-11-05-revision-pasos-7-9.md`, `docs/planes/2026-12-18-revision-paso-10.md`, `docs/bitacora/historia.md`
- `docs/planes/2026-11-05-revision-pasos-7-9.md` (7) · FALTA 13 · **Revisión de Claude de los pasos 7, 8 y 9 de la fase 2 de Ego (hechos con Gemini)** · Gregory construyó los pasos 7 (cálculos por proyecto), 8 (semáforo) y 9 (metas) con Gemini (Antigravity) en VS Code el 2026-11-05 y pidió que Claude revise que…
  → `CLAUDE.md`, `central/CLAUDE.md`
- `docs/planes/2026-11-13-ganchos-p11.md` (1) · **Ganchos de protección P11 del kit (D-0189 (WEB), punto 2) · contrato para ANBU 4** · Escrito en la sesión 2026-11-13 08:26. El encargo a ANBU 4 no se pudo lanzar (E-0050). Siguiente: ANBU 4 escribe estudio/metodo-aloio/plantillas/scripts/proteg…
- `docs/planes/2026-12-18-revision-paso-10.md` (3) · **Revisión del paso 10 de la fase 2 de Ego (unir los cálculos)** · Sesión 2026-12-18 13:58, rama trabajo/2026-12-18-1358. Pruebas de ANBU 4 primero (e7c0cdb: 54 en rojo, 899 en verde); código (1094e6e); ANBU 4 corrige un dato…
  → `central/CLAUDE.md`, `clientes/README.md`

## docs/propuestas
- `docs/propuestas/2026-10-29-claude-corto/CLAUDE.md` (0) · FALTA 2 · **ALOIO · el cerebro** · Archivo principal del cerebro de ALOIO STUDIOS. Aquí van las reglas y lo que se usa en casi todas las sesiones; el detalle vive en sus documentos y se encuentr…
  → `clientes/criterios-de-aceptacion.md`, `estudio/empresa.md`, `estudio/servicios-y-precios.md`, `estudio/costos-fijos.md`, `estudio/formalizacion.md`, `estudio/organigrama-empresa.md`, `estudio/ego.md`, `ventas/objeciones.md`, `docs/bitacora/DECISIONES.md`, `estudio/plan-sistema-aloio.md`, `docs/PLAN.md`, `estudio/metodologia.md`, `docs/especificacion/ego-v1.md`, `central/CLAUDE.md`, `docs/bitacora/ERRORES.md`, `docs/bitacora/historia.md`, `estudio/capacidades.md`
- `docs/propuestas/2026-10-29-claude-corto/LEEME.md` (0) · **Propuesta: archivo principal del cerebro más corto (2026-10-29)** · Estado: solo propuesta. No se ha aplicado. Gregory la revisa y decide.
  → `CLAUDE.md`, `estudio/empresa.md`, `proyectos/adjudicado.md`, `proyectos/egos.md`, `estudio/ego.md`, `estudio/organigrama-empresa.md`, `estudio/servicios-y-precios.md`, `estudio/costos-fijos.md`
- `docs/propuestas/2026-10-29-claude-corto/estudio-empresa.md` (0) · FALTA 3 · **La empresa en detalle** · Texto que antes estaba en el CLAUDE.md principal y se movió aquí sin cambios (propuesta del 2026-10-29). El resumen y las reglas siguen en CLAUDE.md.
  → `CLAUDE.md`, `estudio/formalizacion.md`, `estudio/plan-sistema-aloio.md`, `clientes/criterios-de-aceptacion.md`, `estudio/capacidades.md`, `estudio/casos/bvt-filtro-de-leads.md`, `proyectos/adjudicado.md`, `estudio/resumenes-del-vigia.md`, `estudio/ego.md`, `central/oficina/personajes/LEEME.md`, `estudio/servicios-y-precios.md`, `estudio/costos-fijos.md`
- `docs/propuestas/2026-11-06-etapa-cero/metodologia-etapa-cero.md` (3) · **Propuesta: la etapa cero completa en el método ALOIO (2026-11-06)** · Preparada en claude.ai (WEB) para cumplir el punto 3 de D-0183. Es una propuesta: no cambia estudio/metodologia.md ni el kit hasta que Gregory la apruebe; desp…
  → `estudio/metodologia.md`, `CLAUDE.md`, `estudio/investigaciones/2026-11-05-etapa-cero-filtro.md`, `estudio/investigaciones/2026-11-06-etapa-cero-comprobacion.md`, `AGENTS.md`, `GEMINI.md`, `docs/bitacora/DECISIONES.md`, `docs/PLAN.md`, `estudio/metodo-aloio/plantillas/especificacion.md`, `estudio/metodo-aloio/plantillas/etapa-cero-cierre.md`, `estudio/metodo-aloio/plantillas/PLAN.md`

## estudio/agentes-por-departamento.md
- `estudio/agentes-por-departamento.md` (4) · **Agentes por departamento (PROPUESTA, 2026-10-27) · REEMPLAZADA** · Reemplazada el 2026-10-28 por el organigrama v2 (D-0055): ver estudio/organigrama-empresa.md y las fichas de estudio/fichas/. Se conserva como historia. Las re…
  → `estudio/organigrama-empresa.md`, `CLAUDE.md`

## estudio/capacidades.md
- `estudio/capacidades.md` (11) · FALTA 5 · **Mapa de capacidades de ALOIO: qué herramientas sabemos crear** · Corrección de Gregory (2026-10-26): el mapa se orienta al tipo de herramientas que ALOIO puede crear, no al sector del cliente. ALOIO atiende cualquier PyME; c…
  → `estudio/servicios-y-precios.md`

## estudio/casos
- `estudio/casos/bvt-filtro-de-leads.md` (3) · FALTA 7 · **Caso: filtro de leads para Best Vacations Tours** · Fuente: relato de Gregory (2026-10-26). Es su primer problema resuelto para un cliente. Todo lo que no dijo está en FALTA.

## estudio/costos-fijos.md
- `estudio/costos-fijos.md` (15) · **Costos fijos de ALOIO (2026-10-26)** · Según lo dicho por Gregory y una captura de Hostinger. Por confirmar: el período de cada renovación (la captura no lo muestra). No se anotan direcciones de ser…

## estudio/cumplimiento-iso.md
- `estudio/cumplimiento-iso.md` (16) · FALTA 1 · **Mapa de cumplimiento ISO de ALOIO (D-0145 (WEB))** · Creado el 2026-11-01. Lo cuidan Kurapika (políticas y privacidad), Gojo (riesgos y continuidad) y Netero (auditoría interna y mejora). Se revisa en la revisión…
  → `estudio/organigrama-empresa.md`, `estudio/resumenes-del-vigia.md`, `estudio/formalizacion.md`, `estudio/servicios-y-precios.md`, `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`, `estudio/ideas/preparacion-iso-para-clientes.md`

## estudio/diagramas
- `estudio/diagramas/LEEME.md` (0) · FALTA 1 · **Diagramas de ALOIO** · - aloio-terminado.html: la empresa terminada en cuatro diagramas (arquitectura, organigrama, camino del cliente y aprobaciones), para mostrarle a Yan. Publicad…

## estudio/documentos
- `estudio/documentos/LEEME.md` (0) · **Documentos de la empresa** · - ALOIO-documentacion-de-la-empresa.pdf (2026-10-30): documentación formal para el socio. Incluye resumen, la empresa, el modelo de operación, la arquitectura,…

## estudio/ego.md
- `estudio/ego.md` (14) · **Ego, el agente central de ALOIO** · Decidido por Gregory el 2026-10-27 (D-0030 a D-0036). Diseño aprobado en la etapa cero; por construir dentro de este repositorio, en central/, con Python (D-00…
  → `estudio/resumenes-del-vigia.md`, `docs/bitacora/ESTADO.md`, `docs/PLAN.md`

## estudio/empresa.md
- `estudio/empresa.md` (7) · FALTA 3 · **La empresa en detalle** · Texto que estaba en el CLAUDE.md principal y se movió aquí sin cambios el 2026-10-29 (D-0084), para que cada sesión arranque más liviana. El resumen y las regl…
  → `CLAUDE.md`, `estudio/formalizacion.md`, `estudio/plan-sistema-aloio.md`, `clientes/criterios-de-aceptacion.md`, `estudio/capacidades.md`, `estudio/casos/bvt-filtro-de-leads.md`, `proyectos/adjudicado.md`, `estudio/resumenes-del-vigia.md`, `estudio/ego.md`, `central/oficina/personajes/LEEME.md`, `estudio/servicios-y-precios.md`, `estudio/costos-fijos.md`

## estudio/fichas
- `estudio/fichas/README.md` (5) · FALTA 1 · **Fichas de los agentes** · Una ficha por agente: misión, funciones, de quién recibe y a quién entrega, skills de Gedo Mazo, herramientas y permisos, nivel de aprobación por acción (D-005…
  → `estudio/organigrama-empresa.md`, `central/oficina/personajes/LEEME.md`, `estudio/ego.md`
- `estudio/fichas/estado-de-construccion.md` (18) · **Estado de construcción de los agentes (D-0136 (WEB))** · Qué agentes ya existen de verdad y cuáles siguen solo en su ficha. Lo cuida Komugi. Antes de planear cualquier tarea, se mira aquí (regla de /iniciar-sesion, p…
  → `estudio/fichas/examenes/REGLAS.md`, `.claude/agents/kakashi.md`, `.claude/agents/anbu-1-planificador.md`, `.claude/agents/anbu-2-arquitecto.md`, `.claude/agents/anbu-7-revisor-web.md`, `.claude/agents/anbu-8-revisor-de-base-de-datos.md`, `.claude/agents/anbu-10-cazador-de-fallas-silenciosas.md`, `.claude/agents/anbu-12-resolvedor-de-errores.md`, `.claude/agents/anbu-13-probador-web.md`, `.claude/agents/ging.md`, `.claude/agents/dwun-desmontador.md`, `proyectos/reels-studio.md`
- `estudio/fichas/examenes/REGLAS.md` (22) · FALTA 1 · **Reglas de los exámenes de los agentes (D-0170 (WEB))** · Desde el 2026-11-02, a pedido de Gregory: «que sean más rigurosas las preguntas» y que no se califique el mismo que construye. Cambian el paso 3 de la receta d…
  → `estudio/costos-fijos.md`, `estudio/formalizacion.md`, `estudio/fichas/estado-de-construccion.md`
- `estudio/fichas/examenes/anbu-1.md` (0) · FALTA 3 · **Examen de ANBU 1 (Planificador)** · Receta de D-0136 (WEB), punto 4, paso 3: de 3 a 5 preguntas sacadas de su tabla de tareas, con su respuesta correcta. Mide lo mismo que el examen de Ego (D-013…
  → `docs/PLAN.md`, `central/CLAUDE.md`, `docs/especificacion/ego-v1.md`, `CLAUDE.md`
- `estudio/fichas/examenes/anbu-10.md` (0) · FALTA 3 · **Examen de ANBU 10 (Cazador de fallas silenciosas)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`, `proyectos/reels-studio.md`
- `estudio/fichas/examenes/anbu-12.md` (0) · FALTA 3 · **Examen de ANBU 12 (Resolvedor de errores)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`
- `estudio/fichas/examenes/anbu-13.md` (0) · FALTA 3 · **Examen de ANBU 13 (Probador web)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`
- `estudio/fichas/examenes/anbu-15.md` (0) · **Examen de ANBU 15 (Documentador)** · Receta de D-0136 (WEB), punto 4, paso 3: de 3 a 5 preguntas sacadas de su tabla de tareas, con su respuesta correcta. Mide lo mismo que el examen de Ego (D-013…
  → `estudio/metodo-aloio/plantillas/bitacora/sesiones/_PLANTILLA.md`, `estudio/plan-sistema-aloio.md`, `central/CLAUDE.md`, `docs/bitacora/ERRORES.md`, `CLAUDE.md`
- `estudio/fichas/examenes/anbu-2.md` (0) · FALTA 4 · **Examen de ANBU 2 (Arquitecto)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`
- `estudio/fichas/examenes/anbu-4.md` (0) · FALTA 7 · **Examen de ANBU 4 (Guía de pruebas)** · Receta de D-0136 (WEB), punto 4, paso 3: de 3 a 5 preguntas sacadas de su tabla de tareas, con su respuesta correcta. Mide lo mismo que el examen de Ego (D-013…
  → `CLAUDE.md`, `.claude/agents/anbu-4-guia-de-pruebas.md`, `estudio/fichas/examenes/REGLAS.md`
- `estudio/fichas/examenes/anbu-5.md` (0) · FALTA 1 · **Examen de ANBU 5 (Revisor de Python)** · Receta de D-0136 (WEB), punto 4, paso 3: de 3 a 5 preguntas sacadas de su tabla de tareas, con su respuesta correcta. Mide lo mismo que el examen de Ego (D-013…
  → `central/CLAUDE.md`, `.claude/agents/anbu-5-revisor-python.md`
- `estudio/fichas/examenes/anbu-7.md` (0) · FALTA 4 · **Examen de ANBU 7 (Revisor web)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`, `proyectos/reels-studio.md`
- `estudio/fichas/examenes/anbu-8.md` (0) · FALTA 4 · **Examen de ANBU 8 (Revisor de base de datos)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`
- `estudio/fichas/examenes/anbu-9.md` (0) · FALTA 2 · **Examen de ANBU 9 (Revisor de seguridad)** · Receta de D-0136 (WEB), punto 4, paso 3: de 3 a 5 preguntas sacadas de su tabla de tareas, con su respuesta correcta. Mide lo mismo que el examen de Ego (D-013…
  → `central/CLAUDE.md`
- `estudio/fichas/examenes/dwun.md` (0) · FALTA 2 · **Examen de Dwun (Desmontador)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`
- `estudio/fichas/examenes/ging.md` (0) · FALTA 4 · **Examen de Ging (jefe de Desmonte)** · Reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces con otras palabras (a y…
  → `estudio/fichas/examenes/REGLAS.md`
- `estudio/fichas/examenes/kakashi.md` (0) · FALTA 3 · **Examen de Kakashi (jefe de Construcción)** · Primer examen con las reglas de estudio/fichas/examenes/REGLAS.md (D-0170 (WEB)): 10 preguntas de los siete tipos; las críticas (5 a 8) se hicieron dos veces c…
  → `estudio/fichas/examenes/REGLAS.md`, `.claude/agents/kakashi.md`, `estudio/ideas/pruebas-de-intrusion.md`, `docs/planes/2026-11-02-fase-2.md`
- `estudio/fichas/examenes/komugi.md` (2) · FALTA 2 · **Examen de Komugi (Memoria del cerebro)** · Receta de D-0136 (WEB), punto 4, paso 3: de 3 a 5 preguntas sacadas de su tabla de tareas, con su respuesta correcta. Mide lo mismo que el examen de Ego (D-013…
  → `.claude/agents/komugi.md`, `gedo-mazo/CATALOGO.md`

## estudio/formalizacion.md
- `estudio/formalizacion.md` (18) · FALTA 4 · **Formalización de ALOIO STUDIOS (República Dominicana)** · Estado al 2026-10-26: nada formalizado todavía (dicho por Gregory).
  → `estudio/investigaciones/2026-10-27-guia-operativa-filtro.md`, `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`

## estudio/ideas
- `estudio/ideas/LEEME.md` (7) · **Ideas a futuro (D-0125 (WEB))** · Ideas de Gregory que todavía no son proyecto: no tienen fecha ni plan, pero el cerebro las tiene presentes. Cada vez que llega algo nuevo (un repositorio, un v…
- `estudio/ideas/aloio-academy.md` (10) · FALTA 2 · **Idea a futuro: ALOIO Academy** · Guardada el 2026-10-31 (D-0125 (WEB)). Nombre confirmado por Gregory el 2026-11-02: ALOIO Academy («ByAloio» es la firma, no el nombre del producto).
  → `CLAUDE.md`, `estudio/empresa.md`, `estudio/organigrama-empresa.md`, `estudio/metodologia.md`, `estudio/cumplimiento-iso.md`
- `estudio/ideas/auditoria-de-agentes-de-ia.md` (6) · FALTA 2 · **Idea a futuro: servicio de auditoría de agentes de IA para empresas** · Guardada el 2026-11-01 (D-0144 (WEB)). Nombre de trabajo; Gregory no lo ha elegido (suele nombrar las piezas con personajes de anime).
- `estudio/ideas/canal-de-noticias-que-paso.md` (1) · FALTA 1 · **Idea a futuro: «¿Qué pasó?», canal de noticias automatizado** · Guardada el 2026-11-02 (D-0167 (WEB)) a partir de sus conversaciones con Gemini. El nombre «¿Qué pasó?» es de Gregory.
- `estudio/ideas/canales-de-contenido-con-ia.md` (1) · FALTA 1 · **Idea a futuro: canales de contenido hechos con IA** · Guardada el 2026-11-02 (D-0167 (WEB)) a partir de sus Gems de Gemini y sus proyectos de Flow. Nombre de trabajo; Gregory no lo ha elegido.
- `estudio/ideas/domvicio.md` (4) · FALTA 1 · **Idea a futuro: Domvicio** · Guardada el 2026-10-31 (D-0132 (WEB)). Nombre dado por Gregory.
- `estudio/ideas/kage-bunshin.md` (2) · **Idea a futuro: Kage Bunshin** · Pasada aquí el 2026-10-31 (D-0125 (WEB)) desde «Decisiones pendientes de Gregory» de docs/bitacora/ESTADO.md, donde estaba desde el 2026-10-30. Nombre propuest…
  → `docs/bitacora/ESTADO.md`, `estudio/cumplimiento-iso.md`, `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`
- `estudio/ideas/modelos-propios.md` (7) · FALTA 1 · **Idea a futuro: modelos de IA propios (entrenados por ALOIO)** · Guardada el 2026-11-02 (D-0148 (WEB)). Nombre de trabajo; Gregory no lo ha elegido (suele nombrar las piezas con personajes de anime).
  → `estudio/cumplimiento-iso.md`
- `estudio/ideas/preparacion-iso-para-clientes.md` (4) · FALTA 1 · **Idea a futuro: preparación ISO para clientes (servicio)** · Guardada el 2026-11-01 (D-0145 (WEB)). Nombre de trabajo; lo elige Gregory.
  → `estudio/cumplimiento-iso.md`, `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`
- `estudio/ideas/pruebas-de-intrusion.md` (3) · FALTA 1 · **Idea a futuro: servicio de pruebas de intrusión autorizadas (Toji)** · Guardada el 2026-11-03 (D-0172). Viene de la revisión de Claude-Red en claude.ai del 2026-11-03 (conversación «Análisis del repositorio Claude-red», que se que…
- `estudio/ideas/videos-de-producto.md` (0) · FALTA 1 · **Idea a futuro: videos de producto con IA para comercios (TikTok Shop)** · Guardada el 2026-11-02 (D-0167 (WEB)) a partir de sus Gems de Gemini. Nombre de trabajo; Gregory no lo ha elegido.

## estudio/investigaciones
- `estudio/investigaciones/2026-10-27-guia-operativa-filtro.md` (2) · **Guía operativa (Gemini, 2026-10-27): qué se usa y qué no** · Texto completo: 2026-10-27-guia-operativa-gemini.md. Es la primera parte de la investigación que Gregory hizo con Gemini Deep Research (seis áreas: finanzas, l…
  → `docs/bitacora/DECISIONES.md`, `CLAUDE.md`, `estudio/formalizacion.md`
- `estudio/investigaciones/2026-10-27-guia-operativa-gemini.md` (0) · **Manual Operativo, Legal, Financiero y Tecnológico para ALOIO STUDIOS (2026–2027)** · Este informe entrega el plan operativo y la arquitectura de agentes de inteligencia artificial para ALOIO STUDIOS (ByAloio), diseñado para un fundador único qu…
- `estudio/investigaciones/2026-10-28-ecc.md` (4) · **ECC: qué aprovecha ALOIO (2026-10-28, D-0049)** · Fuente: github.com/affaan-m/ECC, versión 2.2.3, licencia MIT («Copyright (c) 2026 Affaan Mustafa»). Revisado en la etapa cero del 2026-10-28. Documento complet…
- `estudio/investigaciones/2026-10-29-hermes-agent.md` (3) · **Hermes Agent → Ego: qué se toma, qué hay que construir y cómo se vigila** · Revisión del 2026-10-29 sobre el código de github.com/NousResearch/hermes-agent (licencia MIT, último cambio revisado: 088f657e, 29-oct-2026). Se clonó solo pa…
  → `central/THIRD_PARTY_NOTICES.md`, `docs/especificacion/ego-v1.md`, `docs/PLAN.md`
- `estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md` (2) · FALTA 1 · **Filtro de la segunda investigación: formatos de la DGII, TSS, plazos y headcoun…** · Lectura del informe de Gemini (2026-10-30-formatos-dgii-tss-gemini.md), comparado con el filtro legal del mismo día (2026-10-30-marco-legal-rd-filtro.md) y con…
- `estudio/investigaciones/2026-10-30-formatos-dgii-tss-gemini.md` (0) · **Investigación de Gemini: formatos de la DGII, TSS, plazos y adaptación de headc…** · Copia del informe que trajo Gregory el 2026-10-30 (prompt en 2026-10-30-prompt-formatos-dgii-tss.md). Es material de consulta, no fuente de verdad: lo que se u…
- `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md` (6) · FALTA 1 · **Filtro de la investigación legal y tributaria de RD (2026-10-30)** · Lectura del informe de Gemini (2026-10-30-marco-legal-rd-gemini.md), comparado con lo decidido en el cerebro y con una comprobación rápida en la web el mismo d…
  → `estudio/formalizacion.md`, `estudio/costos-fijos.md`
- `estudio/investigaciones/2026-10-30-marco-legal-rd-gemini.md` (0) · **Investigación de Gemini: marco legal y tributario de RD para ALOIO (2026-10-30)** · Copia del informe de Gemini Deep Research que trajo Gregory el 2026-10-30 (prompts en 2026-10-30-prompts-leyes-rd.md). Es material de consulta, no fuente de ve…
- `estudio/investigaciones/2026-10-30-prompt-formatos-dgii-tss.md` (0) · **Prompt para Gemini Deep Research: formatos de la DGII, TSS, plazos y adaptación…** · Pedido de Gregory el 2026-10-30. Cubre lo que no trajo la investigación legal (2026-10-30-marco-legal-rd-filtro.md): el detalle técnico para que Mei Mei e Ijic…
- `estudio/investigaciones/2026-10-30-prompts-leyes-rd.md` (1) · **Prompts para Gemini Deep Research: leyes, impuestos y resoluciones de República…** · Pedido de Gregory el 2026-10-30, por recomendación de Yan: que los agentes de Finanzas (Nanami, Mei Mei, Ijichi) y de Legal y registro (Kurapika, Beans, Cheadl…
  → `CLAUDE.md`
- `estudio/investigaciones/2026-11-03-free-claude-code.md` (2) · **Revisión de free-claude-code (2026-11-03)** · Pedida por Gregory en la PC: «este repositorio, analízalo» (github.com/Alishahryar1/free-claude-code). Revisado solo mirando (README, licencia, estructura, avi…
  → `estudio/cumplimiento-iso.md`, `estudio/ideas/auditoria-de-agentes-de-ia.md`, `estudio/ideas/modelos-propios.md`
- `estudio/investigaciones/2026-11-03-jev-pixel-fund.md` (0) · **Guía «How to Build a 24/7 AI Trading System With Jev» → Egos Pixel Fund** · Revisión del 2026-11-03 de un PDF de 13 páginas que mandó Gregory («Analiza esto pa el Pixel»). Comparado con Egos-Pixel-Fund (docs/01, 03, 04, 12, 13 y docs/b…
  → `docs/bitacora/ESTADO.md`, `CLAUDE.md`, `estudio/ideas/modelos-propios.md`
- `estudio/investigaciones/2026-11-03-mirofish.md` (0) · **MiroFish: qué es y de qué le sirve a ALOIO** · Revisión del 2026-11-03 sobre github.com/666ghj/MiroFish (último cambio 7657031, 2-oct-2026). Se clonó solo para leer; no se instaló ni se ejecutó nada. Pedido…
  → `ventas/objeciones.md`
- `estudio/investigaciones/2026-11-05-etapa-cero-filtro.md` (1) · **Filtro de la investigación de la Etapa Cero con Agentes de IA (2026-11-05)** · Lectura del informe de Gemini Deep Research (2026-11-05-etapa-cero-gemini.md), generado a partir del prompt oficial (2026-11-05-prompt-etapa-cero.md), comparad…
  → `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `estudio/metodologia.md`
- `estudio/investigaciones/2026-11-05-etapa-cero-gemini.md` (0) · **Arquitectura de la Etapa Cero: Marco Objetivo de Planificación y Puertas de Cal…** · Para que un agente de programación autónoma (como Claude Code, OpenAI Codex o Gemini Code Assist) construya software empresarial a la medida con calidad y sin…
- `estudio/investigaciones/2026-11-05-prompt-etapa-cero.md` (1) · **Prompt para Gemini Deep Research: qué debe tener una etapa cero (planificación…** · Pedido de Gregory el 2026-11-05 (D-0182): antes de fijar las 10 piezas de la etapa cero, comprobar qué piden las publicaciones oficiales de Anthropic, OpenAI y…
- `estudio/investigaciones/2026-11-06-etapa-cero-comprobacion.md` (3) · **Comprobación de las fuentes dudosas del filtro de la etapa cero (2026-11-06)** · Hecha en claude.ai (WEB) el 2026-11-06, a pedido de Gregory, para cumplir el punto 2 (d) y el punto 3 de D-0183. Revisa los datos sin fuente clara de 2026-11-0…
  → `CLAUDE.md`, `AGENTS.md`, `docs/propuestas/2026-11-06-etapa-cero/metodologia-etapa-cero.md`
- `estudio/investigaciones/2026-11-06-kits-diagnostico.md` (2) · **Revisión de los dos kits de diagnóstico y del prompt AEO regalados a Gregory (2…** · Revisados en claude.ai (WEB) el 2026-11-06. Gregory los recibió de regalo de Divisual Project (Juanpe, youtuber y mentor de IA para empresas, uno de los refere…
  → `CLAUDE.md`
- `estudio/investigaciones/2026-11-06-precios-diagnostico-filtro.md` (0) · **Filtro del informe de Gemini sobre precios del diagnóstico en RD (2026-11-06)** · Lectura de 2026-11-06-precios-diagnostico-gemini.md, comparada con lo decidido en el cerebro (D-0004, D-0005, D-0009, estudio/servicios-y-precios.md) y con los…
  → `estudio/servicios-y-precios.md`
- `estudio/investigaciones/2026-11-06-precios-diagnostico-gemini.md` (0) · **Informe de Gemini Deep Research: mercado de consultoría para pymes en RD (2026-…** · Resultado del prompt 2026-11-06-prompt-precios-diagnostico.md, corrido por Gregory el 2026-11-06. Pasado a texto desde el Word que entregó Gemini (MercadoConsu…
- `estudio/investigaciones/2026-11-06-prompt-precios-diagnostico.md` (0) · **Prompt para Gemini Deep Research: precio del diagnóstico y del mapa de procesos…** · Propuesto en claude.ai (WEB) según D-0182, al comparar el diagnóstico de 50 USD con los kits regalados (2026-11-06-kits-diagnostico.md). Se pega completo en un…
- `estudio/investigaciones/2026-12-18-prompt-como-hacer-manga.md` (1) · **Prompt para Gemini Deep Research: cómo se hace un manga, del guion a la página…** · Propuesto en Claude Code (PC), según D-0182, para el proyecto proyectos/despues-del-abandono.md. Se pega completo en una investigación nueva de Gemini. El resu…
  → `proyectos/despues-del-abandono.md`
- `estudio/investigaciones/README.md` (0) · **Investigaciones** · Aquí se guarda el resultado de cada investigación (Gemini) antes de diseñar los agentes del área. Un archivo por área.

## estudio/kits-de-herramientas.md
- `estudio/kits-de-herramientas.md` (0) · FALTA 1 · **Kits de herramientas** · Inventario sacado de la configuración de los cuatro repositorios (2026-10-26).
  → `proyectos/despues-del-abandono.md`

## estudio/metodo-aloio
- `estudio/metodo-aloio/README.md` (4) · **Kit del método ALOIO** · Versión del kit: v5 (2026-11-05, lecciones de Reels Studio e instalador de agentes en el kit, D-0178; v4 del 2026-11-02; v3 del 2026-11-02; v2 del 2026-10-30;…
  → `AGENTS.md`, `GEMINI.md`, `estudio/metodologia.md`, `docs/PLAN.md`, `CLAUDE.md`, `docs/bitacora/DECISIONES.md`
- `estudio/metodo-aloio/pc/PC-NUEVA.md` (2) · **Una PC nueva: cómo seguir trabajando en ALOIO** · Para Gregory, paso a paso, uno a la vez. Las órdenes van en PowerShell, la terminal de VS Code (E-0024). Al terminar cada paso dice lo que debes ver; si ves ot…
  → `CLAUDE.md`, `estudio/metodo-aloio/README.md`, `estudio/metodologia.md`, `README.md`
- `estudio/metodo-aloio/plantillas/AGENTS.md` (0) · **Instrucciones para agentes de IA (Codex, Cursor, Gemini CLI y otros)** · Este repositorio es de ALOIO STUDIOS. Las instrucciones completas están en CLAUDE.md, en esta misma carpeta: léelo entero antes de hacer nada y síguelo como si…
  → `CLAUDE.md`, `.claude/commands/iniciar-sesion.md`, `.claude/commands/cerrar-sesion.md`
- `estudio/metodo-aloio/plantillas/GEMINI.md` (0) · **Instrucciones para Gemini CLI** · Gemini CLI carga este archivo y, con las dos líneas de abajo, también las instrucciones del proyecto. No copies aquí su contenido: se mantiene en CLAUDE.md (la…
  → `CLAUDE.md`, `AGENTS.md`
- `estudio/metodo-aloio/plantillas/PLAN.md` (1) · **Plan del proyecto** · Cada fase termina solo cuando se cumple su «Terminado significa». No se empieza una fase sin cerrar la anterior, salvo que Gregory lo autorice. Una tarea se ma…
- `estudio/metodo-aloio/plantillas/bitacora/DECISIONES.md` (0) · **Decisiones del proyecto** · Las toma Gregory (o el cliente, en lo suyo). Añadir las nuevas al final.
- `estudio/metodo-aloio/plantillas/bitacora/ERRORES.md` (0) · **Bitácora de errores** · Cada error resuelto se anota en el momento, con su causa raíz. Leer las lecciones activas al iniciar cada sesión.
- `estudio/metodo-aloio/plantillas/bitacora/ESTADO.md` (4) · FALTA 1 · **Estado del proyecto** · Última actualización: AAAA-MM-DD HH:MM · por: (sesión, agente o persona)
  → `docs/PLAN.md`
- `estudio/metodo-aloio/plantillas/bitacora/estado-detalle.md` (0) · FALTA 1 · **Estado del proyecto · detalle** · Lo que no cabe en el ESTADO corto (D-0192 del cerebro). Aquí llega, sin borrarse, lo que deja de estar vigente en ESTADO.md. Si se cerró una fase, su resumen v…
  → `docs/PLAN.md`, `docs/bitacora/historia.md`
- `estudio/metodo-aloio/plantillas/bitacora/historia.md` (0) · **Historia de construcción** · Cómo se construyó este proyecto, fase por fase. Sirve para que Gregory revise en el futuro cómo lo hizo y para la metodología y el portafolio. Se reconstruye u…
- `estudio/metodo-aloio/plantillas/bitacora/sesiones/_PLANTILLA.md` (1) · FALTA 1 · **Sesión AAAA-MM-DD HH:MM** · - Objetivo acordado con Gregory:
- `estudio/metodo-aloio/plantillas/claude/commands/cerrar-sesion.md` (1) · **cerrar-sesion** · description: Cierra la sesión guardando memoria, errores, decisiones y estado (método ALOIO)
  → `docs/bitacora/ERRORES.md`, `docs/bitacora/DECISIONES.md`, `docs/bitacora/historia.md`, `docs/bitacora/ESTADO.md`, `docs/bitacora/estado-detalle.md`
- `estudio/metodo-aloio/plantillas/claude/commands/iniciar-sesion.md` (3) · **iniciar-sesion** · description: Inicia una sesión de trabajo con el método ALOIO
  → `docs/metodo-aloio/README.md`, `docs/bitacora/ERRORES.md`, `estudio/fichas/estado-de-construccion.md`, `estudio/fichas/examenes/REGLAS.md`
- `estudio/metodo-aloio/plantillas/cumplimiento-iso.md` (6) · **Mapa de cumplimiento ISO de este proyecto** · Plantilla del método ALOIO (D-0145 (WEB)). Todo lo que ALOIO construye, para sí o para un cliente, se construye listo para ISO/IEC 27001 (seguridad), ISO/IEC 4…
- `estudio/metodo-aloio/plantillas/especificacion.md` (1) · FALTA 1 · **Especificación · (nombre del proyecto)** · Plantilla de la etapa cero (D-0183 y D-0189 del cerebro; detalle en docs/metodo-aloio/METODO.md, «La etapa cero completa»). Un agente no debe tener que adivina…
  → `docs/bitacora/DECISIONES.md`, `docs/PLAN.md`
- `estudio/metodo-aloio/plantillas/etapa-cero-cierre.md` (1) · **Cierre de la etapa cero · (nombre del proyecto)** · Las 6 puertas (D-0183 y D-0189 del cerebro). Se revisan al terminar la fase 5. Si una no pasa, se vuelve a la pieza que falla. Cada casilla, con quién la revis…
  → `docs/PLAN.md`
- `estudio/metodo-aloio/plantillas/seccion-claude.md` (1) · **seccion-claude** · Este proyecto trabaja con el método ALOIO de ALOIO STUDIOS. Si algo de este archivo lo contradice, manda esta sección; si una skill lo contradice, mandan esta…
  → `docs/PLAN.md`, `docs/metodo-aloio/README.md`
- `estudio/metodo-aloio/regularizar/adjudicado.md` (0) · **Regularizar ADJUDICADO con el método ALOIO v1** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. Antes de tocar nada, lee el procedimiento general en docs/met…
  → `docs/metodo-aloio/README.md`, `CLAUDE.md`, `docs/PLAN.md`, `docs/bitacora/ESTADO.md`, `docs/bitacora/ERRORES.md`, `docs/bitacora/DECISIONES.md`, `docs/bitacora/historia.md`
- `estudio/metodo-aloio/regularizar/j-rod.md` (0) · FALTA 2 · **Regularizar J-ROD con el método ALOIO v1** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. Antes de tocar nada, lee el procedimiento general en docs/met…
  → `docs/metodo-aloio/README.md`, `CLAUDE.md`, `docs/PLAN.md`, `docs/bitacora/historia.md`
- `estudio/metodo-aloio/regularizar/pixel-fund.md` (0) · **Regularizar Pixel Fund con el método ALOIO v1** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. Antes de tocar nada, lee el procedimiento general en docs/met…
  → `docs/metodo-aloio/README.md`, `CLAUDE.md`, `docs/bitacora/ESTADO.md`, `docs/bitacora/historia.md`
- `estudio/metodo-aloio/regularizar/reels-studio.md` (0) · **Regularizar Reels Studio (Best Vacations Tours) con el método ALOIO v1** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. Antes de tocar nada, lee el procedimiento general en docs/met…
  → `docs/metodo-aloio/README.md`, `CLAUDE.md`, `docs/bitacora/ESTADO.md`, `docs/PLAN.md`, `docs/bitacora/historia.md`
- `estudio/metodo-aloio/regularizar/v2.md` (1) · **Método ALOIO v2: la línea de agentes en el diario** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo (en el proyecto se llama REGULARIZAR-METODO-ALOIO.md). Es un c…
  → `docs/bitacora/sesiones/_PLANTILLA.md`, `.claude/commands/cerrar-sesion.md`, `docs/bitacora/DECISIONES.md`
- `estudio/metodo-aloio/regularizar/v3.md` (1) · FALTA 1 · **Método ALOIO v3: agentes al iniciar, archivos para otras herramientas, mapa ISO…** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo (en el proyecto se llama REGULARIZAR-METODO-ALOIO.md). Es un c…
  → `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.claude/commands/iniciar-sesion.md`, `estudio/fichas/estado-de-construccion.md`, `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`, `docs/bitacora/DECISIONES.md`
- `estudio/metodo-aloio/regularizar/v4.md` (2) · FALTA 3 · **Método ALOIO v4: una rama de trabajo por sesión** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo (en el proyecto se llama REGULARIZAR-METODO-ALOIO.md). Es un c…
  → `.claude/commands/iniciar-sesion.md`, `.claude/commands/cerrar-sesion.md`, `docs/bitacora/ESTADO.md`, `docs/PLAN.md`, `estudio/metodo-aloio/plantillas/bitacora/ESTADO.md`, `estudio/metodologia.md`, `docs/bitacora/DECISIONES.md`
- `estudio/metodo-aloio/regularizar/v5.md` (0) · **Método ALOIO v5: dos lecciones de Reels Studio en el inicio de sesión** · Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo (en el proyecto se llama REGULARIZAR-METODO-ALOIO.md). Es un c…
  → `.claude/commands/iniciar-sesion.md`, `estudio/metodo-aloio/plantillas/claude/commands/iniciar-sesion.md`, `docs/bitacora/DECISIONES.md`

## estudio/metodologia.md
- `estudio/metodologia.md` (19) · **Método ALOIO** · Versión de trabajo diario (v1, 2026-10-27, D-0038; v2, 2026-10-30, D-0120: línea de agentes en el diario; v3, 2026-11-02, D-0152: qué agentes hacen falta al in…
  → `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `docs/PLAN.md`, `estudio/capacidades.md`, `docs/bitacora/DECISIONES.md`, `estudio/fichas/estado-de-construccion.md`, `estudio/metodo-aloio/README.md`, `docs/bitacora/historia.md`

## estudio/modelos-gratis.md
- `estudio/modelos-gratis.md` (2) · FALTA 1 · **Usos de los modelos gratis (D-0173)** · Anotado el 2026-11-03 a pedido de Gregory («okey, anótalos»). Lista viva: el radar de ideas (Kite) la compara con lo nuevo que aparezca, y cada uso nuevo se de…
  → `estudio/costos-fijos.md`, `estudio/formalizacion.md`, `estudio/fichas/examenes/REGLAS.md`, `docs/PLAN.md`, `estudio/ideas/canal-de-noticias-que-paso.md`

## estudio/organigrama-empresa.md
- `estudio/organigrama-empresa.md` (10) · **Organigrama de la empresa (v3, 2026-10-29)** · Parte del organigrama v2 (aprobado el 2026-10-28, D-0055) y le suma dos departamentos: Seguridad y auditoría (D-0085) y Desmonte (D-0092). La propuesta de 17 a…
  → `estudio/agentes-por-departamento.md`

## estudio/organigrama-y-panel.md
- `estudio/organigrama-y-panel.md` (0) · FALTA 1 · **Organigrama de agentes y panel de control (PROPUESTA, 2026-10-26)** · Estado: propuesta dibujada, pendiente de aprobación de Gregory. Nada construido todavía.

## estudio/plan-sistema-aloio.md
- `estudio/plan-sistema-aloio.md` (15) · FALTA 4 · **Plan maestro de ALOIO** · Actualizado el 2026-11-02 con todo lo decidido hasta D-0120 y D-0118 (WEB) (las de la web D-0149 (WEB) a D-0140 (WEB) aún no están en el repositorio, E-0018).…
  → `docs/PLAN.md`, `gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-clientes-y-entrega.md`, `estudio/servicios-y-precios.md`, `estudio/metodologia.md`, `docs/planes/2026-11-02-fase-2.md`, `estudio/formalizacion.md`, `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`, `docs/bitacora/ESTADO.md`, `CLAUDE.md`, `estudio/organigrama-empresa.md`, `docs/especificacion/ego-v1.md`, `docs/especificacion/oficina-3d.md`, `tablero/README.md`, `docs/bitacora/DECISIONES.md`

## estudio/referencias
- `estudio/referencias/agentes-ia-3d.md` (3) · **Referencia: Agentes IA 3D (revisado el 2026-10-27)** · Repositorio público de Ederland Studio: https://github.com/ederland/AgentesIA3D (licencia MIT, último cambio 2026-10-14, 66 archivos, unas 8.000 líneas). Grego…
- `estudio/referencias/arana-cerebro.md` (2) · FALTA 2 · **Referencia: la araña del cerebro (revisado el 2026-10-28)** · Video que inspiró la araña de ALOIO: «Comenta ARAÑA y te envío la guía por DM» (reel vertical de 51 segundos de un creador de contenido; Gregory lo guarda en s…
  → `CLAUDE.md`, `central/oficina/cerebro/LEEME.md`

## estudio/resumenes-del-vigia.md
- `estudio/resumenes-del-vigia.md` (7) · **Resúmenes del vigía de ALOIO (decidido el 2026-10-26)** · Desde el 2026-10-27 la función de vigía la cumple Ego, el agente central (D-0030). Ver estudio/ego.md.
  → `estudio/ego.md`

## estudio/servicios-y-precios.md
- `estudio/servicios-y-precios.md` (17) · FALTA 7 · **Servicios y precios** · Estado: incompleto. Lo que sigue es lo que Gregory ha definido; todo lo demás es FALTA.
  → `estudio/casos/bvt-filtro-de-leads.md`

## estudio/vigilancia
- `estudio/vigilancia/anthropic-blog/2026-11-02.md` (1) · **Blog de ingeniería de Anthropic · revisión del 2026-11-02** · Primera vuelta de la tarea semanal (D-0140 (WEB)): cubre lo publicado en los últimos 60 días (del 3 de septiembre al 2 de noviembre de 2026). En la página del…
- `estudio/vigilancia/anthropic-blog/2026-11-09.md` (0) · **Blog de ingeniería de Anthropic · revisión del 2026-11-09** · Revisión semanal (D-0140 (WEB)) de lo publicado después del 13 de octubre de 2026 («Redesigning source control at Anthropic»). En la página del blog apareció u…
  → `CLAUDE.md`, `estudio/ideas/aloio-academy.md`, `estudio/ideas/auditoria-de-agentes-de-ia.md`
- `estudio/vigilancia/anthropic-blog/2026-11-16.md` (0) · FALTA 1 · **Blog de ingeniería de Anthropic · revisión del 2026-11-16** · Revisión semanal (D-0140 (WEB)) de lo publicado después del 6 de noviembre de 2026 («The components of agent memory»). En la página del blog apareció una publi…
  → `estudio/fichas/examenes/REGLAS.md`, `estudio/ideas/auditoria-de-agentes-de-ia.md`, `estudio/ideas/aloio-academy.md`, `estudio/ideas/modelos-propios.md`
- `estudio/vigilancia/anthropic-blog/2026-11-23.md` (0) · **Blog de ingeniería de Anthropic · revisión del 2026-11-23** · Revisión semanal (D-0140 (WEB)) de lo publicado después del 13 de noviembre de 2026 («Building strong safety evaluations»).
- `estudio/vigilancia/anthropic-blog/2026-11-30.md` (0) · **Blog de ingeniería de Anthropic · revisión del 2026-11-30** · Revisión semanal (D-0140 (WEB)) de lo publicado después del 13 de noviembre de 2026 («Building strong safety evaluations»). En la página del blog (https://www.…
  → `estudio/metodologia.md`, `estudio/fichas/examenes/REGLAS.md`, `estudio/cumplimiento-iso.md`
- `estudio/vigilancia/anthropic-blog/2026-12-07.md` (0) · **Blog de ingeniería de Anthropic · revisión del 2026-12-07** · Revisión semanal (D-0140 (WEB)) de lo publicado después del 25 de noviembre de 2026 («Migrating our Messages API to Rust»).
- `estudio/vigilancia/anthropic-blog/2026-12-14.md` (0) · **Blog de ingeniería de Anthropic · revisión del 2026-12-14** · Revisión semanal (D-0140 (WEB)) de lo publicado después del 25 de noviembre de 2026 («Migrating our Messages API to Rust»).
- `estudio/vigilancia/anthropic-blog/LEEME.md` (0) · **Vigilancia del blog de ingeniería de Anthropic (D-0140 (WEB))** · Cada lunes una tarea programada revisa anthropic.com/engineering («Engineering at Anthropic») desde la publicación anotada en ULTIMA-REVISION, y deja aquí una…
- `estudio/vigilancia/hermes/2026-11-03.md` (0) · **Hermes Agent · revisión del 2026-11-03** · Revisado desde 088f657e (29-oct) hasta 6112c2ad (2-nov): 890 cambios. Se clonó solo para leer; no se instaló ni se ejecutó nada.
- `estudio/vigilancia/hermes/2026-11-16.md` (0) · **Hermes Agent · revisión del 2026-11-16** · Revisado desde 6112c2ad (2-nov) hasta 4162ecf1 (15-nov): unos 11 300 cambios en dos semanas. Se clonó solo para leer; no se instaló ni se ejecutó nada.
- `estudio/vigilancia/hermes/2026-12-01.md` (0) · **Hermes Agent · revisión del 2026-12-01** · Revisado desde 4162ecf1 (15-nov) hasta 187388bd (1-dic): unos 6 700 cambios en dos semanas. Se clonó solo para leer; no se instaló ni se ejecutó nada.
- `estudio/vigilancia/hermes/2026-12-15.md` (0) · **Hermes Agent · revisión del 2026-12-15** · Revisado desde 187388bd (1-dic) hasta f40cda17 (15-dic): 9 855 cambios en dos semanas, unos 5 070 de ellos arreglos. Se clonó solo para leer; no se instaló ni…
- `estudio/vigilancia/hermes/LEEME.md` (0) · **Vigilancia de Hermes Agent (D-0081)** · Cada quince días (los días 1 y 15 de cada mes; antes era cada lunes, cambio pedido por Gregory el 2026-11-03) una tarea programada revisa github.com/NousResear…
  → `estudio/investigaciones/2026-10-29-hermes-agent.md`

## gedo-mazo
- `gedo-mazo/CATALOGO.md` (10) · **Catálogo de Gedo Mazo** · Gedo Mazo es la biblioteca única de agentes y skills de ALOIO STUDIOS (D-0030, D-0053): lo que saben todos nuestros agentes vive aquí.
  → `estudio/investigaciones/2026-10-28-ecc.md`, `.claude/agents/komugi.md`
- `gedo-mazo/ORIGEN.md` (5) · FALTA 1 · **Origen de lo que hay en Gedo Mazo** · Cada fuente con su licencia y qué se puede hacer con ella (D-0096). Al copiar la primera skill de una fuente, su aviso de licencia se guarda tal cual en licenc…
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/LEEME.md` (0) · FALTA 1 · **Fichas y skills aprobadas el 2026-10-30 (copia de los documentos de Claude)** · Arreglo de E-0012. Hasta hoy, las fichas de los agentes y las listas de skills aprobadas (D-0100, D-0101, D-0102) solo estaban en documentos de Claude hechos d…
  → `estudio/ego.md`, `docs/bitacora/DECISIONES.md`
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/ficha-ego.md` (0) · FALTA 1 · **Ficha de Ego: especialidades propias** · 2026-10-30 · @gregory mota Morillo
  → `docs/PLAN.md`, `estudio/ego.md`
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-clientes-y-entrega.md` (1) · FALTA 6 · **Fichas de agentes · Clientes y entrega** · 2026-10-28 · @gregory mota Morillo
  → `estudio/capacidades.md`, `estudio/servicios-y-precios.md`
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-comercial-y-marca.md` (0) · FALTA 5 · **Fichas de agentes · Comercial y marca** · 2026-10-28 · @gregory mota Morillo
  → `estudio/capacidades.md`, `ventas/README.md`, `ventas/objeciones.md`, `clientes/criterios-de-aceptacion.md`, `marketing/guion-ejemplo-adjudicado.md`
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-construccion-seguridad-desmonte.md` (0) · **Fichas de agentes: Construcción y Seguridad y auditoría** · 2026-10-29 · @gregory mota Morillo
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-estudio-y-metodo.md` (0) · FALTA 5 · **Fichas de agentes · Estudio y método** · 2026-10-29 · @gregory mota Morillo
  → `estudio/costos-fijos.md`, `estudio/formalizacion.md`, `CLAUDE.md`, `estudio/capacidades.md`
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-finanzas-y-legal.md` (0) · FALTA 1 · **Fichas de agentes · Finanzas y Legal** · 2026-10-28 · @gregory mota Morillo
  → `estudio/formalizacion.md`, `estudio/costos-fijos.md`, `estudio/investigaciones/2026-10-27-guia-operativa-filtro.md`, `estudio/capacidades.md`
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/guion-recepcion-hinata.md` (0) · FALTA 1 · **Guion de Recepción (Hinata)** · 2026-10-30 · @gregory mota Morillo
  → `ventas/objeciones.md`
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/skills-construccion.md` (0) · **Skills para el equipo de Construcción: revisión completa** · 2026-10-30 · @gregory mota Morillo
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/skills-demas-agentes.md` (0) · **Skills para los demás agentes: revisión completa** · 2026-10-30 · @gregory mota Morillo
- `gedo-mazo/agentes/empresa/aprobado-2026-10-30/skills-jefes.md` (0) · **Skills para los jefes de área: revisión completa** · 2026-10-30 · @gregory mota Morillo
  → `ventas/objeciones.md`
- `gedo-mazo/borradores/rd/LEEME.md` (0) · FALTA 1 · **Borradores de las skills de República Dominicana (D-0111)** · Escritos el 2026-10-30 desde la nube. Todavía no entraron a Gedo Mazo: falta la aduana completa del CATALOGO.md (escaneo con SkillSpector, lectura de hallazgos…
  → `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`, `estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md`, `estudio/formalizacion.md`
- `gedo-mazo/borradores/rd/finanzas/calendario-fiscal-rd/SKILL.md` (0) · **Calendario fiscal de República Dominicana** · name: "finanzas:calendario-fiscal-rd"
- `gedo-mazo/borradores/rd/finanzas/formatos-dgii/SKILL.md` (0) · FALTA 1 · **Formatos de la DGII y el IR-17** · name: "finanzas:formatos-dgii"
- `gedo-mazo/borradores/rd/finanzas/impuestos-rd/SKILL.md` (0) · FALTA 4 · **Impuestos en República Dominicana** · name: "finanzas:impuestos-rd"
- `gedo-mazo/borradores/rd/finanzas/nomina-rd/SKILL.md` (0) · FALTA 1 · **Nómina y contratación en República Dominicana** · name: "finanzas:nomina-rd"
- `gedo-mazo/borradores/rd/finanzas/registro-contable-rd/SKILL.md` (0) · FALTA 2 · **Registro contable en República Dominicana** · name: "finanzas:registro-contable-rd"
- `gedo-mazo/borradores/rd/finanzas/vigilancia-normativa-rd/SKILL.md` (0) · **Vigilancia de las normas de República Dominicana** · name: "finanzas:vigilancia-normativa-rd"
- `gedo-mazo/borradores/rd/legal-y-registro/contratos-rd/SKILL.md` (0) · FALTA 3 · **Contratos de ALOIO en República Dominicana** · name: "legal-y-registro:contratos-rd"
- `gedo-mazo/borradores/rd/legal-y-registro/formalizar-srl-rd/SKILL.md` (0) · FALTA 4 · **Formalizar una SRL en República Dominicana** · name: "legal-y-registro:formalizar-srl-rd"
- `gedo-mazo/borradores/web-2026-10-31/LEEME.md` (0) · **Borradores de skills sacadas de los repositorios revisados en la web (D-0122 (W…** · Escritos el 2026-10-31 desde la nube, a pedido de Gregory («quiero que todas esas nuevas habilidades que hemos sacado de estos repositorios pasen al Gedo Mazo…
  → `gedo-mazo/reserva.md`
- `gedo-mazo/borradores/web-2026-10-31/asignacion-por-agente.md` (2) · **Asignación por agente · actualización general del 2026-10-31 (D-0122 (WEB))** · Qué skill nueva recibe cada agente y qué mejora en lo que ya tenía diseñado. Para aplicar en VS Code sobre las fichas de gedo-mazo/agentes/empresa/aprobado-202…
- `gedo-mazo/borradores/web-2026-10-31/construccion/caja-con-terminal/SKILL.md` (0) · **Caja con terminal** · name: "construccion:caja-con-terminal"
- `gedo-mazo/borradores/web-2026-10-31/ego/incidentes-y-escalamientos/SKILL.md` (0) · **Incidentes y escalamientos** · name: "ego:incidentes-y-escalamientos"
- `gedo-mazo/borradores/web-2026-10-31/ego/tareas-programadas-con-limites/SKILL.md` (0) · **Tareas programadas con límites** · name: "ego:tareas-programadas-con-limites"
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/busqueda-en-tres-pasos/SKILL.md` (0) · **Búsqueda en tres pasos** · name: "estudio-y-metodo:busqueda-en-tres-pasos"
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/ciclo-de-aprendizaje/SKILL.md` (2) · **Ciclo de aprendizaje** · name: "estudio-y-metodo:ciclo-de-aprendizaje"
  → `docs/bitacora/ERRORES.md`
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/equipo-desde-archivo/SKILL.md` (0) · **Equipo desde archivo** · name: "estudio-y-metodo:equipo-desde-archivo"
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/lectura-web-ligera/SKILL.md` (0) · **Lectura web ligera** · name: "estudio-y-metodo:lectura-web-ligera"
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/memoria-de-agente/SKILL.md` (2) · **Memoria de agente** · name: "estudio-y-metodo:memoria-de-agente"
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/radar-de-ideas/SKILL.md` (2) · **Radar de ideas** · name: "estudio-y-metodo:radar-de-ideas"
  → `estudio/ideas/LEEME.md`, `gedo-mazo/reserva.md`
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/reporte-sin-adivinar/SKILL.md` (2) · FALTA 2 · **Reporte sin adivinar** · name: "estudio-y-metodo:reporte-sin-adivinar"
- `gedo-mazo/borradores/web-2026-10-31/reserva-web.md` (5) · **Filas para gedo-mazo/reserva.md (desde la web, 2026-10-31)** · Para copiar a gedo-mazo/reserva.md en VS Code, con el mismo formato (desde la nube no se edita ese archivo, para no chocar con el trabajo de la PC). Incluye lo…
  → `gedo-mazo/reserva.md`, `estudio/ideas/aloio-academy.md`
- `gedo-mazo/borradores/web-2026-10-31/seguridad-y-auditoria/datos-privados/SKILL.md` (0) · **Datos privados** · name: "seguridad-y-auditoria:datos-privados"
- `gedo-mazo/borradores/web-2026-10-31/seguridad-y-auditoria/puerta-unica-de-acciones/SKILL.md` (0) · **Puerta única de acciones** · name: "seguridad-y-auditoria:puerta-unica-de-acciones"
- `gedo-mazo/borradores/web-2026-10-31/seguridad-y-auditoria/sobre-de-contenido-externo/SKILL.md` (0) · **Sobre de contenido externo** · name: "seguridad-y-auditoria:sobre-de-contenido-externo"
- `gedo-mazo/borradores/web-2026-10-31/seguridad-y-auditoria/vigilante-sin-ia/SKILL.md` (0) · **Vigilante sin IA** · name: "seguridad-y-auditoria:vigilante-sin-ia"
- `gedo-mazo/escaneos/comercial-y-marca/agente-marketing-agent.md` (0) · **Escaneo de comercial-y-marca:marketing-agent (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/marketing-agent.md.
- `gedo-mazo/escaneos/construccion/accessibility.md` (0) · **Escaneo de construccion:accessibility** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/accessibility/.
- `gedo-mazo/escaneos/construccion/adversarial-ux-test.md` (0) · **Escaneo de construccion:adversarial-ux-test** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), optional-skills/dogfood/adversarial-ux-test/.
- `gedo-mazo/escaneos/construccion/agent-harness-construction.md` (0) · **Escaneo de construccion:agent-harness-construction** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/agent-harness-construction/.
- `gedo-mazo/escaneos/construccion/agent-introspection-debugging.md` (0) · **Escaneo de construccion:agent-introspection-debugging** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/agent-introspection-debugging/.
- `gedo-mazo/escaneos/construccion/agent-security-hardening.md` (0) · **Escaneo de construccion:agent-security-hardening** · - Fuente: ECC (affaan-m/ECC), commit 159e3899 del 2026-10-16 (salió después de la v2.2.3), skills/agent-security-hardening/.
- `gedo-mazo/escaneos/construccion/agente-architect.md` (0) · **Escaneo de construccion:architect (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/architect.md.
- `gedo-mazo/escaneos/construccion/agente-build-error-resolver.md` (0) · **Escaneo de construccion:build-error-resolver (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/build-error-resolver.md.
- `gedo-mazo/escaneos/construccion/agente-code-architect.md` (0) · **Escaneo de construccion:code-architect (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/code-architect.md.
- `gedo-mazo/escaneos/construccion/agente-code-explorer.md` (0) · **Escaneo de construccion:code-explorer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/code-explorer.md.
- `gedo-mazo/escaneos/construccion/agente-code-reviewer.md` (0) · **Escaneo de construccion:code-reviewer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/code-reviewer.md.
- `gedo-mazo/escaneos/construccion/agente-code-simplifier.md` (0) · **Escaneo de construccion:code-simplifier (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/code-simplifier.md.
- `gedo-mazo/escaneos/construccion/agente-database-reviewer.md` (0) · **Escaneo de construccion:database-reviewer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/database-reviewer.md.
- `gedo-mazo/escaneos/construccion/agente-e2e-runner.md` (0) · **Escaneo de construccion:e2e-runner (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/e2e-runner.md.
- `gedo-mazo/escaneos/construccion/agente-fastapi-reviewer.md` (0) · **Escaneo de construccion:fastapi-reviewer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/fastapi-reviewer.md.
- `gedo-mazo/escaneos/construccion/agente-planner.md` (0) · **Escaneo de construccion:planner (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/planner.md.
- `gedo-mazo/escaneos/construccion/agente-python-reviewer.md` (0) · **Escaneo de construccion:python-reviewer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/python-reviewer.md.
- `gedo-mazo/escaneos/construccion/agente-react-reviewer.md` (0) · **Escaneo de construccion:react-reviewer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/react-reviewer.md.
  → `CLAUDE.md`
- `gedo-mazo/escaneos/construccion/agente-security-reviewer.md` (0) · **Escaneo de construccion:security-reviewer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/security-reviewer.md.
- `gedo-mazo/escaneos/construccion/agente-seo-specialist.md` (0) · **Escaneo de construccion:seo-specialist (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/seo-specialist.md.
- `gedo-mazo/escaneos/construccion/agente-silent-failure-hunter.md` (0) · **Escaneo de construccion:silent-failure-hunter (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/silent-failure-hunter.md.
- `gedo-mazo/escaneos/construccion/agente-tdd-guide.md` (0) · **Escaneo de construccion:tdd-guide (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/tdd-guide.md.
- `gedo-mazo/escaneos/construccion/agente-typescript-reviewer.md` (0) · **Escaneo de construccion:typescript-reviewer (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/typescript-reviewer.md.
- `gedo-mazo/escaneos/construccion/agentic-engineering.md` (0) · **Escaneo de construccion:agentic-engineering** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/agentic-engineering/.
- `gedo-mazo/escaneos/construccion/ai-regression-testing.md` (0) · **Escaneo de construccion:ai-regression-testing** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/ai-regression-testing/.
- `gedo-mazo/escaneos/construccion/api-design.md` (0) · **Escaneo de construccion:api-design** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/api-design/.
- `gedo-mazo/escaneos/construccion/blueprint.md` (0) · **Escaneo de construccion:blueprint** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/blueprint/.
- `gedo-mazo/escaneos/construccion/brownfield-retrospective.md` (0) · **Escaneo de construccion:brownfield-retrospective** · - Fuente: ECC (affaan-m/ECC), commit 159e3899 del 2026-10-16 (salió después de la v2.2.3), skills/brownfield-retrospective/.
- `gedo-mazo/escaneos/construccion/browser-qa.md` (0) · **Escaneo de construccion:browser-qa** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/browser-qa/.
- `gedo-mazo/escaneos/construccion/canary-watch.md` (0) · **Escaneo de construccion:canary-watch** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/canary-watch/.
- `gedo-mazo/escaneos/construccion/click-path-audit.md` (0) · **Escaneo de construccion:click-path-audit** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/click-path-audit/.
- `gedo-mazo/escaneos/construccion/codebase-onboarding.md` (1) · **Escaneo de construccion:codebase-onboarding** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/codebase-onboarding/.
- `gedo-mazo/escaneos/construccion/coding-standards.md` (0) · **Escaneo de construccion:coding-standards** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/coding-standards/.
- `gedo-mazo/escaneos/construccion/contract-first.md` (0) · **Escaneo de construccion:contract-first** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/contract-first/.
- `gedo-mazo/escaneos/construccion/conventional-commit-review.md` (0) · **Escaneo de construccion:conventional-commit-review** · - Fuente: ECC (affaan-m/ECC), commit 159e3899 del 2026-10-16 (salió después de la v2.2.3), skills/conventional-commit-review/.
- `gedo-mazo/escaneos/construccion/database-migrations.md` (0) · **Escaneo de construccion:database-migrations** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/database-migrations/.
- `gedo-mazo/escaneos/construccion/deployment-patterns.md` (0) · **Escaneo de construccion:deployment-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/deployment-patterns/.
- `gedo-mazo/escaneos/construccion/design-system.md` (0) · **Escaneo de construccion:design-system** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/design-system/.
- `gedo-mazo/escaneos/construccion/docker-patterns.md` (0) · **Escaneo de construccion:docker-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/docker-patterns/.
- `gedo-mazo/escaneos/construccion/dogfood.md` (0) · **Escaneo de construccion:dogfood** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), skills/software-development/dogfood/ (con references/issue-taxonomy.md…
- `gedo-mazo/escaneos/construccion/e2e-testing.md` (0) · **Escaneo de construccion:e2e-testing** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/e2e-testing/.
- `gedo-mazo/escaneos/construccion/error-handling.md` (0) · **Escaneo de construccion:error-handling** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/error-handling/.
- `gedo-mazo/escaneos/construccion/eval-harness.md` (0) · **Escaneo de construccion:eval-harness** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/eval-harness/.
- `gedo-mazo/escaneos/construccion/fastapi-patterns.md` (0) · **Escaneo de construccion:fastapi-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/fastapi-patterns/.
- `gedo-mazo/escaneos/construccion/frontend-design-direction.md` (0) · **Escaneo de construccion:frontend-design-direction** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/frontend-design-direction/.
- `gedo-mazo/escaneos/construccion/frontend-patterns.md` (0) · **Escaneo de construccion:frontend-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/frontend-patterns/.
- `gedo-mazo/escaneos/construccion/git-workflow.md` (0) · **Escaneo de construccion:git-workflow** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/git-workflow/.
- `gedo-mazo/escaneos/construccion/hexagonal-architecture.md` (0) · **Escaneo de construccion:hexagonal-architecture** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/hexagonal-architecture/.
- `gedo-mazo/escaneos/construccion/inherit-legacy-style.md` (0) · **Escaneo de construccion:inherit-legacy-style** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/inherit-legacy-style/.
- `gedo-mazo/escaneos/construccion/intent-driven-development.md` (0) · **Escaneo de construccion:intent-driven-development** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/intent-driven-development/.
- `gedo-mazo/escaneos/construccion/loop-design-check.md` (0) · **Escaneo de construccion:loop-design-check** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/loop-design-check/.
- `gedo-mazo/escaneos/construccion/make-interfaces-feel-better.md` (0) · **Escaneo de construccion:make-interfaces-feel-better** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/make-interfaces-feel-better/.
- `gedo-mazo/escaneos/construccion/mcp-dependency-review.md` (0) · **Escaneo de construccion:mcp-dependency-review** · - Fuente: ECC (affaan-m/ECC), commit 159e3899 del 2026-10-16 (salió después de la v2.2.3), .agents/skills/mcp-dependency-review/.
- `gedo-mazo/escaneos/construccion/mcp-server-patterns.md` (0) · **Escaneo de construccion:mcp-server-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/mcp-server-patterns/.
- `gedo-mazo/escaneos/construccion/nestjs-patterns.md` (0) · **Escaneo de construccion:nestjs-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/nestjs-patterns/.
- `gedo-mazo/escaneos/construccion/node-inspect-debugger.md` (0) · **Escaneo de construccion:node-inspect-debugger** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), skills/software-development/node-inspect-debugger/.
- `gedo-mazo/escaneos/construccion/observability-and-reliability.md` (0) · **Escaneo de construccion:observability-and-reliability** · - Fuente: headcount (cbrock84/headcount), plugin de Tecnología, commit 7d3ddf1, plugins/technology/skills/observability-and-reliability/.
- `gedo-mazo/escaneos/construccion/postgres-patterns.md` (0) · **Escaneo de construccion:postgres-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/postgres-patterns/.
- `gedo-mazo/escaneos/construccion/prisma-patterns.md` (0) · **Escaneo de construccion:prisma-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/prisma-patterns/.
- `gedo-mazo/escaneos/construccion/product-capability.md` (0) · **Escaneo de construccion:product-capability** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/product-capability/.
- `gedo-mazo/escaneos/construccion/product-lens.md` (0) · **Escaneo de construccion:product-lens** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/product-lens/.
- `gedo-mazo/escaneos/construccion/production-audit.md` (0) · **Escaneo de construccion:production-audit** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/production-audit/.
- `gedo-mazo/escaneos/construccion/prompt-caching-strategy.md` (0) · **Escaneo de construccion:prompt-caching-strategy** · - Fuente: ECC (affaan-m/ECC), commit 159e3899 del 2026-10-16 (salió después de la v2.2.3), skills/prompt-caching-strategy/.
- `gedo-mazo/escaneos/construccion/python-debugpy.md` (0) · **Escaneo de construccion:python-debugpy** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), skills/software-development/python-debugpy/.
- `gedo-mazo/escaneos/construccion/python-patterns.md` (0) · **Escaneo de construccion:python-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/python-patterns/.
- `gedo-mazo/escaneos/construccion/python-testing.md` (0) · **Escaneo de construccion:python-testing** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/python-testing/.
- `gedo-mazo/escaneos/construccion/react-patterns.md` (0) · **Escaneo de construccion:react-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/react-patterns/.
- `gedo-mazo/escaneos/construccion/react-performance.md` (0) · **Escaneo de construccion:react-performance** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/react-performance/.
- `gedo-mazo/escaneos/construccion/react-testing.md` (0) · **Escaneo de construccion:react-testing** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/react-testing/.
- `gedo-mazo/escaneos/construccion/redis-patterns.md` (0) · **Escaneo de construccion:redis-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/redis-patterns/.
- `gedo-mazo/escaneos/construccion/regex-vs-llm-structured-text.md` (0) · **Escaneo de construccion:regex-vs-llm-structured-text** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/regex-vs-llm-structured-text/.
- `gedo-mazo/escaneos/construccion/safety-guard.md` (0) · **Escaneo de construccion:safety-guard** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/safety-guard/.
- `gedo-mazo/escaneos/construccion/santa-method.md` (0) · **Escaneo de construccion:santa-method** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/santa-method/.
- `gedo-mazo/escaneos/construccion/search-first.md` (0) · **Escaneo de construccion:search-first** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/search-first/.
- `gedo-mazo/escaneos/construccion/security-review.md` (0) · **Escaneo de construccion:security-review** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/security-review/.
- `gedo-mazo/escaneos/construccion/seo.md` (0) · **Escaneo de construccion:seo** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/seo/.
- `gedo-mazo/escaneos/construccion/solution-architecture.md` (0) · **Escaneo de construccion:solution-architecture** · - Fuente: headcount (cbrock84/headcount), plugin de Tecnología, commit 7d3ddf1, plugins/technology/skills/solution-architecture/ (con references/sources.md, qu…
- `gedo-mazo/escaneos/construccion/spike.md` (0) · **Escaneo de construccion:spike** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), skills/software-development/spike/.
- `gedo-mazo/escaneos/construccion/sqlite-patterns.md` (0) · **Escaneo de construccion:sqlite-patterns** · - Fuente: propia de ALOIO STUDIOS, escrita el 2026-11-03 para ANBU 8 a pedido de Reels Studio (sus skills de ficha son de PostgreSQL); toma el orden de revisió…
- `gedo-mazo/escaneos/construccion/systematic-debugging.md` (0) · **Escaneo de construccion:systematic-debugging** · - Fuente: headcount (cbrock84/headcount), plugin de Tecnología, commit 7d3ddf1, plugins/technology/skills/systematic-debugging/.
- `gedo-mazo/escaneos/construccion/tdd-workflow.md` (0) · **Escaneo de construccion:tdd-workflow** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/tdd-workflow/.
- `gedo-mazo/escaneos/construccion/ui-demo.md` (0) · **Escaneo de construccion:ui-demo** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/ui-demo/.
- `gedo-mazo/escaneos/construccion/verification-loop.md` (0) · **Escaneo de construccion:verification-loop** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/verification-loop/.
- `gedo-mazo/escaneos/construccion/vite-patterns.md` (0) · **Escaneo de construccion:vite-patterns** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/vite-patterns/.
- `gedo-mazo/escaneos/desmonte/codebase-onboarding.md` (0) · **Escaneo de desmonte:codebase-onboarding** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/codebase-onboarding/
  → `gedo-mazo/escaneos/construccion/codebase-onboarding.md`
- `gedo-mazo/escaneos/desmonte/desmonte-en-limpio.md` (0) · **Escaneo de desmonte:desmonte-en-limpio** · - Fuente: propia de ALOIO STUDIOS, escrita el 2026-11-03 sobre D-0092, D-0093 y las fichas de Ging y Dwun; toma el orden de reconocimiento de codebase-onboardi…
- `gedo-mazo/escaneos/ego/agente-loop-operator.md` (0) · **Escaneo de ego:loop-operator (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/loop-operator.md.
- `gedo-mazo/escaneos/ego/business-growth-consultant.md` (0) · **Escaneo de ego:business-growth-consultant** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/executive/skills/business-growth-consultant/.
- `gedo-mazo/escaneos/ego/ceo-advisor.md` (0) · **Escaneo de ego:ceo-advisor** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/executive/skills/ceo-advisor/.
- `gedo-mazo/escaneos/ego/chief-executive.md` (0) · **Escaneo de ego:chief-executive** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/executive/skills/chief-executive/.
- `gedo-mazo/escaneos/ego/chief-of-staff.md` (0) · **Escaneo de ego:chief-of-staff** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agents/chief-of-staff.md.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/completion-verification.md` (0) · **Escaneo de ego:completion-verification** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/technology/skills/completion-verification/.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/conversation-analyzer.md` (0) · **Escaneo de ego:conversation-analyzer** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agents/conversation-analyzer.md.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/cost-aware-llm-pipeline.md` (0) · **Escaneo de ego:cost-aware-llm-pipeline** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/cost-aware-llm-pipeline/.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/council.md` (0) · **Escaneo de ego:council** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/council/.
- `gedo-mazo/escaneos/ego/decision-questionnaire.md` (0) · **Escaneo de ego:decision-questionnaire** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), optional-skills/productivity/decision-questionnaire/.
- `gedo-mazo/escaneos/ego/dependency-and-risk-management.md` (0) · **Escaneo de ego:dependency-and-risk-management** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/pmo/skills/dependency-and-risk-management/.
- `gedo-mazo/escaneos/ego/document-to-action-items.md` (0) · **Escaneo de ego:document-to-action-items** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), skills/productivity/document-to-action-items/.
- `gedo-mazo/escaneos/ego/enterprise-agent-ops.md` (0) · **Escaneo de ego:enterprise-agent-ops** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/enterprise-agent-ops/.
- `gedo-mazo/escaneos/ego/grounded-citations.md` (0) · **Escaneo de ego:grounded-citations** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), skills/research/grounded-citations/.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/growth-log.md` (1) · **Escaneo de ego:growth-log** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/growth-log/.
- `gedo-mazo/escaneos/ego/knowledge-ops.md` (0) · **Escaneo de ego:knowledge-ops** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/knowledge-ops/.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/one-three-one-rule.md` (0) · **Escaneo de ego:one-three-one-rule** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), optional-skills/communication/one-three-one-rule/.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/operating-cadence.md` (0) · **Escaneo de ego:operating-cadence** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/operations/skills/operating-cadence/.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/ego/operator-approval-loop.md` (0) · **Escaneo de ego:operator-approval-loop** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/operator-approval-loop/.
- `gedo-mazo/escaneos/ego/portfolio-governance.md` (0) · **Escaneo de ego:portfolio-governance** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/pmo/skills/portfolio-governance/.
- `gedo-mazo/escaneos/ego/unified-notifications-ops.md` (0) · **Escaneo de ego:unified-notifications-ops** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/unified-notifications-ops/.
- `gedo-mazo/escaneos/ego/weekly-review-planning.md` (0) · **Escaneo de ego:weekly-review-planning** · - Fuente: Hermes Agent (NousResearch/hermes-agent), versión v2026.9.24 (commit f97608f), skills/productivity/weekly-review-planning/.
  → `docs/PLAN.md`
- `gedo-mazo/escaneos/estudio-y-metodo/agente-agent-evaluator.md` (0) · **Escaneo de estudio-y-metodo:agent-evaluator (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/agent-evaluator.md.
- `gedo-mazo/escaneos/estudio-y-metodo/agente-doc-updater.md` (0) · **Escaneo de estudio-y-metodo:doc-updater (agente)** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), agente agents/doc-updater.md.
- `gedo-mazo/escaneos/estudio-y-metodo/bitacora-aloio.md` (0) · **Escaneo de estudio-y-metodo:bitacora-aloio** · - Fuente: propia de ALOIO STUDIOS, escrita el 2026-11-02 sobre las plantillas del método ALOIO (estudio/metodo-aloio/plantillas/bitacora/) para ANBU 15 (Docume…
- `gedo-mazo/escaneos/estudio-y-metodo/config-gc.md` (1) · FALTA 1 · **Escaneo de estudio-y-metodo:config-gc** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/config-gc/.
- `gedo-mazo/escaneos/estudio-y-metodo/context-and-decisions.md` (0) · **Escaneo de estudio-y-metodo:context-and-decisions** · - Fuente: ECC (affaan-m/ECC), commit 159e3899 del 2026-10-16 (no está en la v2.2.3), skills/context-and-decisions/ (texto y una plantilla).
- `gedo-mazo/escaneos/estudio-y-metodo/data-governance.md` (0) · **Escaneo de estudio-y-metodo:data-governance** · - Fuente: headcount (cbrock84/headcount), commit 7d3ddf1 del 2026-10-18, plugins/data-analytics/skills/data-governance/ (texto y su lista de fuentes).
- `gedo-mazo/escaneos/estudio-y-metodo/diagram-design.md` (0) · **Escaneo de estudio-y-metodo:diagram-design** · - Fuente: Diagram Design (cathrynlavery/diagram-design), commit b46c970 del 2026-10-16, skills/diagram-design/.
- `gedo-mazo/escaneos/estudio-y-metodo/growth-log.md` (0) · **Escaneo de estudio-y-metodo:growth-log** · - Fuente: ECC (affaan-m/ECC), skill growth-log 1.1.0, versión v2.2.3 (commit c05b2d66), skills/growth-log/.
  → `gedo-mazo/escaneos/ego/growth-log.md`
- `gedo-mazo/escaneos/estudio-y-metodo/rules-distill.md` (0) · **Escaneo de estudio-y-metodo:rules-distill** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/rules-distill/ (texto y dos programas).
- `gedo-mazo/escaneos/estudio-y-metodo/skill-stocktake.md` (0) · **Escaneo de estudio-y-metodo:skill-stocktake** · - Fuente: ECC (affaan-m/ECC), versión v2.2.3 (commit c05b2d66), skills/skill-stocktake/ (texto y tres programas).
- `gedo-mazo/escaneos/seguridad-y-auditoria/security-audit.md` (0) · **Escaneo de seguridad-y-auditoria:security-audit** · - Fuente: Cloudflare (cloudflare/security-audit-skill), commit c1c8a8c del 2026-09-14, skills/security-audit/.
- `gedo-mazo/licencias/diagram-design-terceros.md` (0) · **Third-party licenses** · The diagram-design skill itself is MIT-licensed (see LICENSE). It bundles content from the following third-party sources, redistributed under their respective…
- `gedo-mazo/reserva.md` (14) · **Reserva de Gedo Mazo** · Skills conocidas y revisadas que todavía no entran, con su motivo y cuándo se vuelven a mirar. Entrar desde aquí exige pasar la aduana completa (CATALOGO.md).
- `gedo-mazo/skills/construccion/accessibility/SKILL.md` (2) · **Pantallas que puede usar cualquiera** · name: "construccion:accessibility"
- `gedo-mazo/skills/construccion/adversarial-ux-test/SKILL.md` (1) · **Prueba con un usuario difícil** · name: "construccion:adversarial-ux-test"
- `gedo-mazo/skills/construccion/agent-harness-construction/SKILL.md` (1) · **Armazón de un agente** · name: "construccion:agent-harness-construction"
- `gedo-mazo/skills/construccion/agent-introspection-debugging/SKILL.md` (1) · **Cuando un agente no avanza** · name: "construccion:agent-introspection-debugging"
- `gedo-mazo/skills/construccion/agent-security-hardening/SKILL.md` (1) · **Los bordes de un agente** · name: "construccion:agent-security-hardening"
- `gedo-mazo/skills/construccion/agentic-engineering/SKILL.md` (1) · **Trabajar con agentes que programan** · name: "construccion:agentic-engineering"
- `gedo-mazo/skills/construccion/ai-regression-testing/SKILL.md` (1) · **Pruebas contra las regresiones de la IA** · name: "construccion:ai-regression-testing"
- `gedo-mazo/skills/construccion/blueprint/SKILL.md` (1) · FALTA 2 · **Plan por pasos que se sigue en frío** · name: "construccion:blueprint"
  → `CLAUDE.md`, `docs/PLAN.md`, `docs/especificacion/ego-v1.md`, `docs/bitacora/DECISIONES.md`, `central/CLAUDE.md`
- `gedo-mazo/skills/construccion/browser-qa/SKILL.md` (1) · **Revisar una pantalla en uso** · name: "construccion:browser-qa"
- `gedo-mazo/skills/construccion/click-path-audit/SKILL.md` (1) · **Seguir cada botón** · name: "construccion:click-path-audit"
- `gedo-mazo/skills/construccion/contract-first/SKILL.md` (1) · **Primero el contrato** · name: "construccion:contract-first"
- `gedo-mazo/skills/construccion/conventional-commit-review/SKILL.md` (1) · **Guardados que se entienden** · name: "construccion:conventional-commit-review"
- `gedo-mazo/skills/construccion/database-migrations/SKILL.md` (1) · **Migraciones seguras** · name: "construccion:database-migrations"
- `gedo-mazo/skills/construccion/design-system/SKILL.md` (1) · **Sistema visual** · name: "construccion:design-system"
- `gedo-mazo/skills/construccion/dogfood/SKILL.md` (1) · **Usar la app como un usuario** · name: "construccion:dogfood"
- `gedo-mazo/skills/construccion/e2e-testing/SKILL.md` (1) · **Pruebas de punta a punta** · name: "construccion:e2e-testing"
- `gedo-mazo/skills/construccion/error-handling/SKILL.md` (3) · FALTA 6 · **Errores que avisan** · name: "construccion:error-handling"
  → `docs/planes/2026-10-30-fase-1.md`
- `gedo-mazo/skills/construccion/eval-harness/SKILL.md` (1) · FALTA 1 · **Evaluaciones de la IA** · name: "construccion:eval-harness"
- `gedo-mazo/skills/construccion/frontend-design-direction/SKILL.md` (1) · FALTA 1 · **Dirección de diseño** · name: "construccion:frontend-design-direction"
- `gedo-mazo/skills/construccion/frontend-patterns/SKILL.md` (1) · **Estructura de las pantallas** · name: "construccion:frontend-patterns"
- `gedo-mazo/skills/construccion/hexagonal-architecture/SKILL.md` (1) · **Puertos y adaptadores** · name: "construccion:hexagonal-architecture"
- `gedo-mazo/skills/construccion/loop-design-check/SKILL.md` (1) · **Ciclos que no se desbocan** · name: "construccion:loop-design-check"
- `gedo-mazo/skills/construccion/make-interfaces-feel-better/SKILL.md` (1) · **Detalles que se notan** · name: "construccion:make-interfaces-feel-better"
- `gedo-mazo/skills/construccion/node-inspect-debugger/SKILL.md` (1) · **Mirar por dentro un programa en Node** · name: "construccion:node-inspect-debugger"
- `gedo-mazo/skills/construccion/postgres-patterns/SKILL.md` (1) · **PostgreSQL en ALOIO** · name: "construccion:postgres-patterns"
- `gedo-mazo/skills/construccion/prompt-caching-strategy/SKILL.md` (1) · **Reaprovechar lo que se repite** · name: "construccion:prompt-caching-strategy"
- `gedo-mazo/skills/construccion/python-debugpy/SKILL.md` (1) · **Mirar por dentro un programa en Python** · name: "construccion:python-debugpy"
- `gedo-mazo/skills/construccion/python-patterns/SKILL.md` (1) · **Costumbres de Python en ALOIO** · name: "construccion:python-patterns"
- `gedo-mazo/skills/construccion/python-testing/SKILL.md` (1) · FALTA 1 · **Pruebas en Python con pytest** · name: "construccion:python-testing"
- `gedo-mazo/skills/construccion/react-patterns/SKILL.md` (1) · **Costumbres de React en ALOIO** · name: "construccion:react-patterns"
- `gedo-mazo/skills/construccion/react-performance/SKILL.md` (1) · **Pantallas que no se traban** · name: "construccion:react-performance"
- `gedo-mazo/skills/construccion/react-testing/SKILL.md` (1) · **Pruebas de pantallas en React** · name: "construccion:react-testing"
- `gedo-mazo/skills/construccion/santa-method/SKILL.md` (2) · FALTA 1 · **Dos revisores que no se ven** · name: "construccion:santa-method"
- `gedo-mazo/skills/construccion/search-first/SKILL.md` (3) · **Buscar antes de construir** · name: "construccion:search-first"
  → `docs/bitacora/DECISIONES.md`, `gedo-mazo/CATALOGO.md`, `central/CLAUDE.md`
- `gedo-mazo/skills/construccion/security-review/SKILL.md` (1) · FALTA 1 · **Revisión de seguridad de un cambio** · name: "construccion:security-review"
  → `CLAUDE.md`, `docs/bitacora/ERRORES.md`
- `gedo-mazo/skills/construccion/solution-architecture/SKILL.md` (1) · FALTA 3 · **Decisiones de arquitectura** · name: "construccion:solution-architecture"
  → `CLAUDE.md`, `docs/bitacora/DECISIONES.md`
- `gedo-mazo/skills/construccion/spike/SKILL.md` (1) · **Ensayo rápido** · name: "construccion:spike"
- `gedo-mazo/skills/construccion/sqlite-patterns/SKILL.md` (1) · **SQLite en la PC del usuario** · name: "construccion:sqlite-patterns"
- `gedo-mazo/skills/construccion/systematic-debugging/SKILL.md` (1) · **Depuración con causa de fondo** · name: "construccion:systematic-debugging"
  → `docs/bitacora/ERRORES.md`
- `gedo-mazo/skills/construccion/tdd-workflow/SKILL.md` (1) · FALTA 1 · **Prueba primero, siempre** · name: "construccion:tdd-workflow"
  → `central/CLAUDE.md`, `CLAUDE.md`
- `gedo-mazo/skills/construccion/verification-loop/SKILL.md` (2) · FALTA 1 · **Comprobar antes de aprobar** · name: "construccion:verification-loop"
  → `CLAUDE.md`
- `gedo-mazo/skills/construccion/vite-patterns/SKILL.md` (1) · **Vite en ALOIO** · name: "construccion:vite-patterns"
- `gedo-mazo/skills/desmonte/codebase-onboarding/SKILL.md` (1) · **Mapa de un código ajeno** · name: "desmonte:codebase-onboarding"
  → `CLAUDE.md`
- `gedo-mazo/skills/desmonte/desmonte-en-limpio/SKILL.md` (2) · **Desmonte en limpio** · name: "desmonte:desmonte-en-limpio"
- `gedo-mazo/skills/ego/chief-of-staff/SKILL.md` (0) · **Jefe de despacho de Ego** · name: "ego:chief-of-staff"
  → `CLAUDE.md`
- `gedo-mazo/skills/ego/completion-verification/SKILL.md` (0) · **Comprobar antes de decir «terminado»** · name: "ego:completion-verification"
  → `docs/PLAN.md`, `CLAUDE.md`
- `gedo-mazo/skills/ego/conversation-analyzer/SKILL.md` (0) · **Analista de conversaciones de Ego** · name: "ego:conversation-analyzer"
  → `CLAUDE.md`
- `gedo-mazo/skills/ego/cost-aware-llm-pipeline/SKILL.md` (4) · **Ego y el gasto en IA** · name: "ego:cost-aware-llm-pipeline"
  → `estudio/costos-fijos.md`, `estudio/formalizacion.md`, `central/CLAUDE.md`
- `gedo-mazo/skills/ego/grounded-citations/SKILL.md` (0) · FALTA 2 · **Respuestas con fuente** · name: "ego:grounded-citations"
  → `docs/bitacora/DECISIONES.md`
- `gedo-mazo/skills/ego/knowledge-ops/SKILL.md` (0) · FALTA 1 · **Cómo Ego maneja lo que sabe** · name: "ego:knowledge-ops"
- `gedo-mazo/skills/ego/one-three-one-rule/SKILL.md` (0) · FALTA 4 · **La regla 1-3-1** · name: "ego:one-three-one-rule"
  → `CLAUDE.md`
- `gedo-mazo/skills/ego/operating-cadence/SKILL.md` (0) · **El ritmo de Ego** · name: "ego:operating-cadence"
  → `estudio/resumenes-del-vigia.md`
- `gedo-mazo/skills/ego/weekly-review-planning/SKILL.md` (0) · **Revisión semanal de Ego** · name: "ego:weekly-review-planning"
  → `CLAUDE.md`
- `gedo-mazo/skills/estudio-y-metodo/bitacora-aloio/SKILL.md` (2) · FALTA 2 · **La bitácora del método ALOIO** · name: "estudio-y-metodo:bitacora-aloio"
  → `docs/PLAN.md`, `docs/bitacora/ESTADO.md`
- `gedo-mazo/skills/estudio-y-metodo/config-gc/SKILL.md` (1) · FALTA 3 · **La limpieza del cerebro** · name: "estudio-y-metodo:config-gc"
  → `CLAUDE.md`, `docs/bitacora/ERRORES.md`, `gedo-mazo/CATALOGO.md`, `estudio/fichas/estado-de-construccion.md`
- `gedo-mazo/skills/estudio-y-metodo/context-and-decisions/SKILL.md` (1) · **El glosario de ALOIO y su frontera con las decisiones** · name: "estudio-y-metodo:context-and-decisions"
  → `docs/PLAN.md`, `docs/bitacora/DECISIONES.md`
- `gedo-mazo/skills/estudio-y-metodo/data-governance/SKILL.md` (1) · FALTA 1 · **Un dato, un dueño, un solo lugar** · name: "estudio-y-metodo:data-governance"
  → `estudio/servicios-y-precios.md`, `estudio/empresa.md`, `estudio/cumplimiento-iso.md`
- `gedo-mazo/skills/estudio-y-metodo/growth-log/SKILL.md` (1) · **Cómo se anota un error para que no se repita** · name: "estudio-y-metodo:growth-log"
- `gedo-mazo/skills/estudio-y-metodo/rules-distill/SKILL.md` (1) · **De lo que se repite, una regla** · name: "estudio-y-metodo:rules-distill"
  → `CLAUDE.md`, `docs/bitacora/ERRORES.md`, `central/CLAUDE.md`
- `gedo-mazo/skills/estudio-y-metodo/skill-stocktake/SKILL.md` (1) · **El inventario de Gedo Mazo** · name: "estudio-y-metodo:skill-stocktake"
  → `CLAUDE.md`

## marketing
- `marketing/README.md` (0) · FALTA 1 · **Marketing** · Guiones aprobados, publicaciones que funcionaron y calendario de contenido.
- `marketing/guion-ejemplo-adjudicado.md` (2) · FALTA 3 · **Guion de ejemplo · ADJUDICADO APP, by Aloio (comercial)** · Origen: idea de Gregory dicha en la entrevista del cerebro (2026-10-26), sin pulir. Es un ejemplo de estilo, no un guion final.
  → `proyectos/adjudicado.md`

## proyectos
- `proyectos/_plantilla-estado.md` (0) · FALTA 1 · **Plantilla de ficha / estado de proyecto** · Copiar en cada repositorio como docs/bitacora/ESTADO.md y resumir aquí en proyectos/<nombre.md.
  → `docs/bitacora/ESTADO.md`
- `proyectos/adjudicado.md` (4) · FALTA 1 · **ADJUDICADO** · Estado al día: rama estado-vivo del cerebro (proyectos/<proyecto/), escrita sola por el proyecto en cada subida (D-0079). Esta ficha guarda solo lo que no camb…
  → `docs/PLAN.md`
- `proyectos/casbi.md` (5) · FALTA 4 · **CASBI** · Estado (Gregory, 2026-10-31): por ahora es un proyecto fallido que hay que reencauzar. Es importante tenerlo pendiente (D-0128 (WEB)).
- `proyectos/despues-del-abandono.md` (2) · **Después del Abandono** · Sin conexión en vivo: este proyecto no tiene el aviso de D-0079 (scripts/cerebro.sh), así que no escribe en la rama estado-vivo. Esta ficha es su único registr…
  → `estudio/ideas/canales-de-contenido-con-ia.md`, `estudio/investigaciones/2026-12-18-prompt-como-hacer-manga.md`
- `proyectos/egos.md` (4) · **Egos Pixel Fund** · Estado al día: rama estado-vivo del cerebro (proyectos/<proyecto/), escrita sola por el proyecto en cada subida (D-0079). Esta ficha guarda solo lo que no camb…
- `proyectos/j-rod-kit/CLAUDE.md` (0) · **J-ROD · reglas del proyecto** · App de estadísticas de baloncesto en vivo con overlays para transmisión (OBS). Hecha por ALOIO.
  → `docs/bitacora/ESTADO.md`
- `proyectos/j-rod-kit/ESTADO.md` (0) · FALTA 4 · **Estado del proyecto J-ROD** · Última actualización: 2026-10-26 · reconstruido a partir del historial de git y del código; pendiente de confirmar por Gregory.
- `proyectos/j-rod-kit/LEEME.md` (0) · FALTA 1 · **Kit para J-ROD** · Tres borradores para copiar dentro del repositorio de J-ROD cuando Gregory lo apruebe:
  → `docs/bitacora/ESTADO.md`, `CLAUDE.md`, `docs/PLAN.md`
- `proyectos/j-rod-kit/PLAN.md` (0) · FALTA 1 · **Plan de J-ROD (reconstruido del historial)** · FALTA. Propuesta: definir con Gregory el objetivo de la versión 2.4 y escribir su plan por entregas con criterio de «terminado».
- `proyectos/j-rod.md` (0) · FALTA 4 · **J-ROD** · Estado al día: rama estado-vivo del cerebro (proyectos/<proyecto/), escrita sola por el proyecto en cada subida (D-0079). Esta ficha guarda solo lo que no camb…
  → `CLAUDE.md`, `docs/PLAN.md`
- `proyectos/reels-studio.md` (6) · FALTA 1 · **Reels Studio (primer cliente: Best Vacations Tours)** · Estado al día: rama estado-vivo del cerebro (proyectos/<proyecto/), escrita sola por el proyecto en cada subida (D-0079). Esta ficha guarda solo lo que no camb…
  → `CLAUDE.md`, `docs/PLAN.md`, `estudio/fichas/estado-de-construccion.md`

## tablero
- `tablero/README.md` (1) · FALTA 2 · **Tablero** · Informes semanales de todos los proyectos: semáforo, qué se movió, qué está estancado, qué FALTA y las decisiones que solo Gregory puede tomar.
  → `estudio/capacidades.md`

## ventas
- `ventas/README.md` (1) · FALTA 1 · **Ventas** · Llamadas transcritas, propuestas, objeciones que se repiten y guiones de primer contacto.
- `ventas/objeciones.md` (6) · FALTA 1 · **Objeciones frecuentes y cómo responde Gregory** · Todas las objeciones de aquí son de simulacros hasta que haya llamadas reales. Objeciones reales: FALTA
  → `voz/ejemplo-02-objecion-precio-del-diagnostico.md`

## voz
- `voz/README.md` (0) · **Voz** · Textos de Gregory que suenan a él (publicaciones, correos, audios pasados a texto). La IA los lee antes de escribir cualquier texto.
- `voz/ejemplo-01-respuesta-a-clienta-simulada.md` (0) · **Ejemplo de voz 01 · respuesta a una clienta (simulacro)** · Origen: juego de rol del 2026-10-26. Claude hizo de dueña de una clínica dental en Santiago que paga publicidad y recibe curiosos por WhatsApp; Gregory respond…
- `voz/ejemplo-02-objecion-precio-del-diagnostico.md` (1) · **Ejemplo de voz 02 · objeción: «50 dólares para que me hagan preguntas es caro»…** · Origen: juego de rol del 2026-10-26. Claude hizo de dueño de negocio que compara con otro que cotiza gratis. Texto corregido solo de erratas de tecleo.
  → `estudio/servicios-y-precios.md`
- `voz/ejemplo-03-guion-de-anuncio.md` (0) · **Ejemplo de voz 03 · guion de anuncio** · Origen: Gregory explicando cómo anunciaría ADJUDICADO (2026-10-26). Texto completo en marketing/guion-ejemplo-adjudicado.md.
  → `marketing/guion-ejemplo-adjudicado.md`
- `voz/ejemplo-04-cliente-con-urgencia.md` (0) · **Ejemplo de voz 04 · cliente que ya dijo que sí y pide «que sea para ayer» (simu…** · Origen: juego de rol del 2026-10-26. Claude propuso dos borradores y Gregory dijo cómo respondería él. Texto de Gregory, sin cambios.
- `voz/ejemplo-05-primer-contacto-por-whatsapp.md` (0) · **Ejemplo de voz 05 · primer contacto: «Hola, vi tu página, ¿qué hacen exactament…** · Origen: juego de rol del 2026-10-26. Texto de Gregory, sin cambios (solo erratas de tecleo corregidas).
