# Comprobación de las fuentes dudosas del filtro de la etapa cero (2026-11-06)

Hecha en claude.ai (WEB) el 2026-11-06, a pedido de Gregory, para cumplir el punto 2 (d) y el punto 3 de D-0183. Revisa los datos sin fuente clara de `2026-11-05-etapa-cero-filtro.md` (lo escribió el mismo modelo que el informe de Gemini) contra el informe completo (`2026-11-05-etapa-cero-gemini.md`) y contra fuentes de la web.

## Resultado en corto
- **Se confirman 5:** el tope de `CLAUDE.md`, el de `AGENTS.md`, la fecha y el cambio de ISO 27701, la fecha de ISO 42005 y que existe la revisión de instrucciones de Claude Code.
- **Se corrige 1:** «al menos 20 pruebas de IA» no es una exigencia de Anthropic. Anthropic dice que basta con **empezar** con 20 a 50 casos sacados de fallos reales.
- **Quedan 3 sin comprobar,** y ninguno entra en las 12 piezas.

## Detalle

| Dato del filtro | Resultado | Qué dice la fuente |
| --- | --- | --- |
| `CLAUDE.md` de menos de 200 líneas | **Confirmado** (es una meta, no un corte) | La documentación de Claude Code pide apuntar a menos de 200 líneas por archivo, porque un archivo más largo gasta contexto y se sigue peor. El archivo se carga entero aunque sea más largo; el tope de 200 líneas o 25 KB que corta es el de la memoria automática (`MEMORY.md`), no el de `CLAUDE.md`. Fuentes secundarias que citan la documentación: dev.to (Kotzero; Yusuf Khan), memx.app. La página oficial (`code.claude.com/docs/en/best-practices`) no se pudo abrir desde la web. |
| `AGENTS.md` de menos de 32 KiB | **Confirmado** | La documentación oficial de Codex: deja de sumar archivos cuando el tamaño combinado llega a `project_doc_max_bytes`, que por defecto es 32 KiB (developers.openai.com/codex/guides/agents-md). El límite es para todos los `AGENTS.md` juntos, no por archivo. |
| ISO/IEC 27701:2025, independiente de la 27001 | **Confirmado** | Publicada el 14 de octubre de 2025; reemplaza la de 2019 y ya no es una extensión de la 27001 (DNV; Kiwa). **Sin confirmar:** el plazo de transición «hasta el 1 de octubre de 2028» del informe. DNV dice que el IAF todavía no había fijado las reglas de transición. |
| ISO/IEC 42005:2025 (evaluación de impacto de la IA) | **Confirmado**, con un matiz | Publicada en mayo de 2025, primera edición, 39 páginas (iso.org; IEC Webstore). **Es una guía y no se certifica**: la obligación de evaluar el impacto viene de ISO 42001 (cláusula 6.1.4), y la 42005 dice cómo hacerlo. |
| «Al menos 20 pruebas de IA antes de producción» | **Corregido** | Anthropic («Demystifying evals for AI agents», enero de 2026) recomienda **empezar temprano con 20 a 50 tareas** sacadas de fallos reales y de lo que ya se prueba a mano; no exige un mínimo para salir a producción. El propio informe de Gemini lo citaba bien («paso 0: 20 a 50 tareas»), pero el filtro lo convirtió en «≥ 20 obligatorio». Si ALOIO quiere un mínimo, es **regla propia**, y hay que decirlo así (decisión de Gregory). |
| `/doctor prompt-audit` | **Confirmado** (fuentes secundarias) | Llegó con Claude Code 2.1.283 (25 de septiembre de 2026): revisa `CLAUDE.md`, `AGENTS.md`, skills, agentes y comandos y busca instrucciones viejas o que se contradicen (thepromptshelf.dev, wmedia.es, arte.itlibra.com). |
| `claude plugin eval` (Claude Code 2.1.269) | **Sin comprobar** | Solo lo dice el informe. No entra en las piezas. |
| ISO/IEC/IEEE 24748-8:2026 (lista de «listo para construir») | **Sin comprobar** | Solo lo dice el informe. No entra en las piezas. |
| 73 controles de ISO 27701:2025 | **Sin comprobar** | Los 93 de ISO 27001:2022 y los 38 de ISO 42001 sí son los conocidos. No cambia nada: el filtro ya dice que el proyecto pequeño **no** levanta todos los controles. |

## Lo que cambia en la propuesta
1. En la pieza de IA (P10) y en la puerta G3: «empezar con 20 a 50 casos de prueba sacados de fallos reales y de las pruebas a mano, y sumar un caso con cada error nuevo». El mínimo para salir a producción queda como decisión de Gregory.
2. En la pieza del repositorio base (P11): «`CLAUDE.md` corto, con meta de menos de 200 líneas». Hoy el `CLAUDE.md` del cerebro tiene 120 líneas pero 16 KB, porque sus líneas son largas, y la sección 7 crece cada sesión: conviene revisarlo con `/doctor prompt-audit` (sirve también a D-0188 (WEB)).
3. En la pieza de datos (P06): ISO 27701:2025 sin el plazo de transición, que no está confirmado.
4. En la pieza de seguridad (P07): la evaluación de impacto de la IA se exige por ISO 42001 y se hace **siguiendo la guía** ISO 42005.

Propuesta completa: `docs/propuestas/2026-11-06-etapa-cero/metodologia-etapa-cero.md`.
