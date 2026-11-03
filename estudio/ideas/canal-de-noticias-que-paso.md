# Idea a futuro: «¿Qué pasó?», canal de noticias automatizado

_Guardada el 2026-11-02 (D-0167 (WEB)) a partir de sus conversaciones con Gemini. El nombre «¿Qué pasó?» es de Gregory._

## La idea (abril de 2026)
- **Cuaderno «Automatización periodística»** (NotebookLM, 2026-04-16): investigar soluciones que faciliten o automaticen el trabajo de periodistas y empresas de comunicación. Después, Gregory: «quiero crear un canal noticioso que funcione en YouTube Shorts, YouTube normal, TikTok e Instagram», empezando por **encontrar las noticias más relevantes de forma automatizada**.
- **Gems «QUE PASO?» y «System prompt — ¿Qué pasó?»**: un programa de actualidad con tono dinámico, informativo y satírico, con un **presentador digital**; convierte la información en 10 escenas continuas de 10 segundos (guion y descripciones para generar el video).

**FALTA (preguntas para Gregory cuando la retome):** si es un canal propio de ALOIO, de Gregory o un servicio para medios; qué temas (RD, mundo, un nicho); cómo se gana dinero (anuncios de las plataformas, patrocinios, servicio).

## Piezas necesarias

### Imprescindibles
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 1 | Encontrar noticias solas y filtrarlas por relevancia | encontrada | El cuaderno de abril ordena por prioridad: monitoreo y alertas, extracción de datos sin código y filtro con IA. Kite ya vigila fuentes (blog de Anthropic, Hermes) y Lightpanda u Obscura navegan (D-0121, D-0143 (WEB)) |
| 2 | Guion en el formato del programa | encontrada | Los Gems «¿Qué pasó?» (en `aloio-historial/byaloio/gemini/gems/`) |
| 3 | Verificar los datos antes de publicar | falta | El cuaderno lo marca como estratégico pero complejo; una noticia falsa publicada es el mayor riesgo |
| 4 | Producir el video con el presentador digital | encontrada | Proyectos de Flow de Gregory; herramientas de video ya vistas (Hyperframes, Higgsfield) |
| 5 | Publicar en las cuatro plataformas | falta | — |

### Deseables
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 6 | Servicio para medios: lo mismo para un periódico o una emisora | falta | Sugerencia, no dicha por Gregory |

## Piezas encontradas (fuentes)
| Fecha | Qué | Fuente | Pieza | Dónde se revisó |
| --- | --- | --- | --- | --- |
| 2026-04-16 | Investigación «Automatización periodística»: cinco áreas ordenadas por relevancia y el plan del canal | Cuaderno de NotebookLM (`aloio-historial/byaloio/gemini/notebooklm/17bcba74-…`) | 1, 3 | D-0167 (WEB) |
| 2026 | Gems «QUE PASO?», «Copia de QUE PASO?», «Que paso 2 escenas y narración - grock» y su system prompt | Gems de Gregory (`aloio-historial/byaloio/gemini/gems/`) | 2, 4 | D-0167 (WEB) |

## Preguntas abiertas y riesgos
- Contenido de actualidad con sátira y presentador hecho con IA: cuidar derechos de autor de las fuentes, no inventar hechos y avisar que el presentador es digital (reglas de las plataformas).
- Que no choque con su empleo en CERTV (medio público): se aclara con Gregory antes de empezar.

## Umbral de aviso
Ego avisa cuando la pieza 3 (verificación) tenga algo encontrado y Gregory haya respondido para quién es el canal.
