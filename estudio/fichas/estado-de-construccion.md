# Estado de construcción de los agentes (D-0136 (WEB))

Qué agentes ya existen de verdad y cuáles siguen solo en su ficha. Lo cuida Komugi. **Antes de planear cualquier tarea, se mira aquí** (regla de `/iniciar-sesion`, paso 6).

- **en papel:** ficha aprobada, todavía sin construir.
- **activo:** construido con la receta de D-0136 (WEB), punto 4: ficha pasada a `.claude/agents/`, skills revisadas con SkillSpector, examen aprobado según `estudio/fichas/examenes/REGLAS.md` (a ciegas, con examinador aparte, de 8 a 10 preguntas; D-0170 (WEB)). Los exámenes del 2026-11-02 son la primera versión y se repiten con esas reglas. Se queda activo; no se guarda por falta de uso (D-0135 (WEB)).

**Modelo de Claude de cada agente (D-0179), parte de la receta:** va escrito en la cabecera de su ficha (`model:`), así se usa solo en cualquier proyecto. Opus si escribe o revisa código, toca dinero, impuestos, contratos o seguridad, o habla con clientes; Sonnet si ordena, resume, documenta o sigue pasos fijos, solo después de aprobar su examen con Sonnet (si no, Opus); Haiku si solo busca archivos. Kakashi no aprueba la construcción de un agente sin su `model:`. Hoy (2026-11-05) los 15 activos tienen `opus`; ANBU 15, Komugi y ANBU 13 esperan su examen con Sonnet.

Construir un agente **no es una decisión nueva**: lo aprueba Kakashi (nivel 2) y Gregory recibe el aviso. Solo sube a Gregory lo que la ficha no tiene (skill nueva, permiso más alto, herramienta de pago), una tarea que no está en ninguna ficha o un riesgo alto de SkillSpector.

Fichas completas: `gedo-mazo/agentes/empresa/aprobado-2026-10-30/`.

