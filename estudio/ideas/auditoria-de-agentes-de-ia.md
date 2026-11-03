# Idea a futuro: servicio de auditoría de agentes de IA para empresas

_Guardada el 2026-11-01 (D-0144 (WEB)). Nombre de trabajo; Gregory no lo ha elegido (suele nombrar las piezas con personajes de anime)._

## La idea (2026-11-01)
Al revisar Agent Beacon, Gregory: «me gusta lo de ofrecer servicios con él, también anota eso». El servicio: **ver y auditar qué hacen los agentes de IA en las computadoras y sistemas de una empresa** (qué comandos corren, qué archivos tocan, qué herramientas y conexiones usan, cuánto gastan) y entregarle a la empresa un informe con riesgos y recomendaciones.

**FALTA (preguntas para Gregory cuando la retome):** a quién se ofrece primero; si es una auditoría de una vez, un servicio mensual o ambos; y el precio.

## Piezas necesarias

### Imprescindibles
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 1 | Una herramienta que registre lo que hacen los agentes en la empresa del cliente | encontrada | Agent Beacon (abajo) |
| 2 | Quién audita y cómo se escribe el informe | encontrada | Maki y Gojo, con `registro-de-hallazgos` e `informe-de-auditoria-aloio` (skills propias por escribir, PLAN de Gedo Mazo) |
| 3 | Revisión de las skills que usan los agentes del cliente | encontrada | SkillSpector ya se pensó también como servicio (D-0094) |
| 4 | Contrato y permiso escrito del cliente, y manejo de sus datos (lo que se graba puede traer claves o datos personales) | falta | Kurapika y Cheadle |
| 5 | Precio y alcance | falta | Como el de la auditoría de seguridad y el de Desmonte (D-0093), todavía FALTA |

### Deseables
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 6 | Un caso propio que mostrar: usar el registro en los agentes de ALOIO primero | falta | Cuando Gregory use varias herramientas (Claude Code, Codex, Gemini CLI, D-0141 (WEB)) |
| 7 | Reglas para detectar conductas de riesgo (borrar en producción, leer claves, subir datos afuera) | encontrada | Beacon trae reglas de detección para herramientas de seguridad (carpeta `rules/`); por revisar. También la categoría `ai` (seguridad de IA) de Claude-Red (`pruebas-de-intrusion.md`, D-0172) |

## Piezas encontradas (fuentes)
| Fecha | Qué | Fuente y licencia | Pieza | Dónde se revisó |
| --- | --- | --- | --- | --- |
| 2026-11-01 | Agent Beacon: registra las sesiones de más de 20 herramientas de agentes (Claude Code, Codex, Gemini CLI, Cursor…): pedidos, respuestas, comandos, archivos, aprobaciones, MCP y gasto; en formato común (OpenTelemetry); envía a herramientas de seguridad (Splunk, Datadog, Elastic, Sentinel, Wazuh…) o lo deja en la máquina | `Asymptote-Labs/agent-beacon`, MIT | 1, 7 | D-0144 (WEB) |
| 2026-10-29 | SkillSpector como servicio de revisión de skills | `NVIDIA/SkillSpector`, Apache 2.0 | 3 | D-0094 |

## Preguntas abiertas y riesgos
- **Los datos del cliente:** Beacon graba todo, incluidos comandos que pueden traer claves o datos personales. Para un cliente: **solo modo local** (nada a la nube de Asymptote Labs), con filtro de claves y acuerdo escrito sobre qué se graba y quién lo ve.
- **Encaja con lo que vende ALOIO:** seguridad y confianza. Puede venderse junto con la auditoría de seguridad que ya se hizo de regalo a Lee Bryan.

## Umbral de aviso
Ego avisa cuando las piezas 4 y 5 tengan respuesta y la 1 esté probada en ALOIO. Hoy: **3 de 5 imprescindibles encontradas, ninguna probada.**
