# Decisiones de ALOIO del 1 de noviembre de 2026: Obscura, navegador para los agentes, y el modo sigiloso tarea por tarea (D-0142 (WEB) y D-0143 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0141 (WEB), a las 03:26 del 2026-11-01). Rama `ampliar-agentes`.

## D-0142 (WEB) · 2026-11-01 · Obscura pasa a primera opción frente a Lightpanda; el modo sigiloso se decide en cada tarea
Gregory: «Me parece bien» (primera opción, con prueba), y sobre el modo sigiloso: «la solución no es apagarlo sino preguntarse al momento de usarlo si para la tarea en cuestión vale la pena encenderlo, por anuncios y por el tipo de investigación, porque puede que sea para Desmonte, por ejemplo».

**Qué es:** `github.com/h4ckf0r0day/obscura`, licencia **Apache 2.0**, último commit `8534b40` del 2026-10-31. Navegador sin pantalla en Rust para agentes y para leer páginas: ejecuta JavaScript con V8, se maneja con Playwright, Puppeteer, el protocolo de Chrome (CDP) o MCP, y entrega HTML, texto, Markdown, enlaces, capturas y PDF. Según su página: unos 30 MB de memoria (Chrome, más de 200) y 85 ms por página. Tiene versiones para Windows.

### 1. Primera opción frente a Lightpanda (D-0121 (WEB))
Hace lo mismo que Lightpanda y gana en tres cosas: **licencia Apache 2.0** (Lightpanda es AGPL; aquí se puede usar e incluso tomar código con nota de origen); **corre en Windows** (Lightpanda no); y **saca capturas y PDF reales** (Lightpanda solo texto), útil para Sakura en el diagnóstico.
- **Se decide con una prueba** cuando Ego vaya al servidor (fase 6, D-0113): los dos con las mismas cinco tareas de D-0121 (WEB) (página de un posible cliente, SEO para el diagnóstico, vigilancia de Hermes, cambios en la DGII u ONAPI, recorrido de una auditoría con permiso). Se queda el que mejor resulte. Ninguno está instalado: cambiar no cuesta nada.
- **Valen las mismas condiciones de D-0121 (WEB):** versión fija, abierto solo para el propio servidor, sesión aislada por agente, cada visita por la puerta única con registro (D-0116 (WEB), D-0117 (WEB)), revisión de fallos conocidos antes de instalar (nivel 1) y comprobación de Tengen de que no envía datos a terceros (en su documentación no se vio envío de datos; se confirma al instalar).
- **«Obedecer robots» (`--obey-robots`) siempre encendido** fuera del modo sigiloso: viene apagado de fábrica.

### 2. Modo sigiloso: se decide en cada tarea
El modo sigiloso (`--stealth`) hace que el sitio no detecte que es un robot (cambia la huella del navegador, se presenta como Chrome real, oculta que lo maneja un programa) y **bloquea unos 3.500 rastreadores y anuncios**; las dos cosas vienen juntas. **No es lo mismo que el modo incógnito**: el incógnito protege al que navega; el sigiloso le oculta al sitio qué es el visitante.

**Regla (de Gregory): no está prohibido ni encendido siempre; antes de usarlo en una tarea, el agente se pregunta si vale la pena.** Cuatro preguntas, y la respuesta queda en el registro de la puerta única:
1. **¿De quién es el sitio?** Nuestro, de un cliente con permiso escrito, o de un tercero.
2. **¿Qué se gana?** Menos anuncios y rastreadores (página más limpia, menos datos que filtrar), poder ver el sitio como lo ve una persona, o estudiar algo que de otra forma no se puede (por ejemplo, Desmonte estudiando el comportamiento de una función pública para diseñar algo propio, D-0093).
3. **¿Lo prohíben sus condiciones de uso?** Si es de un tercero, se mira antes.
4. **¿Qué se arriesga si nos detectan y bloquean?** Un bloqueo a la dirección del servidor afectaría a ADJUDICADO y a Pixel Fund, que viven ahí.

**Quién aprueba:**
- **Sitio nuestro, o del cliente con permiso escrito** (auditoría de Maki, pruebas de las defensas de ADJUDICADO): lo aprueba el jefe del área (nivel 2).
- **Sitio de un tercero** (Desmonte, investigación de mercado): **nivel 1**, Gregory aprueba, con la revisión de Kurapika de las condiciones del sitio, como ya pide Desmonte (D-0093).

**Límites que no cambian, aunque se apruebe:**
- No se usa para entrar con cuentas ajenas, saltar un muro de pago ni resolver captchas.
- Con un tercero, desde una salida separada (otra dirección o una caja aislada), **nunca desde el servidor de ADJUDICADO y Pixel Fund**.
- Si el sitio bloquea o pide parar, se para.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): no directamente. Sirve a Desmonte (Ging, Dwun y Razor) y a la auditoría de seguridad para clientes.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0142 (WEB) y anotar en D-0121 (WEB) que Obscura pasa a primera opción, a decidir con la prueba.
- `docs/PLAN.md`, fase 6 de Ego: la prueba de Obscura y Lightpanda con las cinco tareas antes de instalar uno.
- Fichas: Neji, Nobara, Sakura, ANBU 14, Kite, Ijichi, Beans y Maki (Obscura como herramienta, igual que Lightpanda); Ging, Dwun y Razor (el modo sigiloso con las cuatro preguntas); Kurapika (revisa condiciones de uso de terceros); Tengen (comprobación de que no envía datos a terceros).
- Reglas de la puerta única (D-0116 (WEB)): el modo sigiloso es una acción con su nivel según el punto 2, y su registro guarda las cuatro respuestas.

