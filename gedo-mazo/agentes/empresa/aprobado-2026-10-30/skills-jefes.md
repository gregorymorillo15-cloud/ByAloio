# Skills para los jefes de área: revisión completa

2026-10-30 · @gregory mota Morillo

Revisé las 680 skills de ECC (314), headcount (172) y Hermes Agent (194) contra lo que hace cada jefe. Se suman **42 skills a los ocho jefes**, cada una atada a una función que ya está en su ficha. Quedan también unas veinte sugerencias para sus equipos. Todas las fuentes tienen licencia MIT, y cada skill pasa por SkillSpector antes de entrar a Gedo Mazo (D-0094).

| Jefe | Se suman | Lo que más cambia |
|---|---|---|
| Kakashi | 7 | El ciclo con tus dos aprobaciones y la comprobación de que un cambio toca solo lo que debía |
| Jiraiya | 6 | Un mensaje único de qué es ALOIO, y saber por qué se gana o se pierde un cliente |
| Shikamaru | 5 | Fechas que se pueden defender, y medir si el proyecto dio lo prometido |
| Nanami | 5 | Cierre del mes con método, caja y monedas, y cuándo cuenta un ingreso |
| Kurapika | 6 | Propiedad del código, protección de datos y revisión de contratos de proveedores |
| Netero | 5 | Comprobar si los agentes de verdad siguen sus reglas |
| Gojo | 5 y las 2 de jefe | El camino de cada hallazgo hasta su cierre, y qué hacer ante un incidente |
| Ging | 3 y las 2 de jefe | Elegir antes si conviene desmontar, y rescatar datos y sistemas viejos |

En las fichas de Gojo y Ging faltaban `agent-evaluator` y `santa-method`, que tienen todos los jefes; se agregan.

## Kakashi · Construcción

**Ya tiene:** `agent-evaluator` (base), `santa-method`, `verification-loop`, `coding-standards`, `council`, `git-workflow`, `conventional-commit-review` y las de sus 15 ANBU.

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `orch-pipeline` | ECC | El ciclo de cada fase con tus dos aprobaciones: el plan antes de empezar y la subida al final. Era la mejora 6 del análisis de ECC y no tenía dueño. |
| `change-impact` | ECC | Antes del cambio dice qué va a tocar, y después lo compara con lo que de verdad se tocó. Es su criterio «hace lo que pide la tarea, y nada más», comprobado. |
| `completion-verification` | headcount, Tecnología | No acepta un «terminado» sin correr las pruebas y leer el resultado. |
| `code-review` | headcount, Tecnología | Revisión de fondo (corrección, diseño y riesgo), y también cómo recibir y responder la revisión de Gojo y Maki. |
| `sdlc-review` | Hermes | Revisa cada entrega que pasa de un ANBU a otro y solo deja seguir lo comprobado. Es su revisión antes de la bandeja. |
| `technical-debt-management` | headcount, Tecnología | Hace visible la deuda técnica de los cinco repositorios y dice cuánto cuesta, para que decidas qué arreglar. |
| `release-and-deployment` | headcount, Tecnología | Prepara bien el pedido de despliegue: cómo se sube y cómo se vuelve atrás. Desplegar sigue siendo nivel 1. |

**Mirados y dejados fuera:** `grill-me` (Hermes) y `implementation-planning` (headcount) son del Planificador, ANBU 1. `code-wiki` y `pr-lens` (Hermes) le sirven al Documentador, ANBU 15. `delivery-gate` y `gateguard` (ECC) son ganchos, que quedaron fuera en D-0049. `parallel-agent-delivery` y `dev-team` son para equipos que trabajan en paralelo, también fuera. `codehealth-mcp` (ECC) depende de CodeScene, un servicio externo.

## Jiraiya · Comercial y marca

