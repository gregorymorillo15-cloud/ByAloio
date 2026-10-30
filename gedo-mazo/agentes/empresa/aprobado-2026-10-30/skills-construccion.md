# Skills para el equipo de Construcción: revisión completa

2026-10-30 · @gregory mota Morillo

Revisé las 680 skills de ECC, headcount y Hermes Agent contra el puesto de cada uno de los 15 ANBU. Se suman **34 skills**. Cuatro ANBU no necesitan ninguna nueva: el 5 (Python), el 6 (FastAPI), el 8 (base de datos) y el 11 (Simplificador), porque lo que tienen ya cubre su trabajo. Todas las fuentes tienen licencia MIT, y cada skill pasa por SkillSpector antes de entrar (D-0094). Las de Kakashi están en el documento de los jefes.

**Lo que más cambia:**

- **Antes de programar:** el Planificador te interroga decisión por decisión con `grill-me`, y el Arquitecto prueba las ideas con un ensayo rápido antes de construirlas.
- **Pruebas atadas a lo pedido:** cada «Terminado significa» queda unido a una prueba con su número, y un cambio corre también las pruebas de lo que depende de él.
- **Depurar con causa de fondo:** el Resolvedor busca la causa antes de arreglar y depura paso a paso en Python y en Node.
- **Probar como un usuario:** el Probador web explora la app, se hace pasar por un usuario difícil, revisa cada subida y graba demos para el portafolio.
- **Vender landings mejores:** el especialista SEO suma conversión de landings y cómo aparecer en ChatGPT.

## ANBU 1 a 4: preparar el trabajo

| ANBU | Ya tiene | Se suma | De dónde | Qué le aporta |
|---|---|---|---|---|
| 1 · Planificador | `blueprint`, `intent-driven-development`, `product-capability`, `product-lens`, `search-first` | `implementation-planning` | headcount, Tecnología | Convierte la especificación en un plan que otra sesión puede seguir, con puntos de revisión por el camino. |
|  |  | `grill-me` | Hermes | Te interroga sobre el plan, decisión por decisión, antes de programar, hasta que no quede nada supuesto. Es tu regla de tener todo definido antes de VS Code. |
|  |  | `solution-exploration` | headcount, Tecnología | Mira varias formas de resolver la tarea antes de elegir una. |
| 2 · Arquitecto | `api-design`, `contract-first`, `hexagonal-architecture`, `agentic-engineering`, `agent-harness-construction`, `cost-aware-llm-pipeline`, `prompt-caching-strategy`, `deployment-patterns` | `solution-architecture` | headcount, Tecnología | Cada decisión de arquitectura queda escrita con su porqué y sus alternativas. |
|  |  | `mcp-server-patterns` | ECC | Cómo construir conexiones MCP, que Ego usará en v2 para hablar con herramientas (D-0081). |
|  |  | `observability-and-reliability` | headcount, Tecnología | Que la central encendida avise solo de lo que importa y se pueda revisar cuando falla. |
|  |  | `spike` | Hermes | Una prueba rápida y desechable para comprobar una idea antes de construirla en serio. |
| 3 · Explorador | `codebase-onboarding`, `brownfield-retrospective`, `inherit-legacy-style` | `ast-grep` | Hermes | Busca en el código por su estructura y no solo por palabras. Encuentra todos los lugares que hacen lo mismo. |
|  |  | `iterative-retrieval` | ECC | Busca en varias pasadas hasta tener el contexto que hace falta, sin leer el repositorio entero. |
|  |  | `codebase-inspection` | Hermes | Una foto rápida del repositorio: tamaño, lenguajes y proporciones. |
| 4 · Guía de pruebas | `tdd-workflow`, `python-testing`, `ai-regression-testing`, `eval-harness` | `test-collaboration` | ECC | Ata cada «Terminado significa» y cada regla del negocio a una prueba con su número. Así se ve qué está cubierto y qué no. |
|  |  | `module-regression` | ECC | Después de un cambio, corre las pruebas de todo lo que depende de esa pieza, no solo de la pieza. |
|  |  | `react-testing` | ECC | Pruebas de pantallas en React, para ADJUDICADO, J-ROD, Reels Studio y Pixel Fund. |

## ANBU 5 a 9: los revisores

| ANBU | Ya tiene | Se suma | De dónde | Qué le aporta |
|---|---|---|---|---|
| 5 · Revisor de Python | `python-patterns`, `error-handling`, `regex-vs-llm-structured-text` | Ninguna | — | Lo que tiene ya cubre su revisión. Las de depurar Python van al ANBU 12. |
| 6 · Revisor de FastAPI | `fastapi-patterns` | Ninguna | — | La `api-design` de headcount repite la de ECC que ya tiene el Arquitecto. |
| 7 · Revisor web | `react-patterns`, `frontend-patterns`, `accessibility`, `nestjs-patterns`, `frontend-design-direction`, `make-interfaces-feel-better`, `design-system` | `typescript-patterns` | ECC | TypeScript estricto y seguro. Lo usan ADJUDICADO, J-ROD y la parte web de Reels Studio y Pixel Fund (D-0052). |
|  |  | `vite-patterns` | ECC | Vite, la herramienta con la que se arman J-ROD, Reels Studio y Pixel Fund. |
|  |  | `react-performance` | ECC | Pantallas que no se ponen lentas, como las estadísticas en vivo de J-ROD. |
| 8 · Revisor de base de datos | `postgres-patterns`, `database-migrations`, `prisma-patterns`, `redis-patterns` | Ninguna | — | Lo que tiene ya cubre los proyectos de hoy. `data-migration` (headcount) es para pasar datos entre sistemas, y la lleva Ging. |
| 9 · Revisor de seguridad | `security-review`, `agent-security-hardening`, `mcp-dependency-review`, `safety-guard` | `security-architecture-review` | headcount, Seguridad | Revisa el diseño antes de construirlo, no solo el código después. |
|  |  | `requesting-code-review` | Hermes | Antes de cada subida corre un escaneo de seguridad y los controles de calidad. |
|  |  | `security-scan` | ECC | Revisa los cambios en la carpeta `.claude/` (agentes, skills y reglas) en busca de instrucciones peligrosas. También se le propuso a Gojo. |

