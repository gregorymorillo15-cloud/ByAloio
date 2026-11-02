# Asignación por agente · actualización general del 2026-10-31 (D-0122 (WEB))

Qué skill nueva recibe cada agente y qué mejora en lo que ya tenía diseñado. **Para aplicar en VS Code** sobre las fichas de `gedo-mazo/agentes/empresa/aprobado-2026-10-30/` (desde la nube no se editan, para no chocar con el trabajo de la PC).

## Las 12 skills nuevas (borradores)

| Skill | Viene de | Decisión |
| --- | --- | --- |
| `estudio-y-metodo:memoria-de-agente` | OpenMausBot, Claude-Mem | D-0149 (WEB) p3, D-0150 (WEB) i3 |
| `estudio-y-metodo:busqueda-en-tres-pasos` | Claude-Mem | D-0150 (WEB) i1 |
| `seguridad-y-auditoria:datos-privados` | Claude-Mem, OpenBot | D-0150 (WEB) i2, D-0116 (WEB) p7 |
| `seguridad-y-auditoria:sobre-de-contenido-externo` | OpenBot, OpenMausBot | D-0116 (WEB) p6, D-0149 (WEB) p7 |
| `ego:incidentes-y-escalamientos` | OpenMausBot | D-0149 (WEB) p1 |
| `seguridad-y-auditoria:vigilante-sin-ia` | OpenMausBot | D-0149 (WEB) p2 |
| `seguridad-y-auditoria:puerta-unica-de-acciones` | OpenBot, OpenMausBot | D-0116 (WEB) p1-5, 9, 11; D-0149 (WEB) p5 |
| `ego:tareas-programadas-con-limites` | OpenBot | D-0116 (WEB) p8 |
| `estudio-y-metodo:reporte-sin-adivinar` | OpenBot | D-0116 (WEB) p13, D-0122 (WEB) |
| `estudio-y-metodo:equipo-desde-archivo` | OpenMausBot | D-0149 (WEB) p4 y p6 |
| `construccion:caja-con-terminal` | OpenBot | D-0117 (WEB) |
| `estudio-y-metodo:lectura-web-ligera` | Lightpanda | D-0121 (WEB) |
| `estudio-y-metodo:radar-de-ideas` | Propia | D-0125 (WEB): dueño Kite; también Neji y todo agente que lea algo de afuera; Komugi cuida `estudio/ideas/`; Ego avisa |
| `estudio-y-metodo:ciclo-de-aprendizaje` | Propia (une piezas ya aprobadas) | D-0124 (WEB): dueño Netero; ayudan Komugi, Tengen, Gojo y Kite; Jiraiya y Sai usan los ciclos cerrados como evidencia de venta |

## Para todos los agentes
`memoria-de-agente`, `datos-privados` y `sobre-de-contenido-externo`, y saber levantar la bandera propia de `incidentes-y-escalamientos`. **Mejora:** memoria que se puede leer y corregir, nada privado guardado y ninguna instrucción escondida obedecida.

Abajo va solo lo que cada uno suma **además** de eso.

## Ego
| Suma | Qué mejora |
| --- | --- |
| `busqueda-en-tres-pasos` | Responde por Telegram buscando en meses de conversaciones sin cargarlas; protege el tope de 50 USD |
| `incidentes-y-escalamientos` | Recibe lo que los jefes no pueden resolver y te lo dice en una o dos frases |
| `puerta-unica-de-acciones` | Ve, encarga, espera e interrumpe; nunca aprueba por ti, borra ni toca claves |
| `tareas-programadas-con-limites` | Su resumen diario y el lote de las 6:30 no pueden dispararse ni gastar sin control |
| `equipo-desde-archivo` | Sabe exactamente qué puede hacer cada agente leyendo su ficha |

## Jefes (Kakashi, Jiraiya, Shikamaru, Nanami, Kurapika, Netero, Gojo, Ging)
| Suma | Qué mejora |
| --- | --- |
| `incidentes-y-escalamientos` | Nada se queda trabado en silencio: reintentan, corrigen o suben a Ego |
| `reporte-sin-adivinar` | Sus revisiones (D-0034) en cuatro categorías, con fuente y sin suponer |
| `busqueda-en-tres-pasos` | Ven rápido si un error o un problema ya pasó antes |

Además: **Gojo** lee los informes de `vigilante-sin-ia` y el registro de `puerta-unica-de-acciones` y filtra las alertas por tipo (`memoria-de-agente`). **Kurapika** filtra los recuerdos tipo `riesgo-legal`. **Netero** suma `equipo-desde-archivo` (puerta de Gedo Mazo), cuenta los `error-arreglado` por área para su informe mensual y usa `caja-con-terminal` para SkillSpector. **Kakashi** suma `equipo-desde-archivo` (los 15 ANBU a `.claude/agents/`) y exige la puerta única en todo lo que se construye. **Ging** usa `reporte-sin-adivinar` para las especificaciones de Desmonte.