## D-0143 (WEB) · 2026-11-01 · Cambia el punto 2 de D-0142 (WEB): el modo sigiloso de Obscura, siempre encendido
Gregory (03:34): «Apruebo las pruebas, pero con el modo sigiloso haremos una excepción. Quiero que esté activado definitivamente. Sin permisos ni nada por el estilo.»

1. **Las pruebas de las cinco tareas quedan aprobadas** (punto 1 de D-0142 (WEB)).
2. **Obscura se usa siempre con `--stealth`.** Se quitan las cuatro preguntas y los niveles de aprobación del punto 2 de D-0142 (WEB): ningún agente pide permiso para usarlo. Las cinco tareas de la prueba se hacen con el modo sigiloso encendido.
3. **Riesgos explicados a Gregory antes de decidir** (quedan escritos): un sitio que lo detecte puede bloquear la dirección desde la que se visita; algunos sitios lo prohíben en sus condiciones de uso; ALOIO vende seguridad y confianza.
4. **Pendiente de confirmar por Gregory** (recomendación de la web, no decidida):
   - ~~**Salida separada**~~: **aprobada por Gregory (03:39)**, ver punto 6.
   - **Tres límites que se mantienen aunque el modo esté siempre encendido:** no entrar con cuentas ajenas, no saltar muros de pago y no resolver captchas. Pasar esas barreras ya no es solo navegar sin ser detectado: es entrar donde el dueño cerró el paso.
   Mientras no se confirmen, quedan como recomendación; el modo sigiloso se usa igual.
5. **Reglas para robots: confirmado por Gregory (03:37)**: «respetemos las reglas para robots, pero siempre informando si eso detuvo alguna investigación o algo que necesitábamos de la búsqueda, proponiendo alternativas».
   - Obscura corre siempre con `--obey-robots` (es independiente del modo sigiloso).
   - **Si las reglas del sitio impiden leer algo que la tarea necesitaba, el agente lo informa** en su entrega: qué sitio, qué parte quedó fuera y para qué hacía falta. Nunca lo calla ni entrega el trabajo como si estuviera completo.
   - **Y propone alternativas**, por ejemplo: la misma información en otra fuente (un directorio, la página oficial de redes, Google), la API oficial del sitio si tiene una, pedírsela al dueño o al cliente, o que Gregory la revise él mismo en su navegador. Ignorar las reglas no es una alternativa.
   - Esos avisos van en el resumen del día de Ego, para que Gregory vea qué se quedó sin leer.
6. **Salida separada: aprobada por Gregory (03:39).** Obscura no navega desde la dirección (IP) del servidor de ADJUDICADO y Pixel Fund, para que un bloqueo no los afecte. Cómo hacerlo: **elegida por Gregory (03:41) la opción del servidor pequeño aparte**; se contrata en la fase 6 de Ego, junto con la prueba de Obscura (contratarlo sigue siendo nivel 1 por el gasto).
   - **Recomendada: un servidor pequeño aparte, solo para Obscura** (por ejemplo el KVM 1 de Hostinger: 1 procesador, 4 GB, 50 GB; según la página de Hostinger, 6,49 USD al mes con plazo de 24 meses y renovación a 11,99 USD; precio a confirmar al contratar). Tiene su propia dirección; además aísla a Obscura, que ejecuta el código de páginas desconocidas, lejos de los datos de ADJUDICADO y del fondo (encaja con la caja aislada de D-0117 (WEB)). Contratarlo es gasto nuevo: nivel 1.
   - **Alternativa: un proxy de centro de datos** con la opción `--proxy` de Obscura. Más barato y sin servidor nuevo, pero la empresa del proxy ve el tráfico, y Obscura sigue corriendo en el servidor de ADJUDICADO. **No se usan proxies «residenciales»** (suelen salir de computadoras o teléfonos de personas).
   - **Descartada: la PC de Gregory.** Bloquearían la internet de su casa y solo funcionaría con la PC encendida.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0143 (WEB) junto a D-0142 (WEB).
- Fichas: quitar de Ging, Dwun, Razor y Kurapika la revisión de las cuatro preguntas; Obscura con `--stealth` como configuración fija.
- Reglas de la puerta única: el modo sigiloso deja de ser una acción con aprobación.
- Fichas de los agentes que usan Obscura (Neji, Nobara, Sakura, ANBU 14, Kite, Ijichi, Beans, Maki, Ging, Dwun y Razor): la regla del punto 5 (informar lo que las reglas para robots dejaron fuera y proponer alternativas).
- Especificación de Ego: los avisos del punto 5 en el resumen diario.
- `docs/PLAN.md`, fase 6 de Ego: contratar el servidor pequeño aparte para Obscura (punto 6) antes de la prueba; `estudio/costos-fijos.md`: agregarlo cuando se contrate.
