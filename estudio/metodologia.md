# Método ALOIO

Versión de trabajo diario (v1, 2026-10-27, D-0038; v2, 2026-10-30, D-0120: línea de agentes en el diario; v3, 2026-11-02, D-0152: qué agentes hacen falta al iniciar, `AGENTS.md` y `GEMINI.md`, y mapa de cumplimiento ISO; v4, 2026-11-02, D-0159: una rama de trabajo por sesión; v5, 2026-11-05, D-0178: lecciones de Reels Studio en el inicio de sesión; v6, 2026-11-13, D-0189 (WEB) y D-0192 (WEB): la etapa cero completa y sesiones sin pérdida). La versión formal para clientes está en el documento «Metodología ALOIO» (Claude Docs). El kit para aplicarlo en cada repositorio está en `estudio/metodo-aloio/`.

**Principio:** la IA propone y las pruebas comprueban; las decisiones las toma Gregory (y el cliente, en lo suyo). Nada se construye sobre una suposición que no esté escrita y aprobada.

## 1. El ciclo: nueve fases
| Fase | Qué se hace | Dónde | Entregable |
| --- | --- | --- | --- |
| 0. Descubrimiento | Investigar sector, proceso y casos parecidos (con Gemini Deep Research cuando falte información de afuera: la IA lo propone y da el prompt, D-0182); revisar materiales; probar en pequeño | Etapa cero (Claude en la web o en VS Code, D-0182) | Informe de hallazgos con fuentes y preguntas abiertas |
| 1. Reglas del proyecto | Límites, marca, seguridad, datos | Etapa cero | `CLAUDE.md` del proyecto |
| 2. Especificación | Funciones, pantallas, flujos, integraciones y lo que queda fuera | Etapa cero | Especificación en lenguaje claro |
| 3. Decisiones | Puntos abiertos con opciones, pros, contras y recomendación | Etapa cero | `DECISIONES.md` |
| 4. Diseño visual | Mostrar dibujado antes de construir | Etapa cero | Maquetas aprobadas |
| 5. Plan por fases | Fases con su «Terminado significa» | Etapa cero | `docs/PLAN.md` |
| 6. Construcción con pruebas | Fase por fase, pruebas automáticas y contra servicios reales | Claude Code en VS Code | Avances usables |
| 7. Revisión independiente | Revisión separada de quien construyó: calidad, seguridad, coincidencia con la especificación | VS Code | Informe en español llano |
| 8. Entrega y memoria | Despliegue confirmado, bitácora e historia completas, mapa de capacidades | VS Code | Sistema, manuales y una fila nueva en `estudio/capacidades.md` |

**Etapa cero (D-0037):** planear y diseñar todo antes de construir (fases 0 a 5) y preparar el repositorio inicial. Se puede hacer en Claude de la web o en VS Code, sin límite (D-0182). El repositorio nace al terminarla con todo lo que Claude Code necesita para empezar. Los cambios durante la construcción son normales y se registran en `DECISIONES.md`.

### La etapa cero completa: 12 piezas y 6 puertas (D-0183, D-0189 (WEB))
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
| 2. Especificación | **P10. La IA del producto** (solo si lleva IA) | Para qué se usa y para qué no, sus herramientas y permisos, qué acciones esperan aprobación de una persona, cómo se defiende de órdenes escondidas y las **pruebas de calidad: regla de ALOIO, al menos 20 casos antes de abrir el producto a usuarios reales** (D-0189 (WEB)), sacados de fallos reales y de las pruebas a mano, y uno más con cada error nuevo. Se dice siempre como regla de ALOIO: Anthropic recomienda empezar con 20 a 50, pero no exige un mínimo | Especificación y carpeta `evals/` |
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

**Plantillas del kit (v6):** `plantillas/especificacion.md` (P01 a P10), `plantillas/etapa-cero-cierre.md` (las 6 puertas) y `plantillas/PLAN.md` con «archivos que toca», «comandos que la comprueban» y «cómo se deshace». Los dos ganchos de P11 llegan al kit cuando tengan sus pruebas (ANBU 4) y la revisión de ANBU 9. **Pendiente, sin apuro:** si el diagnóstico de 50 USD entrega P01, P02 y P04 (D-0189 (WEB), punto 4).

## 2. Estructura de cada repositorio
```
CLAUDE.md                     reglas del proyecto + sección «Método ALOIO»
docs/
  PLAN.md                     fases con «Terminado significa»
  planes/                     plan detallado de cada fase, con fecha
  bitacora/
    ESTADO.md                 dónde estamos (lo lee Ego)
    DECISIONES.md             D-0001… contexto, decisión, alternativas, consecuencias
    ERRORES.md                qué falló, causa raíz y lección
    historia.md               cómo se construyó, fase por fase
    sesiones/                 un diario por sesión (AAAA-MM-DD-HHMM.md)
  metodo-aloio/               copia del kit y versión aplicada
.claude/
  commands/iniciar-sesion.md
  commands/cerrar-sesion.md
  settings.json               gancho de arranque automático
scripts/session-start.sh
```
Si el proyecto ya tenía su plan o su especificación con otro nombre (por ejemplo `PROYECTO.md` de ADJUDICADO), se conserva y `PLAN.md` y `ESTADO.md` dicen dónde está.

## 3. El plan
- Cada fase tiene un **«Terminado significa»** que se puede comprobar (por ejemplo: «el video sale idéntico al aprobado», «10 días seguidos sin errores»).
- No se abre una fase sin cerrar la anterior, salvo autorización de Gregory.
- Una tarea solo se marca `[x]` cuando su prueba pasó. Así ningún agente marca avance que no existe.
- En proyectos de cliente, las fases se agrupan por cobro (primer 50 % y segundo 50 %).
- Cada fase grande tiene su plan detallado en `docs/planes/AAAA-MM-DD-fase-N.md`.

