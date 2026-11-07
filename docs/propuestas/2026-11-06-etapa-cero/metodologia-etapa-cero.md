# Propuesta: la etapa cero completa en el método ALOIO (2026-11-06)

Preparada en claude.ai (WEB) para cumplir el punto 3 de D-0183. **Es una propuesta:** no cambia `estudio/metodologia.md` ni el kit hasta que Gregory la apruebe; después la aplica el agente de VS Code (sección 10 de `CLAUDE.md`: mientras se construye, los documentos del cerebro se proponen). Base: D-0037, D-0182, D-0183, el filtro `estudio/investigaciones/2026-11-05-etapa-cero-filtro.md` y la comprobación `estudio/investigaciones/2026-11-06-etapa-cero-comprobacion.md`.

Lo nuevo frente al filtro: **en qué fase (0 a 5) va cada pieza**, los nombres de documentos de ALOIO (no `SPEC.md` ni `PLANS.md`, D-0183 punto 2 (b)), la puerta G1 ajustada y lo corregido en la comprobación.

---

## Texto propuesto para `estudio/metodologia.md` (sección nueva después de la tabla del ciclo)

### La etapa cero completa: 12 piezas y 6 puertas (D-0183)
La etapa cero está completa cuando el proyecto tiene sus 12 piezas y cruza las 6 puertas. **Un agente no debe tener que adivinar nada que cambie el producto:** si tiene que suponer un dato, un estado o qué hacer ante un fallo, falta una pieza.

#### Las piezas, fase por fase
| Fase | Pieza | Qué tiene que quedar escrito | Dónde queda |
| --- | --- | --- | --- |
| 0. Descubrimiento | **P01. Propósito, meta y lo que no se hará** | El problema con su número de hoy (línea base, por ejemplo «45 minutos por expediente»), la meta con número, **al menos 3 cosas que el proyecto no hará**, aprobadas por el cliente, y quién está involucrado | Especificación, sección 1 |
| 0. Descubrimiento | **P02. Cómo funciona hoy el negocio** | El proceso validado por el cliente, los **estados** por los que pasa cada caso (por ejemplo, borrador → revisado → firmado) y las **reglas que el sistema nunca permite romper** (las controla el servidor, no solo la pantalla) | Especificación, sección 2 |
| 1. Reglas del proyecto | **P11. Repositorio base con sus protecciones** | `CLAUDE.md` corto (meta: menos de 200 líneas), `AGENTS.md` y `GEMINI.md`, los comandos exactos de prueba, los ganchos que frenan al agente si una prueba falla o si toca un archivo protegido, y el revisor aparte | Repositorio |
| 2. Especificación | **P03. Funciones** | Cada función con un número propio, escrita como «cuando pase X, el sistema hace Y», con su **caso bueno, su caso raro y su caso de error**, y lo que debe cuidar de seguridad | Especificación |
| 2. Especificación | **P04. Velocidad, disponibilidad y costo** | Metas con número (cuánto tarda, cuánto tiempo puede estar caído, cada cuánto se respalda y cuánto se puede perder) y **tope de costo mensual** (servidores, servicios e IA) | Especificación |
| 2. Especificación | **P06. Datos y privacidad** | Qué datos se guardan y de qué tipo, cuáles son sensibles, **quién es dueño de los datos** (el cliente) y qué papel tiene ALOIO (los trata por encargo), cuánto tiempo se guardan, cómo se borran al terminar el contrato y la regla de **no usar datos reales en pruebas** (Ley 172-13, ISO 27701:2025) | Especificación y `cumplimiento-iso.md` |
| 2. Especificación | **P07. Amenazas y protecciones** | Las amenazas (de la web y, si lleva IA, de los agentes: órdenes escondidas, sacar datos por una herramienta, hacer de más), la protección de cada una y la **firma del cliente si decide no pagar una protección**. Si lleva IA: evaluación de su impacto en las personas (la pide ISO 42001 y se hace siguiendo la guía ISO 42005). Solo los controles ISO que toca el producto; el mapa completo es el de ALOIO | `cumplimiento-iso.md` del proyecto |
| 2. Especificación | **P08. Servicios de afuera** | Cada servicio con su costo, sus límites, cómo se entra (las llaves nunca en la pantalla ni en el código) y **qué pasa si se cae** | Especificación |
| 2. Especificación | **P10. La IA del producto** (solo si lleva IA) | Para qué se usa y para qué no, sus herramientas y permisos, qué acciones esperan aprobación de una persona, cómo se defiende de órdenes escondidas y las **pruebas de calidad: empezar con 20 a 50 casos** sacados de fallos reales y pruebas a mano, y sumar uno con cada error nuevo | Especificación y carpeta `evals/` |
| 3. Decisiones | **P05. Arquitectura y contratos** | Las piezas del sistema y cómo se conectan, lo que cada pieza recibe y entrega (los contratos, para que los agentes no inventen nombres ni formatos) y cada decisión con sus alternativas descartadas y su porqué | `docs/bitacora/DECISIONES.md` y especificación |
| 4. Diseño visual | **P09. Pantallas** | El recorrido, los campos de cada pantalla y sus **4 estados** (vacía, cargando, error y listo). Dibujo solo donde aporte; no se exige diseño final de cada pantalla (lo visual se le sigue mostrando a Gregory dibujado antes de construirlo) | Especificación y maquetas |
| 5. Plan por fases | **P12. Plan, pruebas y operación** | Fases con su «Terminado significa», qué archivos toca cada una, los comandos que la comprueban, la prueba que falla antes y pasa después, cómo se deshace si sale mal, la entrega y el soporte | `docs/PLAN.md` y `docs/planes/` |