**Ya tiene:** `agent-evaluator` (base), `santa-method`, generación de demanda de headcount (D-0096) y las de su equipo (`lead-intelligence`, `content-engine`, `brand-voice`, `market-research` y las demás).

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `positioning-and-messaging` | headcount, Marketing | Deja escrito qué es ALOIO, para quién es y en vez de qué lo elegirían. Con eso revisa que Hinata, Nobara y Sai digan lo mismo. No toca colores ni logo. |
| `revenue-operations` | headcount, Ingresos | Define cuándo un prospecto pasa de etapa (de Hinata a Nobara y de Nobara a Shikamaru) y lleva la cuenta de la meta 1/3/5 sin huecos. |
| `customer-research` | headcount, Marketing | Analiza por qué se gana y por qué se pierde: le pregunta a quien pagó el diagnóstico y no contrató. Es el indicador de valor que pediste medir. |
| `sales-enablement` | headcount, Ingresos | Mantiene `ventas/objeciones.md` y las respuestas aprobadas para que el equipo responda igual. |
| `marketing-analytics` | headcount, Generación de demanda | Mide qué canal trajo cada conversación, para revisar a Sai con números y no por impresión. |
| `marketing-planning` | headcount, Marketing | El plan del área: qué canales, en qué orden y cuánto se gasta, con el presupuesto real de ALOIO. |

**Para su equipo, no para él:** `ai-search-optimization` (headcount) le sirve a Sai para el pendiente de aparecer en ChatGPT. `lead-capture` (headcount) les sirve a Sai y a Hinata para el «comenta y recibe» de Instagram. `competitor-news-monitor` (Hermes) le sirve a Neji para vigilar a la competencia.

**Mirados y dejados fuera:** `behavioral-marketing` (headcount) usa sesgos para convencer, y choca con tu regla de no presionar. `pricing-and-packaging` y `deal-negotiation` (headcount) tocan precios y negociación, que son tuyos. `social-publisher`, `connections-optimizer` y `social-graph-ranker` (ECC) dependen de X, LinkedIn o SocialClaw, que no usamos.

## Shikamaru · Clientes y entrega

**Ya tiene:** `agent-evaluator` (base), `santa-method` y las de su equipo (`product-lens`, `automation-audit-ops`, `intent-driven-development`, niveles de servicio, diseño de procesos y Diagram Design).

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `project-delivery` | headcount, PMO | Vigila las fechas de compromiso de todos los clientes con su ruta crítica, y sabe cómo recuperar un proyecto que se atrasa. |
| `estimating-and-contingency` | headcount, PMO | Revisa si la fecha que propone Killua se puede defender antes de que llegue al cliente. |
| `customer-onboarding-and-implementation` | headcount, Experiencia del cliente | Acuerda con el cliente qué significa «entregado» antes de firmar. Es el «Terminado significa» del método, hablado con el cliente. |
| `benefits-realization` | headcount, PMO | Mide después de entregar si el proyecto dio lo que prometió. Es el resultado medible que hoy falta en el caso de Best Vacations Tours, y alimenta el portafolio. |
| `escalation-management` | headcount, Experiencia del cliente | Cuando una queja pasa de lo normal, la ordena por gravedad y sabe qué decir y a quién subirla. |

**Para su equipo, no para él:** `meeting-action-items` y `document-to-action-items` (Hermes) le sirven a Sakura: convierten la entrevista y los documentos del cliente en hallazgos con su fuente. `voice-of-customer` y `change-and-adoption` (headcount) le sirven a Gon, para que el cliente de verdad use lo entregado.

**Mirados y dejados fuera:** `chief-customer-officer` (headcount) repite lo de arriba. `quality-management` (headcount) ya lo cubren sus criterios de revisión y `agent-evaluator`. `customer-success-management` (headcount) está pensada para muchas cuentas, y hoy no hay clientes.

## Nanami · Finanzas

**Ya tiene:** `agent-evaluator` (base), `santa-method`, de headcount `unit-economics`, `financial-modeling`, `cost-accounting` y `internal-controls-and-audit` (D-0096), y las de su equipo.

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `financial-reporting-and-close` | headcount, Finanzas | Su cuadre mensual hecho con método: calendario de cierre, conciliaciones y explicación de cada diferencia. |
| `treasury-and-liquidity` | headcount, Finanzas | Cuánto dinero hay, cuánto alcanza y qué vence. Incluye el manejo de monedas, y ALOIO paga en dólares y en euros. |
| `revenue-recognition` | headcount, Finanzas | Cuándo cuenta un ingreso: el diagnóstico que se descuenta, el cobro por fases (50 % y 50 %) y las suscripciones de ADJUDICADO. |
| `budgeting-and-forecasting` | headcount, Finanzas | El presupuesto de ALOIO (hoy menos de 500 USD) y la explicación mensual de por qué se gastó más o menos. |
| `capital-allocation` | headcount, Finanzas | Cuando Pixel Fund dé ganancias para ALOIO, compara en qué conviene usarlas. Ella prepara la comparación y decides tú. |

