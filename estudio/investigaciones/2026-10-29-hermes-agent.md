# Hermes Agent → Ego: qué se toma, qué hay que construir y cómo se vigila

Revisión del 2026-10-29 sobre el código de `github.com/NousResearch/hermes-agent` (licencia MIT, último cambio revisado: `088f657e`, 29-oct-2026). Se clonó solo para leer; no se instaló ni se ejecutó. Decisión: D-0081.

## La regla (Gregory, 2026-10-29)
Ego se construye; no se reemplaza por Hermes. Ego no debe tener **nada que envidiarle** a Hermes, pero sigue siendo **privado y controlado**. Toda capacidad de Hermes que Ego necesite y no esté prevista se agrega al plan, y se toma su código **lo más posible** (la licencia MIT lo permite: se copia con su aviso de licencia en `central/THIRD_PARTY_NOTICES.md`). Cada versión nueva de Hermes se estudia para traer lo nuevo, igual o mejorado.

## Cómo se copia sin traer sus fallos
- Hermes es enorme (más de un millón de líneas de Python). No se copia entero: se trae **pieza por pieza**, solo lo que Ego usa, adaptado a sus reglas (código propio en `central/`, Telegram, IA por API con tope de gasto, lo delicado siempre a Gregory).
- Cada pieza copiada se compara con la lista de fallos publicados de Hermes (16 en 2026 hasta junio, más los posteriores) y se trae **la versión corregida** o se corrige al copiarla. Los fallos conocidos tocan justo piezas que nos interesan: memoria, skills, sesiones, webhooks y credenciales.
- Se anota de qué archivo y de qué versión de Hermes salió cada pieza, para poder traer sus arreglos después.

## Lo que Hermes tiene y dónde entra en Ego

