Gedo Mazo es la biblioteca única de agentes y skills de ALOIO STUDIOS (D-0030, D-0053): lo que saben todos nuestros agentes vive aquí.

# Catálogo de Gedo Mazo

La central la lee directamente; los repositorios de los proyectos reciben copia solo de lo que usan, mediante el kit del método. La cuida Komugi (Memoria del cerebro); la puerta es Netero (D-0074).

## Cómo está ordenada
- `skills/<departamento>/<skill>/SKILL.md`: cada skill, con nombre `departamento:skill` (D-0096).
- `agentes/constructor/` y `agentes/empresa/<departamento>/`: las instrucciones de cada agente.
- `escaneos/<departamento>/<skill>.md`: el informe de SkillSpector con el que entró cada skill (D-0094).
- `ORIGEN.md`: de dónde sale cada skill, su licencia y si se puede copiar o solo citar.
- `licencias/`: el aviso de licencia de cada fuente, copiado tal cual (lo exige la licencia MIT).
- `reserva.md`: skills conocidas que todavía no entran, con su motivo.

Departamentos (carpeta): `ego`, `comercial-y-marca`, `clientes-y-entrega`, `construccion`, `finanzas`, `legal-y-registro`, `estudio-y-metodo`, `seguridad-y-auditoria`, `desmonte`.

## Cómo entra una skill (la aduana)
1. **Escaneo:** Netero la pasa por SkillSpector antes de copiarla (revisión fija, sin IA, D-0109) y guarda el informe en `escaneos/`.
2. **Lectura de cada hallazgo:** el puntaje solo no decide, porque la revisión fija da falsas alarmas (D-0109). Cada hallazgo se explica en el informe como real o falsa alarma, con su motivo.
3. **Riesgo alto o señales de intención maliciosa:** lo revisa Gojo antes de llegar a Gregory; nada entra con riesgo alto sin su revisión y la aprobación de Gregory (D-0094).
4. **Copia y adaptación:** se copia (nunca se instala como plugin), se traduce al español y se adapta al método ALOIO y a República Dominicana.
5. **Encabezado obligatorio** de cada `SKILL.md` (D-0096):
   - `name`: `departamento:skill`.
   - `origen`: fuente de `ORIGEN.md` y la versión o el commit copiado.
   - `licencia`: la de la fuente.
   - `fuentes`: lo que la respalda.
   - `limites`: qué no hace y cuándo hace falta un profesional humano.
   - `escaneo`: ruta del informe en `escaneos/` y fecha.
   Cada valor va **entre comillas**: si una frase lleva dos puntos sin comillas, el encabezado queda roto y SkillSpector no revisa el texto (E-0011).
6. **Segundo escaneo:** la versión ya adaptada se vuelve a escanear, y tiene que salir revisada al 100 % («cobertura»); si no, no entra. Se anota en su informe.
7. **Registro:** se agrega a la tabla de abajo. Tengen repite el escaneo cada mes.
8. **Revisión automática:** `node scripts/revisar-gedo-mazo.js` comprueba los puntos 5 y 7 (encabezado completo y entre comillas, nombre igual a su carpeta, informe de escaneo existente, una sola vez en la tabla). Corre sola al iniciar y al cerrar cada sesión, en la PC o en la nube, dentro de `scripts/verificar-cerebro.sh`; si falla, la skill no entra. No corre en GitHub por ahora (decisión de Gregory del 2026-10-30: sin servicios nuevos mientras no hagan falta).

## Skills que ya entraron