**Mirados y dejados fuera:** `tax` (headcount) está pensada para impuestos de Estados Unidos; Ijichi lleva skills propias de la DGII. `financial-statement-analysis` (headcount) repite lo de cierre. `finance-billing-ops` y `ecc-tools-cost-audit` (ECC) están atadas a herramientas de ECC. Los modelos de inversión de Hermes (`dcf-model`, `lbo-model`, `merger-model`, `comps-analysis`) son para valorar empresas, no para llevar las cuentas de ALOIO.

## Kurapika · Legal y registro

**Ya tiene:** `agent-evaluator` (base), `santa-method`, cumplimiento normativo de headcount (`regulatory-compliance`, D-0096) y las de su equipo (`master-agreement-generator` y las propias de RD).

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `intellectual-property` | headcount, Legal y riesgo | Qué es de ALOIO y qué es prestado: la marca ByAloio, la tecnología base que el cliente recibe solo con licencia de uso (Ley 65-00) y el código tomado con licencia MIT o GPL. Es la base de su revisión antes de cada desmonte. |
| `privacy-and-data-protection` | headcount, Legal y riesgo | Qué datos guardamos, con qué permiso y por cuánto tiempo (Ley 172-13), incluido el consentimiento para usar IA de afuera. Resuelve con método el punto de «almacenar» del guion de Hinata. |
| `contract-review` | headcount, Legal y riesgo | Revisa los contratos que prepara Cheadle y también los de proveedores, como Hostinger o Sterling García, antes de firmarlos. |
| `ai-ml-governance` | headcount, Datos | Reglas para los agentes de IA que vende ALOIO: para qué sirven, quién los supervisa y qué se documenta. Respalda la cláusula de responsabilidad cuando una IA falla. |
| `enterprise-risk` | headcount, Legal y riesgo | Su lista de temas para el abogado, convertida en un registro de riesgos con dueño y fecha. |
| `corporate-governance` | headcount, Legal y riesgo | Los papeles de la SRL con Yan: estatutos, actas y decisiones de los socios. |

**Para su equipo, no para él:** `esign-field-placement` (ECC) le sirve a Cheadle cuando haya firma electrónica.

**Mirados y dejados fuera:** `disputes-and-legal-holds` (headcount) es para pleitos, y hoy no hay ninguno. `chief-legal-and-risk-officer` (headcount) repite lo de arriba. `hipaa-compliance` y `healthcare-phi-compliance` (ECC) son leyes de salud de Estados Unidos.

## Netero · Estudio y método

**Ya tiene:** `agent-evaluator` (base), `eval-harness`, `santa-method`, `growth-log`, SkillSpector, las reglas de headcount (D-0096) y las de su equipo (`deep-research`, `skill-scout`, `rules-distill`, `skill-stocktake`, `config-gc` y Diagram Design).

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `skill-comply` | ECC | Comprueba si los agentes de verdad siguen sus skills y sus reglas: los pone a prueba con casos y mide cuánto cumplen. Es la base de su informe mensual de calidad. |
| `agent-hierarchy` | headcount, oficina del director | Cada agente que produce lleva al lado un revisor independiente, y una prueba en GitHub lo comprueba. Es tu regla D-0034, escrita para que no se rompa. |
| `skill-authoring` | headcount, Tecnología | Cómo escribir una skill para que se active en el momento justo. Sirve para las propias que faltan: `bitacora-aloio`, las de RD y las de Seguridad. |
| `agent-architecture-audit` | ECC | Diagnóstico de un agente que falla: memoria contaminada, herramientas mal usadas o instrucciones que se contradicen. |
| `prompt-optimizer` | headcount, Tecnología | Cuando un agente responde distinto cada vez, encuentra por qué y arregla su instrucción. |

**Mirados y dejados fuera:** `hermes-agent-skill-authoring` (Hermes) repite `skill-authoring` y es más corta. `darwinian-evolver` (Hermes) mejora instrucciones con muchas pruebas automáticas, y gasta mucho. `agent-eval` (ECC) compara programas para programar, como Claude Code y Codex, y no hace falta. `llm-wiki` y `qmd` (Hermes) son otras formas de armar el índice del cerebro, que ya existe (D-0083).

