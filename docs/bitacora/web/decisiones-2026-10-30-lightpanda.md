# Decisiones de ALOIO del 30 de octubre de 2026: Lightpanda (D-0121 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0120 (WEB), a las 22:09 del 2026-10-30). Rama `ampliar-agentes`.

## D-0121 (WEB) · 2026-10-30 · Lightpanda, navegador para los agentes, en el servidor y sin enviar datos a terceros
Repositorio `github.com/lightpanda-io/browser`, de Lightpanda, revisado el 2026-10-30. Navegador sin pantalla hecho desde cero para agentes (no es Chrome): abre páginas, ejecuta su JavaScript y entrega el contenido como texto ordenado (Markdown), PDF o datos estructurados (JSON-LD, OpenGraph, etiquetas meta). Se maneja con Playwright o Puppeteer, trae servidor MCP con sesiones aisladas (página y cookies propias por agente) y un modo agente que guarda lo aprendido como guion (PandaScript) que se repite sin IA. Según su prueba con 100 páginas: 123 MB de memoria contra 2 GB de Chrome, y 5 segundos contra 46.

**Gregory aprobó usarlo** como herramienta aparte, con estas condiciones:

1. **Licencia AGPL-3.0:** obliga a abrir lo que se construye con su código. Por la regla de Desmonte (D-0092), **no se copia nada de su código**; se usa como programa aparte, sin modificarlo, hablándole desde afuera (Playwright, Puppeteer o MCP). **Cheadle revisa la licencia antes de instalar** (Kurapika aprueba).
2. **Dónde vive: en el servidor**, dentro de Docker, con versión fija (no `latest`), abierto solo para el propio servidor (`127.0.0.1`). No hay versión para Windows (solo dentro de WSL, que pide administrador): **no va en la PC de CERTV**.
3. **Sin envío de datos a terceros desde la instalación (pedido de Gregory).** Lightpanda envía datos de uso por defecto. Se instala desde el primer arranque con:
   - `LIGHTPANDA_DISABLE_TELEMETRY=true` (apaga el envío de datos de uso a Lightpanda);
   - `LIGHTPANDA_DISABLE_CORE_DUMP=1` (si falla, no deja en disco una copia de la memoria con el contenido de las páginas que leía);
   - el **modo agente** queda apagado por defecto: manda el contenido de las páginas a un proveedor de IA. Se usa solo para aprender un guion nuevo, con una IA que no entrene con los datos (D-0082), y nunca con datos de clientes sin su permiso. Los guiones ya aprendidos corren sin IA.

   Ejemplo de arranque: `docker run -d --name lightpanda -e LIGHTPANDA_DISABLE_TELEMETRY=true -e LIGHTPANDA_DISABLE_CORE_DUMP=1 -p 127.0.0.1:9222:9222 lightpanda/browser:<versión fija>`.

   **Comprobación:** después de instalar, Tengen revisa que el contenedor no se conecte a los servidores de Lightpanda; la revisión se repite al actualizar la versión.
4. **Respeta las reglas para robots** de cada página (`--obey-robots`) siempre.
5. **Cada agente con su sesión aislada** (D-0117 (WEB)), y cada visita pasa por la puerta única y queda registrada (D-0116 (WEB)).
6. **No es Chrome completo:** algunas páginas pesadas o con protección contra robots fallan y sus capturas son solo de texto. Para pruebas visuales (ANBU 13) y las capturas del panel 3D de Pixel Fund se sigue usando Chromium.
7. Instalarlo es **nivel 1** (regla de oro): antes se revisan sus fallos conocidos.

**Dónde se usa y qué mejora:**

1. **Neji y Nobara:** revisar la página de un posible cliente (servicios, contacto) antes de contactarlo. **Mejora:** decenas de negocios en el servidor mediano sin ahogar a ADJUDICADO ni a Pixel Fund, respetando las reglas para robots.
2. **Sakura y ANBU 14 (SEO):** en el diagnóstico de 50 USD, ver en segundos si el negocio aparece bien en Google y en redes (título, descripción, imagen al compartir). **Mejora:** un hallazgo concreto y medible para el informe, sin gastar IA en la parte técnica.
3. **Kite:** vigilancia de Hermes cada lunes (D-0081) y de ECC cada mes (D-0074): baja la página como texto ordenado y solo lo que cambió va a la IA. **Mejora:** menos gasto.
4. **Ijichi y Beans:** avisos de cambios en páginas oficiales (DGII, ONAPI). La IA aprende una vez dónde mirar; después el guion revisa cada semana sin IA. **Mejora:** vigilancia constante sin gastar del tope de Ego (D-0042), como el vigilante sin IA de Tengen (D-0119 (WEB)).
5. **Maki:** recorrer el sitio completo de un cliente en una auditoría, siempre con permiso (como con Lee Bryan, D-0088). **Mejora:** auditorías más completas en menos tiempo.

**Dónde no entra:** ADJUDICADO lee la DGCP por su API (su cliente de 25 servicios), no navegando.

**Para aplicar en VS Code:**
- Fichas (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/`): agregar Lightpanda como herramienta a Neji, Nobara, Sakura, ANBU 14, Kite, Ijichi, Beans y Maki; a Tengen, la comprobación del punto 3; a Cheadle, la revisión de la licencia.
- `docs/PLAN.md`: la instalación va con la entrega en que Ego vaya al servidor (fase 6, D-0113), no antes.
- `gedo-mazo/reserva.md`: la skill oficial (`lightpanda-io/agent-skill`) queda en reserva, pendiente de SkillSpector (D-0094).
