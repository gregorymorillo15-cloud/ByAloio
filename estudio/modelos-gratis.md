# Usos de los modelos gratis (D-0173)

_Anotado el 2026-11-03 a pedido de Gregory («okey, anótalos»). Lista viva: el radar de ideas (Kite) la compara con lo nuevo que aparezca, y cada uso nuevo se decide aparte._

## La condición para todos
Por los caminos gratis **no viaja nada sensible**: nada de `clientes/`, `estudio/costos-fijos.md`, `estudio/formalizacion.md`, claves, datos de clientes, dinero, contratos ni decisiones de Gregory (D-0042). Algunos caminos pueden guardar o entrenar con lo que reciben; el de NVIDIA está en FALTA (D-0173, punto 7). Donde manda la calidad (lo que sale en nombre de Gregory, código que se entrega, revisiones de seguridad), se usa Claude (D-0129 (WEB)).

## Caminos que hay hoy
- **NVIDIA directo** (API oficial, clave en `~/.aloio/nvidia.key`): `nvidia/nemotron-3-ultra-550b-a55b`, `mistralai/mistral-large-4-1t-a52b`.
- **Groq por omniroute** (túnel desde la PC, clave `aloio-examinador`): `groq/openai/gpt-oss-120b`, `groq/qwen/qwen3.8-27b`; Groq también tiene modelos de voz a texto (Whisper).
- **Fuera:** suscripciones de otras herramientas (`agy`, `antigravity`, `cl`, `cline`, `cxa`, `dva`, `aug`), caminos de voluntarios (`horde`, `aihorde`), los `:free` y `cfp`.

## Usos

| # | Uso | Estado | Dónde |
| --- | --- | --- | --- |
| 1 | Calificar los exámenes de los agentes con un modelo de otra familia | **en uso** desde el 2026-11-03 | `scripts/examinador.js`, `estudio/fichas/examenes/REGLAS.md` |
| 2 | Pruebas de Ego mientras se construye, con datos inventados | decidido (D-0042) | `docs/PLAN.md`, fases 3 y 4 |
| 3 | Analistas de Pixel Fund | en uso (por omniroute) | proyecto Pixel Fund (su D-0057) |
| 4 | Notas de voz a Ego por Telegram (voz a texto) | posible | fase 3 o 4 de Ego; Groq Whisper |
| 5 | Resumir y redactar noticias públicas | posible | idea «¿Qué pasó?» (`estudio/ideas/canal-de-noticias-que-paso.md`) |
| 6 | Primeros borradores de guiones, títulos e ideas | posible | ideas de canales de contenido y videos de producto |
| 7 | Traducir y resumir documentos públicos (leyes de RD, documentación, repositorios revisados) | posible | Kite, investigaciones |
| 8 | Trabajos simples dentro de Ego: clasificar avisos, ordenar ideas nuevas, revisar formatos | posible | Ego v2 en adelante |

## Descartado
- **Revisor de código de otra familia por «fotos» del cambio** (mandar el cambio como texto a un modelo gratis): Gregory, 2026-11-03: «no quiero un revisor de fotos, tomar esas fotos es un paso extra que gastará más tokens». Los revisores de código siguen siendo agentes de Claude; la diversidad la da un segundo revisor con otro modelo de Claude (D-0173).
