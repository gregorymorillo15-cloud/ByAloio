# Idea a futuro: modelos de IA propios (entrenados por ALOIO)

_Guardada el 2026-11-02 (D-0148 (WEB)). Nombre de trabajo; Gregory no lo ha elegido (suele nombrar las piezas con personajes de anime)._

## La idea (2026-11-02)
Al revisar Soup, Gregory pidió anotarlo («Siii, anótalo»). La idea: **entrenar modelos de IA abiertos con datos propios** para tres usos:
1. Un modelo de ALOIO, en nuestro servidor, para tareas repetitivas y baratas (clasificar documentos, responder preguntas frecuentes de un cliente), gastando menos IA y sin que los datos salgan de casa.
2. Un servicio para clientes: un modelo ajustado a la forma de hablar y los datos de su empresa, para uso privado.
3. Un modelo para ADJUDICADO, J-ROD u otro producto cuando junten suficientes datos.

### Proyecto personal de Gregory (2026-12-30, D-0196 (WEB))
Gregory: «Agrega a mi repositorio de ALOIO al cerebro mis intenciones de en el futuro usar este repositorio luego de terminas el curso de Harvard para crear y entrenar un modelo propio como proyecto personal». Es decir: **al terminar CS50 AI (Harvard), usar Soup para crear y entrenar un modelo propio, como proyecto personal**. Sin fecha ni plan todavía.

**FALTA (preguntas para Gregory cuando la retome):** cuál de los tres usos va primero; en qué máquina se entrena (PC, servidor o nube por horas); y, para el servicio, el precio.

## Piezas necesarias

### Imprescindibles
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 1 | Una herramienta para entrenar sin equipo caro | encontrada | Soup (abajo) |
| 2 | Datos: cientos o miles de ejemplos limpios de una misma tarea | falta | Los proyectos todavía no los juntan; sugerencia: que Ego guarde los casos resueltos como ejemplos desde ya |
| 3 | Dónde correr el modelo ya entrenado | encontrada | Soup exporta para Ollama y llama.cpp; falta el servidor |
| 4 | Una prueba para saber si el modelo propio es suficientemente bueno frente a Claude | encontrada | Soup trae evaluación y una puerta «se entrega / no se entrega»; por probar |
| 5 | Permiso de los clientes para usar sus datos y control de que el modelo no repita datos personales ni claves | falta | Kurapika y Cheadle; Ley 172-13 e ISO 27701 (`estudio/cumplimiento-iso.md`) |

### Deseables
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 6 | Un caso propio que mostrar antes de venderlo | falta | Primero el uso 1 en ALOIO |

## Piezas encontradas (fuentes)
| Fecha | Qué | Fuente y licencia | Pieza | Dónde se revisó |
| --- | --- | --- | --- | --- |
| 2026-11-02 | Soup: ajusta modelos abiertos con un comando; un modelo de 8B en una tarjeta gráfica de 4 GB; plantillas de conversación, código, experto, razonamiento, imagen y audio; exporta para Ollama y llama.cpp; evalúa el resultado | `MakazhanAlpamys/Soup` (`soup-cli` 0.77.1), Apache 2.0 | 1, 3, 4 | D-0148 (WEB) |
| 2026-12-30 | Soup revisado otra vez, por dentro: 0.78.0, marcado «Alpha» en su `pyproject.toml`; entrenar 8B en 4 GB sigue en BETA (capa por capa desde la RAM, solo familias probadas, un solo proceso); un error que entrenaba mal sin avisar se corrigió en la 0.73; trae cuaderno de Google Colab gratis | `MakazhanAlpamys/Soup` (`soup-cli` 0.78.0), Apache 2.0 | 1, 3, 4 | D-0196 (WEB) |

## Preguntas abiertas y riesgos
- Un modelo pequeño propio rara vez iguala a Claude: sirve para tareas estrechas y repetidas, no para pensar.
- Entrenar con datos de clientes es un riesgo legal y de seguridad: el modelo puede repetir lo que aprendió.
- Mantenerlo cuesta: cada modelo nuevo de base obliga a reentrenar.

## Umbral de aviso
Cuando haya un uso elegido, al menos unos cientos de ejemplos limpios de esa tarea y dónde correrlo, Ego avisa: «Modelos propios ya tiene piezas para su etapa cero».
