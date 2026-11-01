# Decisiones de ALOIO del 1 de noviembre de 2026: Agent Beacon, a la reserva, y un servicio nuevo (D-0144 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0143 (WEB), a las 03:56 del 2026-11-01). Rama `ampliar-agentes`.

## D-0144 (WEB) · 2026-11-01 · Agent Beacon no se instala ahora; queda en reserva y da pie a un servicio de auditoría de agentes de IA
Gregory pidió investigar «Beacon». Hay varios proyectos con ese nombre; el que encaja es **Agent Beacon** (si era otro, se revisa). Gregory: «Sí, me gusta lo de ofrecer servicios con él, también anota eso».

**Qué es:** `github.com/Asymptote-Labs/agent-beacon`, de Asymptote Labs, licencia **MIT**, último commit `efbfef4` del 2026-11-01. Memoria y registro para agentes de programación de **más de 20 herramientas** (Claude Code, Codex, Gemini CLI, Cursor, Hermes, DeepSeek Harness…):
1. graba cada sesión completa (pedidos, respuestas, comandos, archivos, aprobaciones, MCP y gasto) en un formato común (OpenTelemetry);
2. saca lecciones (cómo se hace algo, cómo se arregló un error) y las presenta para revisarlas y aprobarlas;
3. comparte lo aprobado con todas las herramientas por MCP o skills.
También envía ese registro a herramientas de seguridad (Splunk, Datadog, Elastic, Sentinel, Wazuh…) y trae un panel local.

### 1. No se instala ahora; queda en reserva
- **Duplica lo que ya existe:** el ciclo de aprendizaje con dueño (Netero, D-0124 (WEB)), `aloio-historial`, `ERRORES.md` y la memoria de Ego. Lo único nuevo para ALOIO es **juntar el historial de varias herramientas** en un solo lugar, y hoy todo es Claude Code.
- **Cuidados (parecidos a Claude-Mem, D-0120 (WEB)):** su instalación elige por defecto **mandar todo a su nube** (Beacon Cloud, de Asymptote Labs) y hay que elegir «Local» a propósito; **graba todo, incluidos comandos** que pueden traer claves o datos de clientes; e **instala skills por su cuenta** en la carpeta de Claude, sin pasar por SkillSpector (D-0094), salvo que se apague.
- **Cuándo se vuelve a mirar:** cuando Gregory use Codex o Gemini CLI con frecuencia junto a Claude Code (D-0141 (WEB)).
- **Si se instala:** solo en modo local, sin sus skills automáticas, con un filtro que quite claves, y con la revisión de fallos conocidos de siempre (nivel 1).

### 2. Servicio nuevo: auditoría de agentes de IA para empresas
Ofrecerles a las empresas **ver y auditar qué hacen los agentes de IA en sus computadoras y sistemas** (comandos, archivos, herramientas, conexiones, gasto) y entregarles un informe con riesgos y recomendaciones. Encaja con lo que vende ALOIO (seguridad y confianza), con la auditoría de seguridad de Maki y Gojo y con SkillSpector como servicio (D-0094).
- Guardado como **idea a futuro**: `estudio/ideas/auditoria-de-agentes-de-ia.md` (fila en `estudio/ideas/LEEME.md`), con sus piezas: 3 de 5 imprescindibles encontradas; faltan contrato y manejo de datos del cliente (Kurapika y Cheadle) y precio.
- Con un cliente, Beacon iría **solo en modo local** y con acuerdo escrito sobre qué se graba y quién lo ve.
- Nombre del servicio: lo elige Gregory.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): sí, da origen a la idea nueva del punto 2.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0144 (WEB).
- `gedo-mazo/reserva.md`: copiar la fila de Agent Beacon desde `gedo-mazo/borradores/web-2026-10-31/reserva-web.md`.
- `estudio/servicios-y-precios.md`: anotar la auditoría de agentes de IA como servicio en estudio (precio FALTA), junto a la auditoría de seguridad y Desmonte.
- Fichas de Maki y Gojo: el servicio como posible encargo futuro.