#### Las 6 puertas de cierre
Se revisan al terminar la fase 5. Si una no pasa, se vuelve a la pieza que falla.
1. **G1 · Nada abierto cambia el producto.** Puede quedar alguna pregunta, pero ninguna que cambie lo que se construye; investigar más ya no cambia decisiones; y ningún requisito usa palabras sin medida («rápido», «fácil»): llevan número.
2. **G2 · Lo dudoso está probado.** Cada servicio de afuera dudoso tiene una prueba rápida que funcionó, y las cuentas de costo y tiempo cuadran con P04.
3. **G3 · Todo tiene su tarea y su prueba.** Cada función, cada regla del negocio y cada protección tiene una tarea en `docs/PLAN.md` y al menos una prueba (en IA, sus casos de P10).
4. **G4 · Revisión en frío.** Un revisor aparte, que no participó (subagente nuevo, como el examinador aparte de D-0170 (WEB)), lee todo y no tiene preguntas que cambien el producto; después lo verifica Gregory.
5. **G5 · Las protecciones funcionan.** Se rompe una prueba a propósito y se intenta tocar un archivo protegido: los ganchos frenan al agente.
6. **G6 · El cliente firma.** Aprueba por escrito los objetivos, lo que no se hará, el papel de cada uno con los datos personales y los costos de operar. En un producto propio, aprueba Gregory.

#### Según el tamaño
- **Proyecto pequeño** (2 a 4 semanas de construcción: una automatización, un bot, un sistema de citas): etapa cero de 2 a 5 días hábiles. Todo cabe en: `CLAUDE.md` con `AGENTS.md` y `GEMINI.md`, **una sola especificación** con las piezas P01 a P10 (8 a 15 páginas), `docs/PLAN.md` y, si lleva IA, `evals/`.
- **Proyecto mediano** (2 a 4 meses: plataformas con varios clientes, pagos o salud; por ejemplo ADJUDICADO): etapa cero de 2 a 3 semanas, con la especificación dividida en varios documentos en `docs/especificacion/`, diagramas completos y amenazas en detalle.
- Las cifras de días y páginas son del informe de Gemini (sin comprobar con datos propios): se ajustan con los primeros proyectos reales.

---

## Cambios en el kit (para la próxima versión del método)
1. Plantilla nueva `estudio/metodo-aloio/plantillas/especificacion.md` con las secciones P01 a P10 (vacías, con una línea de qué va en cada una).
2. Plantilla nueva `estudio/metodo-aloio/plantillas/etapa-cero-cierre.md`: la lista de las 6 puertas con su casilla y quién la revisó.
3. `estudio/metodo-aloio/plantillas/PLAN.md`: en cada fase, «archivos que toca», «comandos que la comprueban» y «cómo se deshace».
4. `estudio/metodo-aloio/plantillas/claude/settings-gancho.json`: los dos ganchos de P11 (frenar si falla una prueba y proteger archivos), con su prueba de G5. Pasa por ANBU 9 porque instala algo en la PC.

## Lo que decide Gregory
1. **Aprobar el reparto de las piezas por fase** (tabla de arriba) y el texto para `estudio/metodologia.md`.
2. **Pruebas de la IA:** Anthropic dice «empezar con 20 a 50 casos», no exige un mínimo. ¿ALOIO fija como regla propia «al menos 20 antes de abrir a usuarios reales»? Recomendación: sí, dicho como regla de ALOIO, porque los bots y agentes son buena parte de lo que se vende y 20 casos es poco trabajo.
3. **Sigue pendiente, sin apuro** (D-0183, punto 2 (c)): si el diagnóstico de 50 USD entrega las primeras piezas (P01, P02 y P04). Antes de decidir, se revisan los dos kits de diagnóstico que le regalaron a Gregory, cuando los comparta.
