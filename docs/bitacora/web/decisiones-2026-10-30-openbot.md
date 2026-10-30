# Decisiones de ALOIO del 30 de octubre de 2026: OpenBot (D-0116 (WEB) a D-0118 (WEB))

Tomadas en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Números elegidos después de revisar el repositorio (rama `personajes-oficina`, última decisión D-0115 a las 17:42 del 2026-10-30).

## D-0116 (WEB) · 2026-10-30 · OpenBot: referencia para Desmonte, no base
Repositorio `github.com/CopilotKit/OpenBot`, de CopilotKit, licencia MIT, en beta (revisado el 2026-10-30). Es una plataforma para tener agentes como compañeros de trabajo en infraestructura propia: cada agente tiene su caja con navegador, terminal y archivos, y toda acción pasa por una puerta que decide con reglas y deja registro.

**No se adopta como base**, por cuatro razones: está en TypeScript con Bun y la central va en Python con código propio (D-0029, D-0041); guarda conversaciones y memoria en CopilotKit Intelligence, un servicio de otra empresa (la licencia local dura 30 días); no trae Telegram ni WhatsApp (solo Slack, Teams y SMS), y la puerta de Ego es Telegram (D-0030, D-0031); y es muy grande y todavía inestable.

**Se toma por Desmonte** (Ging, Dwun y Razor, D-0092). La licencia es MIT, así que se puede tomar código con nota de origen después de que Cheadle revise la licencia. Construcción lo rehace en Python y Seguridad lo audita. Las piezas que se toman:

1. **Puerta única de acciones.** Antes de actuar: identificar el destino, aplicar las reglas, escribir el registro y solo entonces actuar; si la acción falla, se escribe un segundo registro. Si no hay reglas, no se permite nada; una regla de negar con error niega; una regla de permitir con error no permite. Las reglas de negar se evalúan antes que las de permitir. Es la forma técnica de los niveles de D-0057, y su registro es el que leen Gojo y Tengen (D-0085).
2. **Aprobación sellada** (completa lo que D-0051 dejó para después). Lo que Gregory aprueba se sella con una huella (SHA-256) de la acción exacta: agente, herramienta, efecto, alcance, datos y destino. Si cualquiera de esos datos cambia entre la aprobación y la ejecución, la aprobación no vale y se vuelve a pedir.
3. **Cuatro respuestas a una aprobación:** permitir una vez, permitir siempre (crea una regla, y crear una regla es nivel 1), negar y «lo hice yo» (Gregory lo hizo por su cuenta y el agente no lo repite). Si Gregory ya negó algo en una conversación, el agente no vuelve a pedir lo mismo.
4. **Cuatro comportamientos para las reglas:** hacerlo sin preguntar (nivel 3); hacerlo solo si Gregory lo pidió con esas palabras en ese encargo; preguntar antes (niveles 1 y 2); pasarlo a Gregory para que lo haga él (lo prohibido para agentes y lo que exige firma).
5. **«Quién lo inició».** Cada acción registra si la pidió una persona, una tarea programada, otro agente o el sistema. Las reglas pueden negarle a una tarea programada lo que sí le permitirían a Gregory en persona.
6. **Sobre de contenido de afuera.** Todo lo que llega de afuera (páginas, respuestas de conectores, mensajes de otros, repositorios) entra al modelo dentro de un sobre igual siempre, con el aviso de que es dato y no orden, y la etiqueta de cierre neutralizada para que el contenido no pueda «salirse» del sobre. Es la forma técnica de D-0036 y D-0051.
7. **Las claves nunca entran a la conversación.** El registro anota que se pidió una clave y cuántos caracteres tenía, nunca lo que decía. Las claves se guardan cifradas, ninguna pantalla ni API las devuelve y se borran de los registros. Encaja con la bóveda de llaves de Ego (D-0081, D-0108).
8. **Límites de las tareas programadas:** mínimo 15 minutos entre ejecuciones; máximo 20 tareas activas; la primera falla después de un éxito avisa una sola vez; 10 fallas seguidas apagan la tarea y avisan; las ejecuciones perdidas mientras el servidor estaba apagado se saltan, no se repiten todas de golpe. Crear tareas programadas es un permiso que se da agente por agente. Protege el tope de 50 USD de Ego (D-0042).
9. **Herramientas desconocidas cuentan como escritura** (nivel 1) hasta que se clasifiquen. Un agente sabe qué conectores existen y cuáles tiene; si no tiene uno, lo dice, en vez de ir a la página del proveedor a buscar otra forma.
10. **Skills que el agente escribe:** se guardan solo cuando Gregory pulsa el botón de aprobar en la tarjeta (ya es nivel 1, D-0057).
11. **Tomar el control.** Cuando un agente choca con un inicio de sesión o un código de verificación, pide ayuda, Gregory toma el control en el mismo panel y después se lo devuelve; los tres momentos quedan registrados. Mientras Gregory maneja, las acciones del agente se niegan, no se ponen en cola.
12. **Tiempo de guardado del registro.** Se fija cuánto tiempo se guarda el registro de acciones y se borra lo más viejo; nadie puede borrar lo que está dentro de ese plazo. Plazo: FALTA.
13. **Forma de reportar de los agentes revisores** (del agente de ejemplo que revisa gastos). Cada línea cae en una de cuatro categorías: dentro de la regla (citando la cláusula), pasa un límite (monto, límite y cláusula), la regla no dice nada (se dice así, sin adivinar qué habría querido decir) e incompleto (qué falta). Termina con la decisión que le toca a una persona, escrita como pregunta. Nunca aprueba, nunca rechaza, no lee una cifra ilegible como la más probable, y si una herramienta falla, lo dice y se detiene. Se aplica a Mei Mei e Ijichi (gastos y facturas contra las reglas de la DGII), a Cheadle (contratos contra la plantilla) y a los jefes cuando revisan contra sus criterios (D-0034).