## Comercial y marca
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| Hinata (Recepción) | `busqueda-en-tres-pasos` | Reconoce a un prospecto que vuelve y lo que ya preguntó |
| Nobara (Ventas) | `lectura-web-ligera` | Llega al primer contacto conociendo el negocio del prospecto |
| Neji (Investigador de mercado) | `lectura-web-ligera`, `reporte-sin-adivinar` | Revisa decenas de negocios sin ahogar el servidor; dice lo que no encontró |
| Sai (Contenido) | — (solo lo de todos) | |
| Jiraiya | `lectura-web-ligera` | Ve cómo se presenta la competencia (solo páginas públicas) |

## Clientes y entrega
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| Sakura (Diagnóstico) | `lectura-web-ligera`, `reporte-sin-adivinar`, `busqueda-en-tres-pasos` | Hallazgo medible de la página del cliente; el informe nombra lo que falta y nunca inventa una cifra; recuerda diagnósticos parecidos |
| Killua (Propuestas) | `busqueda-en-tres-pasos` | Reusa propuestas anteriores de casos parecidos |
| Gon (Seguimiento de entrega) | `busqueda-en-tres-pasos` | Historial de cada cliente al momento: qué se acordó y qué se entregó |
| Shoko (Soporte) | `busqueda-en-tres-pasos`, `reporte-sin-adivinar` | Sabe si el fallo ya pasó; el informe a Construcción no supone causas |

## Finanzas
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| Mei Mei (Contador) | `reporte-sin-adivinar` | Una factura borrosa sale como «ilegible», no con un monto inventado |
| Ijichi (Impuestos) | `reporte-sin-adivinar`, `lectura-web-ligera`, `tareas-programadas-con-limites` | Vigila la DGII cada semana sin IA; nunca usa un plazo «de memoria» |
| Nanami | (ver jefes) | |

## Legal y registro
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| Beans (Formalización) | `reporte-sin-adivinar`, `lectura-web-ligera`, `tareas-programadas-con-limites` | Vigila la ONAPI y la Cámara de Comercio sin IA |
| Cheadle (Contratos) | `reporte-sin-adivinar` | Revisa contratos contra la plantilla en cuatro categorías; lo que el contrato no dice, lo dice así |

## Estudio y método
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| Kite (I+D) | `lectura-web-ligera`, `tareas-programadas-con-limites`, `reporte-sin-adivinar` | Vigilancias más baratas: solo lo que cambió va a la IA |
| Komugi (Memoria del cerebro) | `busqueda-en-tres-pasos`, `equipo-desde-archivo`; cuida `memoria-de-agente` de todos | Pasos fijos y medibles para responder desde el cerebro; limpieza semanal de memorias |

## Seguridad y auditoría
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| Maki (Auditor) | `caja-con-terminal`, `lectura-web-ligera`, `reporte-sin-adivinar`, `puerta-unica-de-acciones` (auditarla) | Ejecuta lo que audita en caja aislada y recorre sitios completos |
| Tengen (Guardia) | `vigilante-sin-ia`, `tareas-programadas-con-limites`; `caja-con-terminal` si hace falta | Vigilancia que no gasta IA y sigue cuando Ego cae; comprueba que nada envíe datos a terceros |

## Desmonte
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| Dwun (Desmontador) | `caja-con-terminal` | Corre el programa estudiado sin riesgo para el servidor |
| Razor (Comparador) | `caja-con-terminal`, `reporte-sin-adivinar` | Comparaciones en cuatro categorías: hace lo mismo, más, menos o no se pudo probar |

## Construcción (ANBU)
| Agente | Suma | Qué mejora |
| --- | --- | --- |
| ANBU 2 (Arquitecto) | `puerta-unica-de-acciones`, `caja-con-terminal` | Diseña la central con la puerta y las cajas desde el principio |
| ANBU 9 (Revisor de seguridad) | `puerta-unica-de-acciones`, `sobre-de-contenido-externo` | Revisa que ningún cambio salte la puerta ni el sobre |
| ANBU 14 (SEO) | `lectura-web-ligera` | Revisa títulos y datos estructurados de lo que construimos |
| ANBU 13 (Probador web) | — | Sigue con Chromium para pruebas visuales; Lightpanda no sirve para eso |

Los demás ANBU reciben solo lo de todos.