## 4. La sesión de trabajo
- **Arranque automático:** al abrir Claude Code se cargan solos `ESTADO.md`, la última sesión, los errores abiertos y los cambios sin guardar.
- **`/iniciar-sesion`:** comprueba que no quedó nada sin cerrar, corre las pruebas rápidas, revisa las lecciones activas, propone el objetivo y espera el «sí» de Gregory. Al proponerlo, mira qué agente hace cada tarea (fichas y `estudio/fichas/estado-de-construccion.md`); si está «en papel», el primer paso es construirlo con la receta fija, sin decisión nueva (D-0136 (WEB)).
- **Durante:** cada error resuelto va a `ERRORES.md` en el momento, con su causa; cada decisión, a `DECISIONES.md`.
- **`/cerrar-sesion`:** verifica (pruebas, revisión de código), actualiza la bitácora, escribe el diario, reescribe `ESTADO.md`, guarda y sube a GitHub y da un resumen de 3 a 5 líneas.
- Si una sesión se cortó sin cierre, la siguiente lo detecta y lo reconstruye antes de seguir.
- **Rama de trabajo por sesión (D-0159):** con el objetivo confirmado se crea `trabajo/AAAA-MM-DD-HHMM` desde `main` y se trabaja ahí. Al cerrar, si las pruebas pasan, se une a `main`, se prueba otra vez en `main`, se sube y se borra la rama; si algo falla, `main` no se toca y la rama se sube aparte. Así `main`, que es lo que leen el cerebro y los demás, solo recibe trabajo probado.
- **«Trae lo nuevo de GitHub»:** el agente revisa si hay cambios sin subir (si los hay, pregunta), trae, y si llegó una versión nueva del método la aplica con el procedimiento de `estudio/metodo-aloio/README.md`.

## 5. Ego y el proyecto
- `ESTADO.md` sigue la plantilla común (fase, qué funciona, siguiente paso, bloqueos, decisiones pendientes, pruebas, gasto en IA y semáforo). Ego lo lee junto con el plan y los últimos cambios para armar los resúmenes (D-0036).
- **Semáforo (aprobado, D-0044):** verde = al menos una tarea comprobada en los últimos 5 días; amarillo = muchos cambios y ninguna tarea cerrada, o más de 72 horas esperando algo del cliente; rojo = más de 5 días quieto si es de cliente, o más de 14 si es propio.
- **Productos propios:** cada uno tiene su agente «Ego + proyecto» (Ego Adjudicado, Ego Pixel Fund), separado de Ego central. Las aprobaciones siempre son de Gregory (D-0035).

### El cerebro, en vivo (D-0079, 2026-10-29)
- **Proyecto → cerebro:** `scripts/cerebro.sh avisar` copia el estado del proyecto (ESTADO, plan, decisiones, errores, historia, última sesión y `vivo.md` con rama, último cambio y ramas sin unir) a la rama `estado-vivo` del cerebro, en `proyectos/<proyecto>/`. Lo hace solo Git **antes de cada subida a GitHub** (gancho `pre-push`, que el arranque instala) y otra vez al cerrar sesión. Usa las credenciales de Git de la PC; no hay llaves nuevas.
- **Cerebro → proyecto:** al iniciar cada sesión, `scripts/cerebro.sh leer` trae el cerebro al día en `~/.aloio/cerebro` y muestra los próximos pasos de la empresa, las últimas decisiones y todos los proyectos en vivo. Para todo lo que toque a la empresa, el agente del proyecto consulta el cerebro antes de decidir.
- **Lo que el proyecto quiere que sepa la empresa** va en la sección `## Para el cerebro` de su `ESTADO.md`; al iniciar sesión en el cerebro aparece y se incorpora.
- **Regla:** al terminar cada tarea, guardar y subir. Lo que no se sube, el cerebro no lo ve.
- Antes de subir, se bloquea cualquier archivo que parezca tener una clave o una dirección de servidor.

## 6. Archivo de construcción (D-0039)
1. Diario de cada sesión en el repositorio.
2. `docs/bitacora/historia.md`: cómo se construyó, fase por fase, con las decisiones y los errores que marcaron el camino. Se reconstruye una vez desde las conversaciones guardadas en la PC y el historial de cambios, y luego se alimenta en cada cierre de fase.
3. Copia completa de las conversaciones en el repositorio privado `aloio-historial`, con claves y contraseñas borradas antes de subir. Nunca dentro de los proyectos. Las del cerebro (sesiones en la nube) salen de la exportación de datos de claude.ai y se limpian con `scripts/historial-cerebro.py` (D-0080).

## 7. Reglas que no se negocian
1. Siempre en español con Gregory.
2. Nada sale en nombre de Gregory sin su aprobación (D-0018).
3. Fallos conocidos antes de instalar cualquier cosa, explicados en llano.
4. No dejar a la vista qué tecnología ni versión usa el sistema.
5. Cero secretos y cero direcciones de servidores en el código.
6. Confirmación antes de desplegar, borrar o tocar producción.
7. Las pruebas no se desactivan.
8. Documentación al día en el mismo cambio.
9. Marca y datos del cliente respetados.

## 8. Kit base de herramientas
Superpowers, Context Mode, security-audit, comandos de sesión y arranque automático. Según el proyecto: kit de interfaces (Impeccable, UI UX Pro Max, taste-skill) o de video (hypit, hyperframes y las skills de Reels Studio). GSD: **se quita** (D-0045). El ecosistema de trabajo que Gregory usa en Claude se incorporará al kit cuando lo muestre.