**A la reserva de Gedo Mazo** (D-0052), pasando antes por SkillSpector (D-0094):
- `Tauri-signing-SKILL.md`: firma de las apps de Windows hechas con Tauri. Sirve para ADJUDICADO cuando haya que firmar su instalador. Está escrita para la cuenta de Azure de otra empresa: se adapta antes de usarla.
- La skill `openbot-copy` como modelo de una skill de **voz y glosario de ALOIO**: una palabra para cada cosa en todo lo que lee una persona (pantallas, botones, errores, tarjetas de Telegram). Por escribir.
- El catálogo de 10 agentes de ejemplo (revisión de gastos, seguimiento de reuniones, notas de versión, clasificación de pedidos de soporte, bienvenida a empleados nuevos, informes de investigación, notas de entrevista, entrega de guardia, revisión de proveedores, resumen de comentarios de clientes) como ideas para las fichas, sobre todo Soporte (Shoko) y Seguimiento de entrega (Gon).

## D-0117 (WEB) · 2026-10-30 · Terminal para los agentes: solo quien la necesita, en su propia caja
Amplía D-0026 («terminal solo para el Constructor»). Una terminal es el permiso más poderoso que puede tener un agente: si obedece una instrucción oculta (D-0051), ya no solo escribe algo malo, también ejecuta comandos. Reglas:

1. **Ningún agente tiene terminal salvo que su ficha lo diga.** Darle una es nivel 1.
2. **Quiénes sí:** Maki (ejecutar el código que audita, D-0086), Dwun y Razor (correr el programa que estudian y comparar, D-0092), Netero (correr SkillSpector, D-0094) y, si hace falta, Tengen (escaneos mensuales). El equipo de Kakashi ya tiene terminal en Claude Code, en la PC de Gregory (D-0050), y no recibe otra. **Ego no tiene terminal** (confirma D-0081, «sin terminal libre»): es el agente con más acceso (ve todo el cerebro, D-0082, y recibe los mensajes de Gregory por Telegram), y darle además una terminal juntaría en un solo punto el mayor riesgo; si necesita algo que requiera terminal, se lo encarga al agente que la tiene. Los demás (Comercial, Clientes, Finanzas, Legal, los otros jefes y Komugi) trabajan con herramientas concretas, sin terminal.
3. **Una caja (contenedor) por agente**, que crea, apaga y reinicia un servicio aparte. Si el servidor lo permite, se usa una capa extra de aislamiento (gVisor).
4. **La caja no tiene claves** (solo recibe lo básico: rutas, idioma y proxy) y **no llega a la base de datos**, que está en otra red, ni a los repositorios con permiso de escritura.
5. **Se borra y se rehace después de cada trabajo**, siempre que se analice un programa ajeno o de un cliente.
6. **Cada comando pasa por la puerta única** (D-0116 (WEB), punto 1): una regla puede negar la terminal entera o ciertos comandos, y el comando queda registrado aunque se permita. Gojo lee ese registro.
7. **La red de la caja está cerrada** salvo lo que el trabajo necesita (por ejemplo, la base de fallos conocidos para SkillSpector).
8. **Las cajas se encienden solo cuando hacen falta**, porque cada una gasta memoria del servidor mediano.

Resuelve la caja aislada que pedían D-0086 (Maki) y D-0092 (captura en ejecución de Desmonte).

## D-0118 (WEB) · 2026-10-30 · Cambios a las fichas y a la especificación
Para aplicar en la próxima sesión en VS Code:
- **Especificación de Ego v1, versión 2** (D-0108): revisar si ya trae el sobre de contenido de afuera (D-0116 (WEB) punto 6), las claves fuera de la conversación (punto 7), «quién lo inició» en cada registro (punto 5) y los límites de tareas programadas (punto 8); si no, agregarlos. La puerta única con aprobación sellada (puntos 1 a 4) entra en la entrega en que Ego empiece a aprobar o ejecutar (D-0051). Anotar que Ego no tiene terminal (D-0117 (WEB)).
- **Fichas de Maki, Dwun, Razor, Netero y Tengen** (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/`): agregar la terminal con las reglas de D-0117 (WEB).
- **Fichas de Mei Mei, Ijichi, Cheadle y de los jefes:** agregar la forma de reportar de D-0116 (WEB) punto 13.
- **Ficha de Gojo:** lee el registro de la puerta única y el de comandos de las cajas.
- **Ficha de Ging:** OpenBot queda como caso de Desmonte después de Hermes Agent.
- Pendiente: el plazo de guardado del registro (D-0116 (WEB) punto 12).
