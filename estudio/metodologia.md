# Método ALOIO

Versión de trabajo diario (v1, 2026-10-27, D-0038; v2, 2026-10-30, D-0120: línea de agentes en el diario; v3, 2026-11-02, D-0152: qué agentes hacen falta al iniciar, `AGENTS.md` y `GEMINI.md`, y mapa de cumplimiento ISO). La versión formal para clientes está en el documento «Metodología ALOIO» (Claude Docs). El kit para aplicarlo en cada repositorio está en `estudio/metodo-aloio/`.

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
