# Decisiones tomadas en la web (claude.ai)

Gregory también trabaja en el proyecto ALOIO de claude.ai, además de VS Code. Para que los números de decisión no choquen (pidió esta regla el 2026-10-30):

1. **Las decisiones de la web llevan «(WEB)»** después del número. Ejemplo: `D-0116 (WEB)`.
2. **Antes de numerar, la web revisa el repositorio** (`docs/bitacora/DECISIONES.md` en la rama de trabajo y esta carpeta) y toma el siguiente número libre.
3. **La web no edita `DECISIONES.md`**: deja aquí un archivo nuevo por sesión (`decisiones-AAAA-MM-DD-tema.md`), para no chocar con el trabajo de la PC.
4. **VS Code, antes de numerar**, revisa también esta carpeta: un número usado aquí ya está ocupado.
5. **Al traer lo nuevo de GitHub**, el agente de VS Code copia estas decisiones a `DECISIONES.md` conservando «(WEB)» y su número, aplica la lista de cambios que traigan y marca el archivo como pasado en la tabla de abajo. Si el número ya se usó, toma el siguiente libre y lo anota en la tabla.

**Guía para aplicar todo junto:** `lo-que-cambia-en-el-plan.md` (2026-11-02) reúne las listas «Para aplicar en VS Code» de D-0116 (WEB) a D-0147 (WEB), ordenadas por destino (plan, especificación de Ego, fichas, otros documentos, otros proyectos) y con lo que espera una decisión de Gregory.

| Archivo | Decisiones | ¿Pasado a DECISIONES.md? |
| --- | --- | --- |
| `decisiones-2026-10-30-openbot.md` | D-0116 (WEB) a D-0118 (WEB) | No |
| `decisiones-2026-10-30-openmausbot.md` (rama `ampliar-agentes`) | D-0119 (WEB) | No |
| `decisiones-2026-10-30-claude-mem.md` (rama `ampliar-agentes`) | D-0120 (WEB) | No |
| `decisiones-2026-10-30-lightpanda.md` (rama `ampliar-agentes`) | D-0121 (WEB) | No |
| `decisiones-2026-10-31-actualizacion-general.md` (rama `ampliar-agentes`; borradores en `gedo-mazo/borradores/web-2026-10-31/`) | D-0122 (WEB) | No |
| `decisiones-2026-10-31-falsas-alarmas.md` (rama `ampliar-agentes`) | D-0123 (WEB) | No |
| `decisiones-2026-10-31-ciclo-de-aprendizaje.md` (rama `ampliar-agentes`) | D-0124 (WEB) | No |
| `decisiones-2026-10-31-ideas-a-futuro.md` (rama `ampliar-agentes`; sección nueva en `estudio/ideas/`) | D-0125 (WEB) | No |
| `decisiones-2026-10-31-ideas-deeptutor-para-ego.md` (rama `ampliar-agentes`) | D-0126 (WEB) | No |
| `decisiones-2026-10-31-orkas.md` (rama `ampliar-agentes`) | D-0127 (WEB) | No |
| `decisiones-2026-10-31-ziwei.md` (rama `ampliar-agentes`; ficha nueva `proyectos/casbi.md`) | D-0128 (WEB) | No |
| `decisiones-2026-10-31-ahorro-de-ia.md` (rama `ampliar-agentes`; incluye revisar el código ya programado) | D-0129 (WEB) | No |
| `decisiones-2026-10-31-mattpocock-skills.md` (rama `ampliar-agentes`) | D-0130 (WEB) | No |
| `decisiones-2026-10-31-freqtrade.md` (rama `ampliar-agentes`; pendiente de confirmar; incluye cambios para `egos-pixel-fund`) | D-0131 (WEB) | No |
| `decisiones-2026-10-31-domvicio-y-openviking.md` (rama `ampliar-agentes`; ficha nueva `estudio/ideas/domvicio.md`) | D-0132 (WEB) y D-0133 (WEB) | No |
| `decisiones-2026-10-31-harness-engineering.md` (rama `ampliar-agentes`; incluye comparación de ALOIO con las recomendaciones) | D-0134 (WEB) | No |
| `decisiones-2026-10-31-cierre-de-revisiones.md` (rama `ampliar-agentes`; cierra la etapa de revisiones) | D-0135 (WEB) | No |
| `decisiones-2026-10-31-construir-agentes.md` (rama `ampliar-agentes`; registro nuevo `estudio/fichas/estado-de-construccion.md` por crear en VS Code) | D-0136 (WEB) | No |
| `decisiones-2026-10-31-agentes-al-iniciar-sesion.md` (rama `ampliar-agentes`; ya creados el registro y los pasos 3b y 6b de `/iniciar-sesion`) | D-0137 (WEB) | No |
| `decisiones-2026-10-31-anydoc.md` (rama `ampliar-agentes`; incluye una prueba para `adjudicado`) | D-0138 (WEB) | No |
| `decisiones-2026-10-31-deepseek-harness.md` (rama `ampliar-agentes`; cierra el punto 4 de D-0134 (WEB)) | D-0139 (WEB) | No |
| `decisiones-2026-10-31-multiagente-y-blog-anthropic.md` (rama `ampliar-agentes`; tarea semanal del blog de Anthropic ya creada) | D-0140 (WEB) | No |
| `decisiones-2026-11-01-agents-md.md` (rama `ampliar-agentes`; archivos ya creados en el cerebro y en los cuatro proyectos) | D-0141 (WEB) | No |
| `decisiones-2026-11-01-obscura.md` (rama `ampliar-agentes`; D-0143 (WEB) deja el modo sigiloso siempre encendido) | D-0142 (WEB) y D-0143 (WEB) | No |
| `decisiones-2026-11-01-agent-beacon.md` (rama `ampliar-agentes`; idea nueva `estudio/ideas/auditoria-de-agentes-de-ia.md` y fila en `reserva-web.md`) | D-0144 (WEB) | No |
| `decisiones-2026-11-01-iso.md` (rama `ampliar-agentes`; mapa nuevo `estudio/cumplimiento-iso.md`, plantilla del método e idea de preparación ISO) | D-0145 (WEB) | No |
| `decisiones-2026-11-02-graphify.md` (rama `ampliar-agentes`; nota en `adjudicado`) | D-0146 (WEB) | No |
| `decisiones-2026-11-02-politicas.md` (rama `ampliar-agentes`; lista de políticas en `estudio/cumplimiento-iso.md`) | D-0147 (WEB) | No |
| `decisiones-2026-11-02-soup.md` (rama `ampliar-agentes`; idea nueva `estudio/ideas/modelos-propios.md`) | D-0148 (WEB) | No |
| `errores-2026-10-31.md` (rama `ampliar-agentes`; para `ERRORES.md`) | E-0016 (WEB) a E-0019 (WEB) | No |

Cierres de las sesiones web: `docs/bitacora/sesiones/2026-10-31-1050-web.md`, `docs/bitacora/sesiones/2026-10-31-1338-web.md`, `docs/bitacora/sesiones/2026-10-31-1625-web.md` y `docs/bitacora/sesiones/2026-10-31-2118-web.md` (qué aplicar en VS Code y qué cambiar en `ESTADO.md`).

Las decisiones de la web anteriores a esta regla (D-0028 a D-0096) ya están en `DECISIONES.md` sin la marca.
