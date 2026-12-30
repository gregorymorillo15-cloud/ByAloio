# Decisiones tomadas en la web (claude.ai)

Gregory también trabaja en el proyecto ALOIO de claude.ai, además de VS Code. Para que los números de decisión no choquen (pidió esta regla el 2026-10-30):

1. **Las decisiones de la web llevan «(WEB)»** después del número. Ejemplo: `D-0116 (WEB)`.
2. **Antes de numerar, la web revisa el repositorio** (`docs/bitacora/DECISIONES.md` en la rama de trabajo y esta carpeta) y toma el siguiente número libre.
2b. **La web guarda siempre en la rama del cerebro**: la que dice el archivo `RAMA-DEL-CEREBRO` de la rama `estado-vivo` (hoy `main`, desde el 2026-11-02, D-0154), nunca en una rama aparte (E-0020 (WEB)).
3. **La web no edita `DECISIONES.md`**: deja aquí un archivo nuevo por sesión (`decisiones-AAAA-MM-DD-tema.md`), para no chocar con el trabajo de la PC.
4. **VS Code, antes de numerar**, revisa también esta carpeta: un número usado aquí ya está ocupado.
5. **Al traer lo nuevo de GitHub**, el agente de VS Code copia estas decisiones a `DECISIONES.md` conservando «(WEB)» y su número, aplica la lista de cambios que traigan y marca el archivo como pasado en la tabla de abajo. Si el número ya se usó, toma el siguiente libre y lo anota en la tabla.

**Guía para aplicar todo junto:** `lo-que-cambia-en-el-plan.md` (2026-11-02) reúne las listas «Para aplicar en VS Code» de D-0116 (WEB) a D-0148 (WEB), ordenadas por destino (plan, especificación de Ego, fichas, otros documentos, otros proyectos) y con lo que espera una decisión de Gregory.

**Traídas a esta rama el 2026-11-02 (E-0020 (WEB)):** de D-0119 (WEB) en adelante se guardaron por error en la rama `ampliar-agentes` y no en la del cerebro. D-0119 (WEB) y D-0120 (WEB) repiten número con D-0119 y D-0120 de la PC: al pasarlas a `DECISIONES.md`, reciben el siguiente número libre y se anota el número viejo (regla de Gregory del 2026-11-02).