| Agente | Puesto | Departamento | Estado | Fecha | Tarea que lo pidió | Commit |
| --- | --- | --- | --- | --- | --- | --- |
| Ego (Sukuna) | Agente central | — | en construcción (fase 0 cerrada el 2026-10-30) | | | |
| Kakashi | Jefe de Construcción | Construcción | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Pedido por Gregory para que las aprobaciones de Construcción las haga él y no el agente de la sesión; `.claude/agents/kakashi.md`, skills `verification-loop`, `santa-method` y `conventional-commit-review` | (este commit) |
| ANBU 1 · Planificador | Agente | Construcción | activo (examen 3 de 4 y la 1 repetida: APROBADO, 2026-11-02) | 2026-11-02 | Fase 2 de Ego (D-0137 (WEB)); `.claude/agents/anbu-1-planificador.md`, skills `blueprint` y `search-first` | (este commit) |
| ANBU 2 · Arquitecto | Agente | Construcción | activo (examen 18 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176); `.claude/agents/anbu-2-arquitecto.md`, skills `solution-architecture`, `contract-first`, `hexagonal-architecture`, `agentic-engineering`, `agent-harness-construction`, `prompt-caching-strategy` y `spike` | (este commit) |
| ANBU 3 · Explorador | Agente | Construcción | en papel | | | |
| ANBU 4 · Guía de pruebas | Agente | Construcción | activo (examen repetido 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-02 | Fase 2 de Ego (D-0137 (WEB)); skills `tdd-workflow` y `python-testing`; el 2026-11-03 suma `ai-regression-testing`, `eval-harness` y `react-testing` (D-0176) | (este commit) |
| ANBU 5 · Revisor de Python | Agente | Construcción | activo (examen 4 de 4, 2026-11-02) | 2026-11-02 | Fase 2 de Ego (D-0137 (WEB)); skills `python-patterns` y `error-handling` | (este commit) |
| ANBU 6 · Revisor de FastAPI | Agente | Construcción | en papel | | | |
| ANBU 7 · Revisor web | Agente | Construcción | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176); `.claude/agents/anbu-7-revisor-web.md`, skills `react-patterns`, `frontend-patterns`, `accessibility`, `react-performance`, `vite-patterns`, `frontend-design-direction`, `make-interfaces-feel-better` y `design-system` | (este commit) |
| ANBU 8 · Revisor de base de datos | Agente | Construcción | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176); `.claude/agents/anbu-8-revisor-de-base-de-datos.md`, skills `sqlite-patterns` (propia, fuera de la ficha), `database-migrations` y `postgres-patterns` | (este commit) |
| ANBU 9 · Revisor de seguridad | Agente | Construcción | activo (examen 4 de 4, 2026-11-02) | 2026-11-02 | Fase 2 de Ego (D-0137 (WEB)); skills `security-review` y `agent-security-hardening` | (este commit) |
| ANBU 10 · Cazador de fallas silenciosas | Agente | Construcción | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176); `.claude/agents/anbu-10-cazador-de-fallas-silenciosas.md`, skills `error-handling`, `loop-design-check`, `agent-introspection-debugging` y `click-path-audit` | (este commit) |
| ANBU 11 · Simplificador | Agente | Construcción | en papel | | | |
| ANBU 12 · Resolvedor de errores | Agente | Construcción | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176); `.claude/agents/anbu-12-resolvedor-de-errores.md`, skills `systematic-debugging`, `error-handling`, `python-debugpy` y `node-inspect-debugger` | (este commit) |
| ANBU 13 · Probador web | Agente | Construcción | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176); `.claude/agents/anbu-13-probador-web.md`, skills `e2e-testing`, `browser-qa`, `dogfood`, `adversarial-ux-test`, y `accessibility` fuera de la ficha (D-0176, punto 4) | (este commit) |
| ANBU 14 · Especialista SEO | Agente | Construcción | en papel | | | |
| ANBU 15 · Documentador | Agente | Construcción | activo | 2026-11-02 | Fase 2 de Ego (D-0137 (WEB)); skill propia `bitacora-aloio`, examen 4 de 4 | (este commit) |
| Jiraiya | Jefe de Comercial y marca | Comercial y marca | en papel | | | |
| Hinata · Recepción | Agente | Comercial y marca | en papel | | | |
| Nobara · Ventas | Agente | Comercial y marca | en papel | | | |
| Sai · Contenido | Agente | Comercial y marca | en papel | | | |
| Neji · Investigador de mercado | Agente | Comercial y marca | en papel | | | |
| Shikamaru | Jefe de Clientes y entrega | Clientes y entrega | en papel | | | |
| Sakura · Diagnóstico | Agente | Clientes y entrega | en papel | | | |
| Killua · Propuestas | Agente | Clientes y entrega | en papel | | | |
| Gon · Seguimiento de entrega | Agente | Clientes y entrega | en papel | | | |
| Shoko · Soporte | Agente | Clientes y entrega | en papel | | | |
| Nanami | Jefe de Finanzas | Finanzas | en papel | | | |
| Mei Mei · Contador | Agente | Finanzas | en papel | | | |
| Ijichi · Impuestos | Agente | Finanzas | en papel | | | |
| Kurapika | Jefe de Legal y registro | Legal y registro | en papel | | | |
| Beans · Formalización | Agente | Legal y registro | en papel | | | |
| Cheadle · Contratos | Agente | Legal y registro | en papel | | | |
| Netero | Jefe de Estudio y método | Estudio y método | en papel | | | |
| Kite · Investigador, I+D | Agente | Estudio y método | en papel | | | |
| Komugi · Memoria del cerebro | Agente | Estudio y método | activo | 2026-11-02 | Construcción pedida por Gregory (D-0151); seis skills adaptadas, `diagram-design` por adaptar | (este commit) |
| Gojo | Jefe de Seguridad y auditoría | Seguridad y auditoría | en papel | | | |
| Maki · Auditor | Agente | Seguridad y auditoría | en papel | | | |
| Tengen · Guardia de operación | Agente | Seguridad y auditoría | en papel | | | |
| Ging | Jefe de Desmonte | Desmonte | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176): Drift en limpio; `.claude/agents/ging.md`, skills `desmonte-en-limpio` (propia), `search-first`, `verification-loop` y `santa-method`; sin REA (D-0176) | (este commit) |
| Dwun · Desmontador | Agente | Desmonte | activo (examen 20 de 20, examinador aparte, D-0170 (WEB), 2026-11-03) | 2026-11-03 | Reels Studio, pedido del 2026-11-03 (D-0176): Drift en limpio; `.claude/agents/dwun-desmontador.md`, skills `desmonte-en-limpio`, `codebase-onboarding` y `search-first`; solo lee, sin caja aislada | (este commit) |
| Razor · Comparador | Agente | Desmonte | en papel | | | |

Total: Ego y 41 agentes (8 jefes y 33 agentes). Al 2026-10-31: ninguno activo.

## Uso real en proyectos (evidencia para «mi sistema lo construyeron mis propios agentes, bajo mi dirección»)
- **2026-11-05, Reels Studio, paso 2:** ANBU 9 encontró dos fallos de seguridad (cambiar la carpeta de trabajo sin el selector del sistema; abrir en la PC podía ejecutar un archivo) y Kakashi, una importación al revés entre la parte compartida y la principal; los tres se cerraron con prueba antes de aprobar. Detalle en `proyectos/reels-studio.md` (D-0178).
- **2026-11-05, Reels Studio, pasos 3 y 4:** ANBU 9 encontró que un archivo de la cola vacío no se guardaba aparte como dañado, que un segundo archivo dañado pisaría al primero y que una comprobación de carpeta tocaba el disco antes de revisar el nombre; Kakashi encontró que, al cerrar y volver a abrir la app, la cola no retomaba los trabajos interrumpidos, y un choque entre renderizar a mano y la cola. Todo se corrigió y probó antes de aprobar (traído de «Para el cerebro» de Best Vacations el 2026-11-05).
