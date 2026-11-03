# Idea a futuro: Domvicio

_Guardada el 2026-10-31 (D-0132 (WEB)). Nombre dado por Gregory._

## La idea (2026-10-31)
«Una plataforma de apuestas con juegos tradicionales dominicanos de mesa.» Gregory la ha tenido «siempre» y dice que **ya había avanzado algo**.

## Lo avanzado en abril (encontrado el 2026-11-02, D-0167 (WEB))
Estaba en un cuaderno de NotebookLM, «DOM VICIO», del 2026-04-20 (copia limpia en `aloio-historial/byaloio/gemini/notebooklm/edc21599-fe0a-4119-951a-77e094a6886d.jsonl`). Lo que pidió Gregory entonces, en sus palabras: un **juego para móviles** que represente «el bajo mundo dominicano en el campo de los juegos de mesa y apuestas», con sus variantes de los sitios populares de RD.
- **Juegos:** dominó (pintintín, son, frente, 1 contra 1), casino (el 21 dominicano, que no es el blackjack, póker y el «robao» 3 y 2) y **damas**, por categorías, con una ventana para que cada mesa cambie las reglas.
- **Mesas:** los usuarios abren mesas gratis o con dinero.
- **Lo que preparó Gemini (sin verificar):** reglas del pintintín, del 3 y 2 y del 21; arquitectura con servidor que decide todo (el celular solo muestra), monedero en una base aparte que nunca pierde ni duplica dinero, defensas contra trampas y contra jugadores en complicidad, una primera mirada a la ley (en RD los juegos de azar los regula el Ministerio de Hacienda, con su Dirección de Casinos y Juegos de Azar, y piden licencia para operar en línea) y referencias de YouTube; además, instrucciones completas para que una IA hiciera el diseño (el «backend» lo iba a hacer aparte) y los minijuegos.
- **Cuidado:** es investigación de Gemini de abril; lo legal y las reglas se vuelven a comprobar antes de usarlos (lo legal, con un abogado dominicano).

**FALTA (preguntas para Gregory cuando la retome):**
- Si el dinero real sigue en pie o empieza con fichas.
- Para quién: público de RD, la diáspora o ambos.
- Si es producto propio (línea 2) o algo para un cliente.

## Piezas necesarias

### Imprescindibles
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 1 | Permiso legal para apuestas en RD (qué licencia piden, quién la da, cuánto cuesta) | falta | Primera mirada de Gemini en abril (Dirección de Casinos y Juegos de Azar, Ministerio de Hacienda), sin verificar. Kurapika y Cheadle. **Es la pregunta que puede bloquear la idea**: se responde antes de construir nada |
| 2 | Reglas de cada juego programadas y probadas | encontrada | Reglas del pintintín, el 3 y 2 y el 21 escritas en abril (cuaderno de NotebookLM); falta comprobarlas y programarlas |
| 3 | Mesa en tiempo real con varios jugadores | falta | — |
| 4 | Monedero, apuestas y cobros (depósitos y retiros) | falta | Las pasarelas vistas para Hinata (AZUL, CardNET, PayPal, D-0099) son para cobrar servicios; para apuestas hay que confirmar si se permiten |
| 5 | Juego justo y contra trampas (reparto al azar comprobable, detección de jugadores en complicidad) | encontrada | Diseño de abril: servidor que decide todo y defensas contra complicidad (cuaderno de NotebookLM); sin probar |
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
| 2026-04-20 | Investigación propia de Gregory con Gemini: juegos, reglas, arquitectura, seguridad, primera mirada legal, referencias e instrucciones para la IA de diseño | Cuaderno «DOM VICIO» de NotebookLM (`aloio-historial`) | 1 (sin verificar), 2, 5 | D-0167 (WEB) |
| 2026-10-31 | Plantilla que convierte Claude Code en un estudio de videojuegos: 49 agentes en tres niveles (directores, jefes de área y especialistas), 74 skills de `/start` a `/release-checklist`, 15 hooks, 62 plantillas de documentos y un ajuste de cuánta documentación exige. Los agentes preguntan y esperan aprobación antes de escribir. Trae equipos para Godot 4, Unity y Unreal 5. **No trae nada de apuestas, pagos ni mesas en tiempo real.** | `github.com/Donchitos/Claude-Code-Game-Studios`, MIT, unas 26.900 estrellas | 7 (y apoyo para 2 y 3) | D-0132 (WEB) |

## Preguntas abiertas y riesgos
- **Lo legal manda.** Si el permiso no es viable para ALOIO, la idea puede cambiar a una versión sin dinero real (con fichas, publicidad o suscripción). Lo decide Gregory.
- Un sistema de apuestas maneja dinero de terceros: entra en la lista de lo delicado (D-0057) y en la revisión de Seguridad desde el diseño.
- Game Studios trae su propio método (fases, documentos, agentes); hay que ver cómo convive con el método ALOIO antes de usarlo, para no duplicar (D-0049). Antes de instalarlo, pasa por SkillSpector (D-0094).

## Umbral de aviso
Ego avisa cuando la pieza 1 (permiso legal) tenga respuesta y las piezas 2 a 7 estén listas o encontradas. Hoy: **3 de 7 encontradas (2, 5 y 7), ninguna probada; la pieza legal tiene una primera mirada sin verificar.**
