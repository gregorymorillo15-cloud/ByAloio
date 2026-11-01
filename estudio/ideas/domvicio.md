# Idea a futuro: Domvicio

_Guardada el 2026-10-31 (D-0132 (WEB)). Nombre dado por Gregory._

## La idea (2026-10-31)
«Una plataforma de apuestas con juegos tradicionales dominicanos de mesa.» Gregory la ha tenido «siempre» y dice que **ya había avanzado algo**. Ese avance no apareció en el cerebro, en los repositorios de GitHub, en Google Drive ni en los chats de claude.ai (búsqueda del 2026-10-31): puede estar en su PC o en otra herramienta. **FALTA** traerlo.

**FALTA (preguntas para Gregory, una a la vez cuando la retome):**
- Qué juegos entran (sugerencia, no dicho por Gregory: dominó, brisca, ludo u otros de mesa).
- Si se apuesta con dinero real o con fichas.
- Para quién: público de RD, la diáspora o ambos.
- Si es producto propio (línea 2) o algo para un cliente.

## Piezas necesarias

### Imprescindibles
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 1 | Permiso legal para apuestas en RD (qué licencia piden, quién la da, cuánto cuesta) | falta | Kurapika y Cheadle. **Es la pregunta que puede bloquear la idea**: se responde antes de construir nada |
| 2 | Reglas de cada juego programadas y probadas | falta | — |
| 3 | Mesa en tiempo real con varios jugadores | falta | — |
| 4 | Monedero, apuestas y cobros (depósitos y retiros) | falta | Las pasarelas vistas para Hinata (AZUL, CardNET, PayPal, D-0099) son para cobrar servicios; para apuestas hay que confirmar si se permiten |
| 5 | Juego justo y contra trampas (reparto al azar comprobable, detección de jugadores en complicidad) | falta | — |
| 6 | Verificación de edad e identidad de los jugadores | falta | — |
| 7 | Un método para construir el juego | encontrada | Claude Code Game Studios (abajo) |

### Deseables
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 8 | Modo de práctica con fichas, sin dinero, para probar antes del dinero real | falta | Sugerencia: igual que el monedero ficticio de la sala de Polymarket en Pixel Fund |
| 9 | Juego responsable (límites de gasto y de tiempo por jugador) | falta | — |

## Piezas encontradas (fuentes)
| Fecha | Qué | Fuente y licencia | Pieza | Dónde se revisó |
| --- | --- | --- | --- | --- |
| 2026-10-31 | Plantilla que convierte Claude Code en un estudio de videojuegos: 49 agentes en tres niveles (directores, jefes de área y especialistas), 74 skills de `/start` a `/release-checklist`, 15 hooks, 62 plantillas de documentos y un ajuste de cuánta documentación exige. Los agentes preguntan y esperan aprobación antes de escribir. Trae equipos para Godot 4, Unity y Unreal 5. **No trae nada de apuestas, pagos ni mesas en tiempo real.** | `github.com/Donchitos/Claude-Code-Game-Studios`, MIT, unas 26.900 estrellas | 7 (y apoyo para 2 y 3) | D-0132 (WEB) |

## Preguntas abiertas y riesgos
- **Lo legal manda.** Si el permiso no es viable para ALOIO, la idea puede cambiar a una versión sin dinero real (con fichas, publicidad o suscripción). Lo decide Gregory.
- Un sistema de apuestas maneja dinero de terceros: entra en la lista de lo delicado (D-0057) y en la revisión de Seguridad desde el diseño.
- Game Studios trae su propio método (fases, documentos, agentes); hay que ver cómo convive con el método ALOIO antes de usarlo, para no duplicar (D-0049). Antes de instalarlo, pasa por SkillSpector (D-0094).

## Umbral de aviso
Ego avisa cuando la pieza 1 (permiso legal) tenga respuesta y las piezas 2 a 7 estén listas o encontradas. Hoy: **1 de 7 encontrada, ninguna probada; la pieza legal sigue sin revisar.**