## ANBU 10 a 15: encontrar, arreglar, probar y documentar

| ANBU | Ya tiene | Se suma | De dónde | Qué le aporta |
|---|---|---|---|---|
| 10 · Cazador de fallas silenciosas | `error-handling`, `agent-introspection-debugging`, `loop-design-check` | `click-path-audit` | ECC | Sigue cada botón de punta a punta y encuentra funciones que, cada una por su lado, funcionan pero se anulan entre sí. Es justo una falla silenciosa. |
| 11 · Simplificador | `coding-standards` | Ninguna | — | Lo que tiene alcanza. `simplify-code` (Hermes) usa cuatro agentes a la vez, y eso se dejó fuera en D-0049. |
| 12 · Resolvedor de errores | `error-handling`, `docker-patterns` | `systematic-debugging` | headcount, Tecnología | Encuentra la causa de fondo antes de proponer un arreglo. Es la regla de anotar cada error con su causa en `ERRORES.md`. |
|  |  | `python-debugpy` | Hermes | Depurar Python paso a paso: Ego, la central, Pixel Fund y el motor de Reels Studio. |
|  |  | `node-inspect-debugger` | Hermes | Depurar Node y TypeScript paso a paso: ADJUDICADO, J-ROD y las apps de escritorio. |
|  |  | `rest-graphql-debug` | Hermes | Depurar una API que responde mal: códigos de estado, permisos y forma de los datos. |
| 13 · Probador web | `e2e-testing`, `browser-qa` | `dogfood` | Hermes | Usa la app como un usuario que explora, y deja cada falla con su evidencia. |
|  |  | `adversarial-ux-test` | Hermes | Se hace pasar por un usuario difícil para encontrar lo que molesta o confunde. |
|  |  | `canary-watch` | ECC | Comprueba la página después de cada subida: que cargue, sin errores y sin ponerse lenta. Estaba en la lista de D-0049 sin dueño. |
|  |  | `ui-demo` | ECC | Graba videos de demostración con Playwright. Sirve para el portafolio y para la muestra que no se opera (D-0068). |
| 14 · Especialista SEO | `seo` | `seo-strategy` | headcount, Generación de demanda | Revisión completa del sitio para buscadores: salud técnica, estructura y enlaces internos. |
|  |  | `ai-search-optimization` | headcount, Generación de demanda | Que ALOIO aparezca y se cite bien en las respuestas de ChatGPT y otras IA. Es un pendiente del plan maestro. |
|  |  | `landing-page-cro-expert` | headcount, Generación de demanda | Revisa y reescribe una landing para que convierta más. Las landings son uno de los servicios de ALOIO. |
| 15 · Documentador | `bitacora-aloio` (propia, por escribir) | `code-wiki` | Hermes | Documentación de cualquier repositorio, con diagramas. |
|  |  | `code-tour` | ECC | Recorridos paso a paso por el código, con archivo y línea. Sirve para que alguien nuevo entienda un proyecto. |
|  |  | `pr-lens` | Hermes | Dibuja cada cambio como un diagrama animado de la arquitectura. Le sirve también a Sai para construir en público (ByAloio). |

## Mirados y dejados fuera

| Skill | De dónde | Por qué no entra |
|---|---|---|
| `delivery-gate`, `gateguard`, `plankton-code-quality` | ECC | Son ganchos que actúan solos en cada edición. Los ganchos quedaron fuera en D-0049. |
| `subagent-driven-development`, `parallel-agent-delivery`, `simplify-code`, `dev-team` | Hermes, headcount y ECC | Ponen varios agentes a trabajar a la vez. Para un solo constructor es complejidad de más (D-0049). |
| `documentation-lookup`, `codehealth-mcp` | ECC | Dependen de servicios externos (Context7 y CodeScene). |
| `architecture-decision-records`, `module-governance` | ECC | Repiten `DECISIONES.md` y el método ALOIO. |
| `windows-desktop-e2e` | ECC | Prueba programas nativos de Windows (WPF, WinForms), no apps hechas con Electron o Tauri como las nuestras. |
| `generating-python-installer` | ECC | Instaladores de Python para Windows. Hoy ningún proyecto lo necesita; queda en reserva. |
| `github`, `github-ops`, `issue-review` | Hermes y ECC | El trabajo con GitHub ya lo cubren `git-workflow` y Claude Code. |
| `api-design` | headcount | Repite la `api-design` de ECC que ya tiene el Arquitecto. |
| `nutrient-document-processing` | ECC | Depende de una API de pago. |
| Lenguajes que no usamos (Go, Rust, Java, Kotlin, Vue, Django y otros) | ECC | Siguen en reserva hasta que un proyecto los elija (D-0052). |

## Lo que falta decidir

- [ ] Aprobar lo que se suma a cada ANBU, o quitar lo que no te convenza.
- [ ] Al aprobarlo, paso cada skill a la ficha de Construcción y al catálogo de Gedo Mazo. El kit del método lleva a cada repositorio solo las que usa: las de React y Vite no van a la central, que es en Python.