## Gojo · Seguridad y auditoría

**Ya tiene:** `security-review`, `production-audit`, `verification-loop`, y dos propias por escribir: `registro-de-hallazgos` e `informe-de-auditoria-aloio`. Se le suman `agent-evaluator` y `santa-method`, como a todos los jefes; en su ficha faltaban.

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `vulnerability-management` | headcount, Seguridad | El camino de cada hallazgo, desde que se encuentra hasta comprobar que se arregló, ordenado por lo que de verdad se puede aprovechar. Es su seguimiento hasta el cierre (D-0085). |
| `threat-modeling` | headcount, Seguridad | Qué podría salir mal antes de construir: Ego, Hinata y la central, incluidas las instrucciones escondidas en mensajes. |
| `incident-response` | headcount, Seguridad | Qué hacer paso a paso cuando pasa algo: una llave expuesta (como la de Pixabay) o un acceso raro al bot. |
| `access-and-identity` | headcount, Seguridad | Revisa quién entra a qué: las llaves propias de Ego, de Maki y del constructor, y que el bot solo obedezca tu cuenta. |
| `security-scan` | ECC | Revisa la carpeta `.claude/` de cada repositorio (agentes, skills y reglas) en busca de instrucciones peligrosas. Complementa a SkillSpector. |

**Para su equipo, no para él:** a Maki le sirven `web-pentest`, `domain-intel` y `oss-forensics` (Hermes) y `security-bounty-hunter` (ECC) para auditar a clientes, siempre con su permiso por escrito. `oss-forensics` también detecta repositorios falsos, como las copias con virus de REA. A Tengen le sirve `detection-and-monitoring` (headcount): qué registrar y cómo notar un ataque en curso.

**Mirados y dejados fuera:** `godmode` (Hermes) sirve para saltarse las reglas de una IA: no entra. `sherlock` y `unbroker` (Hermes) buscan o borran datos de personas: no son nuestro trabajo. `1password` (Hermes) depende de ese programa de pago; la bóveda de llaves de Ego se decide en su especificación (D-0081).

## Ging · Desmonte

**Ya tiene:** Lean REA (REA completo si hace falta), `search-first`, `verification-loop` y una propia por escribir, `desmonte-en-limpio`. Se le suman `agent-evaluator` y `santa-method`, como a todos los jefes; en su ficha faltaban.

| Se suma | De dónde | Qué le aporta a su trabajo de jefe |
|---|---|---|
| `solution-exploration` | headcount, Tecnología | Antes de desmontar, mira todas las salidas: desmontar, usar la herramienta como está, comprar algo hecho o construir desde cero. Así no se desmonta lo que no hace falta. |
| `data-migration` | headcount, Tecnología | Sacar datos de un sistema viejo sin perderlos ni dañarlos. Es uno de los servicios de Desmonte (D-0093). |
| `brownfield-retrospective` | ECC | Entender un sistema viejo sin documentación antes de tocarlo, para rescatarlo. Es otro de los servicios de Desmonte. |

**Para su equipo, no para él:**

- **A Dwun le sirven:** `har-derived-api-client` (Hermes), que graba lo que una página pide por dentro y arma con eso un cliente propio, útil para conectar programas que no se hablan; `code-wiki`, `ast-grep` y `gitnexus-explorer` (Hermes), que documentan y recorren un código ajeno con diagramas; y `codebase-onboarding` (ECC).
- **A Razor le sirven:** `click-path-audit` (ECC), que sigue cada botón de punta a punta para comparar lo viejo con lo nuevo, y `e2e-testing` y `ai-regression-testing` (ECC).

**Mirados y dejados fuera:** `scrapling` (Hermes) navega a escondidas y salta las protecciones de Cloudflare; choca con la regla de desmontar solo con un fin legal. `api-connector-builder` (ECC) es trabajo de Construcción. `intellectual-property` (headcount) la lleva Kurapika, que revisa la licencia antes de cada desmonte.

## Lo que falta decidir

- [ ] Aprobar lo que se suma a cada jefe, o quitar lo que no te convenza.
- [ ] Si te sirven las sugerencias para los equipos, hago el mismo repaso completo para los 33 agentes, uno por uno.
- [ ] Al aprobarlo, paso cada skill a la ficha de su jefe y al catálogo de Gedo Mazo, cuando se cree la carpeta.