| Archivo | Decisiones | ¿Pasado a DECISIONES.md? |
| --- | --- | --- |
| `decisiones-2026-10-30-openbot.md` | D-0116 (WEB) a D-0118 (WEB) | Sí, el 2026-10-30 (VS Code). La decisión de la PC que también se había numerado D-0116 pasó a D-0119. |
| `decisiones-2026-10-30-openmausbot.md` | D-0119 (WEB) | Sí, el 2026-11-02 (VS Code), como D-0149 (WEB): D-0119 ya lo usaba la PC. |
| `decisiones-2026-10-30-claude-mem.md` | D-0120 (WEB) | Sí, el 2026-11-02 (VS Code), como D-0150 (WEB): D-0120 ya lo usaba la PC. |
| `decisiones-2026-10-30-lightpanda.md` | D-0121 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-actualizacion-general.md` (borradores en `gedo-mazo/borradores/web-2026-10-31/`) | D-0122 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-falsas-alarmas.md` | D-0123 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-ciclo-de-aprendizaje.md` | D-0124 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-ideas-a-futuro.md` (sección nueva en `estudio/ideas/`) | D-0125 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-ideas-deeptutor-para-ego.md` | D-0126 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-orkas.md` | D-0127 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-ziwei.md` (ficha nueva `proyectos/casbi.md`) | D-0128 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-ahorro-de-ia.md` (incluye revisar el código ya programado) | D-0129 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-mattpocock-skills.md` | D-0130 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-freqtrade.md` (pendiente de confirmar; incluye cambios para `egos-pixel-fund`) | D-0131 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-domvicio-y-openviking.md` (ficha nueva `estudio/ideas/domvicio.md`) | D-0132 (WEB) y D-0133 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-harness-engineering.md` (incluye comparación de ALOIO con las recomendaciones) | D-0134 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-cierre-de-revisiones.md` (cierra la etapa de revisiones) | D-0135 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-construir-agentes.md` (registro nuevo `estudio/fichas/estado-de-construccion.md` por crear en VS Code) | D-0136 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-agentes-al-iniciar-sesion.md` (ya creados el registro y los pasos 3b y 6b de `/iniciar-sesion`) | D-0137 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-anydoc.md` (incluye una prueba para `adjudicado`) | D-0138 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-deepseek-harness.md` (cierra el punto 4 de D-0134 (WEB)) | D-0139 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-10-31-multiagente-y-blog-anthropic.md` (tarea semanal del blog de Anthropic ya creada) | D-0140 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-11-01-agents-md.md` (archivos ya creados en el cerebro y en los cuatro proyectos) | D-0141 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-11-01-obscura.md` (D-0143 (WEB) deja el modo sigiloso siempre encendido) | D-0142 (WEB) y D-0143 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-11-01-agent-beacon.md` (idea nueva `estudio/ideas/auditoria-de-agentes-de-ia.md` y fila en `reserva-web.md`) | D-0144 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-11-01-iso.md` (mapa nuevo `estudio/cumplimiento-iso.md`, plantilla del método e idea de preparación ISO) | D-0145 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-11-02-graphify.md` (nota en `adjudicado`) | D-0146 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-11-02-politicas.md` (lista de políticas en `estudio/cumplimiento-iso.md`) | D-0147 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `decisiones-2026-11-02-soup.md` (idea nueva `estudio/ideas/modelos-propios.md`) | D-0148 (WEB) | Sí, el 2026-11-02 (VS Code). |
| `errores-2026-10-31.md` (para `ERRORES.md`) | E-0016 (WEB) a E-0019 (WEB) | Sí, el 2026-11-02 (VS Code): E-0016 a E-0018 (WEB) pasaron a E-0021 a E-0023 (WEB); E-0019 (WEB) conserva su número. |
| `errores-2026-11-02.md` (para `ERRORES.md`) | E-0020 (WEB) | Sí, el 2026-11-02 (VS Code); deja resuelta E-0018 de la PC. |
| `decisiones-2026-11-02-contexto.md` (barra de contexto y aviso al 50 %; scripts y configuración ya puestos) | D-0153 (WEB) | Sí, el 2026-11-02 (VS Code); el medidor entra en el método v3 (D-0152). |
| `decisiones-2026-11-02-historial-gemini.md` (tres ideas nuevas y Domvicio al día en `estudio/ideas/`; CERTV como trayectoria) | D-0167 (WEB) | Sí (2026-11-03) |
| `decisiones-2026-11-02-aloio-academy.md` (entregas de ALOIO Academy en `estudio/ideas/aloio-academy.md`) | D-0168 (WEB) | Sí (2026-11-03) |
| `errores-2026-11-02-medidor.md` (medidor de contexto corregido en `scripts/contexto.js` y en el kit) | E-0041 (WEB) | Sí (2026-11-03) |
| `decisiones-2026-11-02-umbral-350-mil.md` (aviso a los 350 mil tokens; cambia D-0153 (WEB); scripts, configuración y kit ya puestos) | D-0169 (WEB) | Sí (2026-11-03) |
| `decisiones-2026-11-02-examenes.md` (reglas nuevas en `estudio/fichas/examenes/REGLAS.md`; cambia el paso 3 de la receta de D-0136 (WEB)) | D-0170 (WEB) | Sí (2026-11-03) |
| `decisiones-2026-11-06-skills-blender.md` (blender-skills a la reserva; skills propias de Blender después de Ego v1) | D-0187 (WEB) | Sí (2026-11-13, VS Code); listas aplicadas en la sesión 2026-11-13 08:26 |
| `decisiones-2026-11-06-claude-code-setup.md` (plugin oficial, solo lectura: SkillSpector y una corrida en el cerebro) | D-0188 (WEB) | Sí (2026-11-13, VS Code); listas aplicadas en la sesión 2026-11-13 08:26 |
| `decisiones-2026-11-06-etapa-cero-aprobada.md` (12 piezas por fase, texto para `estudio/metodologia.md`, cambios del kit y regla de 20 casos de IA; completa D-0183) | D-0189 (WEB) | Sí (2026-11-13, VS Code); listas aplicadas en la sesión 2026-11-13 08:26 |
| `decisiones-2026-11-07-blender-y-threejs.md` (Blender fabrica, Three.js muestra la oficina en la página; aligerar es requisito antes de ir en vivo) | D-0190 (WEB) | Sí (2026-11-13, VS Code); listas aplicadas en la sesión 2026-11-13 08:26 |
| `decisiones-2026-11-07-logo-design-skill.md` (logo-design-skill de kaankiziltug: skill de logos con biblioteca de 1.432 logos de referencia; entra por Gedo Mazo y SkillSpector) | D-0191 (WEB) | Sí (2026-11-13, VS Code); listas aplicadas en la sesión 2026-11-13 08:26 |
| `decisiones-2026-11-07-sesiones-sin-perdida.md` (ESTADO corto moviendo sin borrar, con comprobación; cierre ligero al cambiar de tema; herramienta y contexto en el diario; Gemini en su rama `gemini/…`; kit v6) | D-0192 (WEB) | Sí (2026-11-13, VS Code); listas aplicadas en la sesión 2026-11-13 08:26 |
| `decisiones-2026-12-30-soup-proyecto-personal.md` (intención de Gregory: Soup como proyecto personal después de CS50 AI; sección nueva en `estudio/ideas/modelos-propios.md`) | D-0196 (WEB) | No, pendiente para VS Code |

Cierres de las sesiones web: `docs/bitacora/sesiones/2026-10-31-1050-web.md`, `docs/bitacora/sesiones/2026-10-31-1338-web.md`, `docs/bitacora/sesiones/2026-10-31-1625-web.md`, `docs/bitacora/sesiones/2026-10-31-2118-web.md` `docs/bitacora/sesiones/2026-11-02-web.md` y `docs/bitacora/sesiones/2026-11-07-web.md` (qué aplicar en VS Code y qué cambiar en `ESTADO.md`).

Las decisiones de la web anteriores a esta regla (D-0028 a D-0096) ya están en `DECISIONES.md` sin la marca.
