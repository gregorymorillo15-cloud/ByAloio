# Borradores de skills sacadas de los repositorios revisados en la web (D-0122 (WEB))

Escritos el 2026-10-31 desde la nube, a pedido de Gregory («quiero que todas esas nuevas habilidades que hemos sacado de estos repositorios pasen al Gedo Mazo y sean aplicadas a otros agentes»). **Todavía no entraron a Gedo Mazo:** falta la aduana completa de `CATALOGO.md` (escaneo con SkillSpector en la PC, lectura de hallazgos, segundo escaneo al 100 %, registro) y la aprobación de Gregory (nivel 1, D-0057). Al entrar, cada carpeta pasa a `gedo-mazo/skills/<departamento>/<skill>/`.

**Cómo están hechas:** son skills **propias de ALOIO**, escritas a partir de **ideas** de cuatro repositorios revisados el 2026-10-30. No se copió código de ninguno, así que no hace falta copiar sus licencias a `licencias/`; cada encabezado cita de dónde salió la idea. Si más adelante Desmonte copia código (D-0092), entonces sí se copia el aviso de licencia.

| Repositorio | Licencia | Qué se tomó | Decisión |
| --- | --- | --- | --- |
| `CopilotKit/OpenBot` | MIT | Puerta única, aprobación sellada, sobre, claves fuera, tareas con límites, forma de reportar, caja con terminal | D-0116 (WEB), D-0117 (WEB) |
| `milind-soni/OpenMausBot` | Apache 2.0 (nada de `enterprise/`) | Incidentes al jefe, vigilante sin IA, memoria en archivos, ficha como archivo, límites de Ego, marca «no de Gregory» | D-0119 (WEB) |
| `thedotmack/claude-mem` | Apache 2.0 (núcleo abierto) | Búsqueda en tres pasos, etiqueta de privado, recuerdos con número y tipo | D-0120 (WEB) |
| `lightpanda-io/browser` | AGPL-3.0 (solo se usa como programa aparte) | Lectura web ligera | D-0121 (WEB) |

## Las 12 skills
- `estudio-y-metodo/memoria-de-agente/`
- `estudio-y-metodo/busqueda-en-tres-pasos/`
- `estudio-y-metodo/reporte-sin-adivinar/`
- `estudio-y-metodo/equipo-desde-archivo/`
- `estudio-y-metodo/lectura-web-ligera/`
- `seguridad-y-auditoria/datos-privados/`
- `seguridad-y-auditoria/sobre-de-contenido-externo/`
- `seguridad-y-auditoria/vigilante-sin-ia/`
- `seguridad-y-auditoria/puerta-unica-de-acciones/`
- `ego/incidentes-y-escalamientos/`
- `ego/tareas-programadas-con-limites/`
- `construccion/caja-con-terminal/`
- `estudio-y-metodo/ciclo-de-aprendizaje/` (se sumó con D-0124 (WEB))
- `estudio-y-metodo/radar-de-ideas/` (se sumó con D-0125 (WEB): son 14)

`reporte-sin-adivinar` incluye las dos ideas nuevas de D-0122 (WEB).

**Qué recibe cada agente y qué mejora:** `asignacion-por-agente.md`.

**Lo que quedó fuera o en espera** (para copiar a `gedo-mazo/reserva.md`): `reserva-web.md`.