| Skill | Para quién | Fuente | Escaneo | Fecha |
| --- | --- | --- | --- | --- |
| `ego:chief-of-staff` | Ego v1 | ECC (base) | `escaneos/ego/chief-of-staff.md`, riesgo 0 | 2026-10-30 |
| `ego:conversation-analyzer` | Ego v1 | ECC (base) | `escaneos/ego/conversation-analyzer.md`, riesgo 0 | 2026-10-30 |
| `ego:knowledge-ops` | Ego v1 | ECC | `escaneos/ego/knowledge-ops.md`, riesgo 6 (falsa alarma) | 2026-10-30 |
| `ego:cost-aware-llm-pipeline` | Ego v1 | ECC | `escaneos/ego/cost-aware-llm-pipeline.md`, riesgo 0 | 2026-10-30 |
| `ego:operating-cadence` | Ego v1 | headcount | `escaneos/ego/operating-cadence.md`, riesgo 7 (falsa alarma) | 2026-10-30 |
| `ego:completion-verification` | Ego v1 | headcount | `escaneos/ego/completion-verification.md`, riesgo 0 | 2026-10-30 |
| `ego:grounded-citations` | Ego v1 | Hermes Agent | `escaneos/ego/grounded-citations.md`, riesgo 21 (tres falsas alarmas; su programa no se copió) | 2026-10-30 |
| `ego:one-three-one-rule` | Ego v1 | Hermes Agent | `escaneos/ego/one-three-one-rule.md`, riesgo 0 | 2026-10-30 |
| `ego:weekly-review-planning` | Ego v1 | Hermes Agent | `escaneos/ego/weekly-review-planning.md`, riesgo 7 (falsa alarma) | 2026-10-30 |
| `estudio-y-metodo:growth-log` | Komugi | ECC | `escaneos/estudio-y-metodo/growth-log.md`, riesgo 0 (primer escaneo en `escaneos/ego/`, D-0110) | 2026-11-02 |
| `estudio-y-metodo:rules-distill` | Komugi | ECC | `escaneos/estudio-y-metodo/rules-distill.md`, riesgo 0 (original 25, falsas alarmas; sus programas no se copiaron) | 2026-11-02 |
| `estudio-y-metodo:skill-stocktake` | Komugi | ECC | `escaneos/estudio-y-metodo/skill-stocktake.md`, riesgo 0 (original 14, falsas alarmas; sus programas no se copiaron) | 2026-11-02 |
| `estudio-y-metodo:config-gc` | Komugi | ECC | `escaneos/estudio-y-metodo/config-gc.md`, riesgo 0 (original 43 con avisos altos; entra cambiada, D-0156) | 2026-11-02 |
| `estudio-y-metodo:context-and-decisions` | Komugi | ECC (commit 159e3899) | `escaneos/estudio-y-metodo/context-and-decisions.md`, riesgo 0 | 2026-11-02 |
| `estudio-y-metodo:data-governance` | Komugi | headcount | `escaneos/estudio-y-metodo/data-governance.md`, riesgo 0 (original 7, falsa alarma) | 2026-11-02 |
| `construccion:blueprint` | ANBU 1 | ECC | `escaneos/construccion/blueprint.md`, riesgo 0 (original 6, falsa alarma) | 2026-11-02 |
| `construccion:search-first` | ANBU 1 | ECC | `escaneos/construccion/search-first.md`, riesgo 0 (original 38 con aviso alto, falsa alarma, D-0110) | 2026-11-02 |
| `construccion:tdd-workflow` | ANBU 4 | ECC | `escaneos/construccion/tdd-workflow.md`, riesgo 0 (original 22 con aviso alto, falsa alarma, D-0110) | 2026-11-02 |
| `construccion:python-testing` | ANBU 4 | ECC | `escaneos/construccion/python-testing.md`, riesgo 0 (original 8, falsa alarma) | 2026-11-02 |
| `construccion:python-patterns` | ANBU 5 | ECC | `escaneos/construccion/python-patterns.md`, riesgo 0 | 2026-11-02 |
| `construccion:error-handling` | ANBU 5 | ECC | `escaneos/construccion/error-handling.md`, riesgo 0 | 2026-11-02 |
| `construccion:security-review` | ANBU 9 | ECC | `escaneos/construccion/security-review.md`, riesgo 0 (original 33 con aviso alto, falsa alarma, D-0110) | 2026-11-02 |
| `construccion:agent-security-hardening` | ANBU 9 | ECC (commit 159e3899) | `escaneos/construccion/agent-security-hardening.md`, riesgo 0 (original 7, falsa alarma) | 2026-11-02 |
| `construccion:verification-loop` | Kakashi | ECC | `escaneos/construccion/verification-loop.md`, riesgo 0 | 2026-11-03 |
| `construccion:santa-method` | Kakashi | ECC | `escaneos/construccion/santa-method.md`, riesgo 0 (original 20) | 2026-11-03 |
| `construccion:conventional-commit-review` | Kakashi | ECC (commit 159e3899) | `escaneos/construccion/conventional-commit-review.md`, riesgo 0 | 2026-11-03 |
| `estudio-y-metodo:bitacora-aloio` | ANBU 15 | Propia | `escaneos/estudio-y-metodo/bitacora-aloio.md`, riesgo 0 | 2026-11-02 |

Gregory aprobó la forma de adaptarlas al ver `ego:chief-of-staff` (2026-10-30).

## Por entrar

### Escaneadas el 2026-10-30, por adaptar (78)
_El 2026-11-02 salieron de aquí ocho skills de Construcción, adaptadas para los ANBU 1, 4, 5 y 9 (tabla de arriba); los agentes base `planner`, `tdd-guide`, `python-reviewer`, `security-reviewer` y `doc-updater` ya se usaron como base de sus agentes en `.claude/agents/`._
Cada una tiene su informe en `escaneos/<departamento>/`. Ninguna es maliciosa. 68 no tienen avisos de nivel alto; **18 sí, todos falsas alarmas**, revisados y **aprobados por Gregory el 2026-10-30 (D-0110)**: `agent-evaluator`, `api-design`, `codebase-onboarding`, `coding-standards`, `decision-questionnaire`, `diagram-design`, `docker-patterns`, `fastapi-patterns`, `git-workflow`, `growth-log`, `inherit-legacy-style`, `prisma-patterns`, `safety-guard`, `santa-method`, `search-first`, `security-audit`, `security-review` y `tdd-workflow`.