| Capacidad de Hermes | En el plan de Ego hoy | Qué se hace |
| --- | --- | --- |
| Hablar por Telegram | v1 | Se toma su manejo de Telegram (reconexión, mensajes largos, archivos). |
| **Notas de voz transcritas** | No estaba | **Nuevo en v1:** Gregory le manda audios a Ego por Telegram. |
| WhatsApp (API oficial), correo, otras vías | No estaba | v2: WhatsApp y correo; encaja con el plan de voz (D-0077). |
| Memoria curada por el agente, con repaso periódico, y modelo del usuario | v1 aprende de Gregory (D-0047) | Se toma su forma de guardar, repasar y limpiar lo aprendido, y el perfil de Gregory. |
| **Búsqueda en conversaciones pasadas** (rápida, con resumen) | No estaba | **Nuevo en v1:** Ego busca en sus conversaciones y en `aloio-historial`. |
| **Crea y mejora skills solo** tras tareas complejas (`/learn`, curador) | Gedo Mazo y Komugi, a mano | v2: Ego propone skills nuevas o mejoras; Netero las revisa; Gregory aprueba. |
| Tareas programadas en lenguaje natural, con entrega en Telegram | v1: resúmenes fijos | v2: Gregory crea recordatorios y tareas hablando («cada lunes revísame…»). |
| Subagentes en paralelo y tablero Kanban con orquestador, latidos y carriles | v2 y v3 (encargos y agentes de área) | Se toma el diseño del tablero para repartir encargos a los jefes y ver quién trabaja (alimenta la oficina 3D). |
| Aprobaciones con niveles y espera de la persona | v2 bandeja | Se toman sus aprobaciones y se ajustan a los niveles de D-0057. |
| Metas, bucles y «terminado con evidencia» | Método («Terminado significa») | v2: Ego no da algo por hecho sin prueba. |
| Varios modelos a la vez para respuestas importantes (Mixture-of-Agents) | No estaba | v3, opcional, con tope de gasto. |
| Proveedor de respaldo, rutas entre proveedores, varias llaves y presupuesto | v1: IA caída y tope de gasto | Se toma su respaldo automático y control de gasto. |
| Bóveda de llaves (no en archivos de texto) | Regla de seguridad | v1: las llaves de Ego viven en un gestor de secretos. |
| Defensa contra instrucciones escondidas (en memoria, skills y textos de afuera) | v1 (D-0051) | Se toma, con los arreglos de sus fallos. |
| Búsqueda web, lectura de páginas, de PDF y documentos, visión | v3 (Kite) | v2 para Ego: leer lo que Gregory le mande (PDF, fotos). |
| Voz de respuesta, modo voz y palabra de activación | Plan de voz (D-0077) | v3, junto con Hinata. |
| Panel web y aplicación de escritorio | v4 oficina y panel | Ideas para el panel; la oficina sigue siendo nuestra. |
| Perfiles (varios agentes con su propia memoria) | Ego Adjudicado y Ego Pixel Fund (D-0035) | v2: se toma su sistema de perfiles para tener los tres Ego con memorias separadas. |
| Servidor tipo API para que otras apps hablen con el agente | No estaba | v4: la oficina y el panel hablan con Ego por ahí. |
| Ganchos, plugins y conexiones MCP | No estaba | v2: Ego se conecta a herramientas por MCP con permiso por herramienta. |
| Puntos de restauración y deshacer | No estaba | v3, para agentes que cambian archivos. |
| Archivo de personalidad (`SOUL.md`) y archivos de contexto | Especialidades de Ego (pendiente) | v1: la personalidad de Ego (Sukuna) y sus reglas en un archivo propio. |
| Compresión de conversaciones largas | No estaba | v1: para que las charlas largas por Telegram no se vuelvan caras. |
| Mostrar caracteres escondidos en lo que se aprueba (Hermes v0.22.6) | No estaba | **Propuesta, por aprobar:** v1, antes de que Gregory apruebe algo desde Telegram se le muestra tal cual, sin caracteres invisibles ni relleno (`agent/redact.py`). Nota del 2026-11-03. Desde el 14-nov vive en `agent/redact_approval_display.py`. |
| Tapar llaves y contraseñas en todo lo que se muestra o se manda a la IA (Hermes v0.23.1) | Parcial (bóveda de llaves) | **Propuesta, por aprobar:** v1, Ego tapa llaves, contraseñas y archivos de credenciales en sus resúmenes, en Telegram y en lo que manda a la IA (`agent/redact_*.py`, v0.23.1 o posterior). Nota del 2026-11-16. |
| Resumir conservando lo «sin verificar» (Hermes v0.23.0) | No estaba | **Propuesta, por aprobar:** v1, al comprimir una conversación larga lo no comprobado sigue marcado como tal (`agent/context_compressor_prompt_rules.py`). Nota del 2026-11-16. |
| Resumir sola una charla inactiva antes de que venza el ahorro de la IA, y archivar lo que el resumen quita (Hermes v0.23.5) | Parcial (compresión en v1) | **Propuesta, por aprobar:** v1, Ego resume en segundo plano las charlas de Telegram que quedan quietas y guarda lo que quita con un señalador (`agent/prompt_cache_lifecycle/`, `agent/conversation_compression_archive.py`). Nota del 2026-12-01. |
| Freno cuando nadie está mirando (Hermes v1.0.0) | Parcial (niveles de D-0057 y bandeja en v2) | **Propuesta, por aprobar:** v2, en tareas programadas Ego se niega a lo delicado y lo deja en la bandeja para Gregory; el freno va en el código y además en llaves con permisos limitados (`approval/context.py`, `approval/gate.py`). Nota del 2026-12-15. |
| Permisos por herramienta («permitido / preguntar / prohibido», gana la regla más estricta) y modo «solo lo ya aprobado» (Hermes v1.1.0) | Parcial (niveles de D-0057, freno del 15-dic) | **Propuesta, por aprobar:** v2, los niveles de D-0057 quedan escritos herramienta por herramienta, y en tareas programadas Ego hace solo lo ya aprobado y le deja a Gregory la lista de lo saltado (`approval/tool_policy.py`, `approval/preapproved.py`, v1.1.3 o posterior). Nota del 2027-01-01. |

**Lo que no se trae, por la regla de «privado y controlado»:** terminal libre, manejar la computadora, navegador con tus sesiones y ejecutar código para Ego (lo hacen los agentes de Construcción con Claude Code, con sus propias reglas); las plataformas de mensajería que no usamos (chinas, Discord, Slack); y los extras de juego (mascotas, temas, Spotify).

## Cómo se vigila Hermes
- **Cada quince días (días 1 y 15 de cada mes; antes, cada lunes; cambio del 2026-11-03), una tarea programada** revisa los cambios de Hermes desde la última vez, sus versiones y sus fallos de seguridad nuevos, y deja una nota en `estudio/vigilancia/hermes/` con qué hay de nuevo y qué le conviene a Ego. Solo lee: no instala ni ejecuta nada.
- **Cada mes, Kite** (Investigador, Estudio y método) revisa esas notas, igual que con ECC (D-0074), y propone qué se suma al plan de Ego. Gregory aprueba.
- Última revisión: `088f657e` (29-oct-2026). Vigilancia al día: ver `estudio/vigilancia/hermes/ULTIMA-REVISION`.

## Qué cambia en el plan
- `docs/especificacion/ego-v1.md` gana: notas de voz, búsqueda en conversaciones pasadas, compresión de conversaciones, bóveda de llaves y archivo de personalidad. Se ajusta en la etapa cero, antes de programar (D-0048).
- `docs/PLAN.md`, hoja de ruta: las entregas v2 a v4 suman lo marcado arriba.
