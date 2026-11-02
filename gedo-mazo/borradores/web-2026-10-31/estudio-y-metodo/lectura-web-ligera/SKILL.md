---
name: "estudio-y-metodo:lectura-web-ligera"
description: "Cómo leen páginas web los agentes con Lightpanda: texto ordenado, datos estructurados o un guion que se repite sin IA, respetando las reglas para robots y sin enviar datos a terceros. Usar para revisar la página de un cliente o prospecto, vigilar una página oficial o recorrer un sitio en una auditoría."
origen: "Skill propia de ALOIO sobre la herramienta Lightpanda (lightpanda-io/browser, revisado el 2026-10-30; D-0121 (WEB)). La herramienta se usa como programa aparte, sin modificarla; no se copió código."
licencia: "Propia de ALOIO STUDIOS. Lightpanda es AGPL-3.0: no se copia nada de su código (D-0092); su uso como programa aparte lo revisa Cheadle antes de instalar."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-lightpanda.md; README de lightpanda-io/browser; D-0082"
limites: "No es Chrome completo: algunas páginas pesadas o con protección contra robots fallan y sus capturas son solo texto; para pruebas visuales se usa Chromium. No entra a páginas con inicio de sesión de un cliente sin su permiso escrito. La skill oficial de Lightpanda (lightpanda-io/agent-skill) queda en reserva."
escaneo: "pendiente"
---

# Lectura web ligera

## Cómo se usa
- **Texto ordenado:** `fetch --obey-robots --dump markdown <página>` para leer sin el código de la página.
- **Datos estructurados:** `--dump structured_data` para ver título, descripción, imagen al compartir y datos para Google.
- **Varias páginas o pasos:** por su servidor MCP, cada agente con **su propia sesión** (página y cookies propias).
- **Guion repetible:** la IA aprende una vez la tarea y se guarda como guion; después corre **sin IA**.

## Siempre
1. `--obey-robots`: se respetan las reglas para robots de cada página.
2. Instalado con `LIGHTPANDA_DISABLE_TELEMETRY=true` y `LIGHTPANDA_DISABLE_CORE_DUMP=1`: no envía datos a terceros.
3. El **modo agente** (manda la página a una IA) está apagado; solo se usa para aprender un guion nuevo, con una IA que no entrene con los datos y nunca con datos de clientes sin permiso.
4. Lo leído entra en el sobre de contenido externo (`seguridad-y-auditoria:sobre-de-contenido-externo`).
5. Cada visita pasa por la puerta única y queda registrada.

## Usos por agente
| Agente | Para qué |
| --- | --- |
| Neji y Nobara | Revisar la página de un prospecto antes de contactarlo |
| Sakura | Hallazgo medible para el diagnóstico: cómo aparece el negocio en Google y redes |
| ANBU 14 (SEO) | Revisar título, descripción y datos estructurados de los sitios que construimos |
| Kite | Vigilar Hermes (lunes) y ECC (mensual) y pasar a la IA solo lo que cambió |
| Ijichi y Beans | Avisos de cambios en páginas de la DGII y la ONAPI, con guion sin IA |
| Maki | Recorrer el sitio completo de un cliente en una auditoría, con permiso |
| Jiraiya | Ver cómo se presenta la competencia (solo páginas públicas) |