- **Ego, para v2 y v3 (13):** las otras doce de D-0101 (`operator-approval-loop`, `unified-notifications-ops`, `council`, `growth-log`, `enterprise-agent-ops`, `chief-executive`, `ceo-advisor`, `business-growth-consultant`, `portfolio-governance`, `dependency-and-risk-management`, `document-to-action-items`, `decision-questionnaire`) y el agente base `loop-operator` (D-0049).
- **Construcción (60):** 17 agentes base de ECC y 43 skills, según `estudio/investigaciones/2026-10-28-ecc.md` (D-0049).
- **Estudio y método (3):** el agente `agent-evaluator` (base de todos los jefes), el agente `doc-updater` (Komugi; ya usado como base de `.claude/agents/komugi.md` el 2026-11-02) y `diagram-design` (compartida con Sakura, Killua, ANBU 2 y 15 y Sai, D-0095).
- **Comercial y marca (1):** el agente `marketing-agent` (Sai).
- **Seguridad y auditoría (1):** `security-audit` de Cloudflare (Maki, D-0086).

Al adaptarlas, además de traducir: fijar la versión de cada herramienta que se ejecute con `npx` (12 piezas, aviso RP1), no copiar programas que no se usen y quitar todo lo que se conecte a terceros sin necesidad.

### Aprobadas el 2026-10-30, por escanear (102)
Las 127 skills sumadas para los jefes (+42), los ANBU (+34) y los otros 18 agentes (+51) (D-0102) están copiadas en `agentes/empresa/aprobado-2026-10-30/` (arreglo de E-0012). Algunas las usan varios agentes: son **110 distintas**. De ellas, 6 ya se escanearon con las 86 de arriba (`completion-verification`, `one-three-one-rule`, `grounded-citations`, `document-to-action-items`, `brownfield-retrospective` y `canary-watch`). Faltan **104**, por fuente:
- **headcount (60):** `code-review`, `technical-debt-management`, `release-and-deployment`, `positioning-and-messaging`, `revenue-operations`, `customer-research`, `sales-enablement`, `marketing-analytics`, `marketing-planning`, `project-delivery`, `estimating-and-contingency`, `customer-onboarding-and-implementation`, `benefits-realization`, `escalation-management`, `financial-reporting-and-close`, `treasury-and-liquidity`, `revenue-recognition`, `budgeting-and-forecasting`, `capital-allocation`, `intellectual-property`, `privacy-and-data-protection`, `contract-review`, `ai-ml-governance`, `enterprise-risk`, `corporate-governance`, `agent-hierarchy`, `skill-authoring`, `prompt-optimizer`, `vulnerability-management`, `threat-modeling`, `incident-response`, `access-and-identity`, `solution-exploration`, `data-migration`, `implementation-planning`, `solution-architecture`, `observability-and-reliability`, `security-architecture-review`, `systematic-debugging`, `seo-strategy`, `ai-search-optimization`, `landing-page-cro-expert`, `self-service-and-knowledge`, `lead-capture`, `outbound-prospecting`, `account-based-marketing`, `lifecycle-messaging`, `video-content`, `social-post-craft`, `youtube-producer`, `visual-content`, `market-entry`, `ai-workflow-architect`, `product-requirements`, `presentation-design`, `voice-of-customer`, `change-and-adoption`, `saas-idea-validator`, `data-protection-and-encryption` y `detection-and-monitoring`.
- **Hermes Agent (23):** `sdlc-review`, `grill-me`, `spike`, `ast-grep`, `codebase-inspection`, `requesting-code-review`, `python-debugpy`, `node-inspect-debugger`, `rest-graphql-debug`, `dogfood`, `adversarial-ux-test`, `code-wiki`, `pr-lens`, `telephony`, `competitor-news-monitor`, `meeting-action-items`, `pdf`, `watchers`, `web-pentest`, `domain-intel`, `oss-forensics`, `har-derived-api-client` y `gitnexus-explorer`.
- **ECC (19):** `orch-pipeline`, `change-impact`, `skill-comply`, `agent-architecture-audit`, `security-scan`, `mcp-server-patterns`, `iterative-retrieval`, `test-collaboration`, `module-regression`, `react-testing`, `typescript-patterns`, `vite-patterns`, `react-performance`, `click-path-audit`, `ui-demo`, `code-tour`, `esign-field-placement`, `security-bounty-hunter` y `benchmark`.

Pasan por la misma aduana. Las de herramientas de ataque o de vigilancia (`web-pentest`, `security-bounty-hunter`, `oss-forensics`, `domain-intel`, `watchers`, `telephony`) las revisa Gojo antes de llegar a Gregory.

### Faltan datos
- **Lean REA (D-0092):** `a16z/lean-rea` ya no existe. Hay un `aicodeking/leanrea` con otro dueño; no se usa sin la aprobación de Gregory (circularon copias falsas de REA con virus).

### Después
- Las skills propias: `seguridad-y-auditoria:registro-de-hallazgos` e `informe-de-auditoria-aloio` (Gojo), `vigilancia-de-llaves` y `registro-de-accesos` (Tengen), `desmonte:desmonte-en-limpio` (Ging y Dwun).
- Las de República Dominicana para Ijichi, Beans y Mei Mei, con la investigación de Gregory.
