# Decisiones de ALOIO del 30 de octubre de 2026: Claude-Mem (D-0120 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0119 (WEB), a las 22:02 del 2026-10-30). Rama `ampliar-agentes`.

## D-0120 (WEB) · 2026-10-30 · Claude-Mem: no se instala; tres ideas para la memoria de Ego
Repositorio `github.com/thedotmack/claude-mem`, de Alex Newman, versión 15.7.0, revisado el 2026-10-30. Complemento de memoria para Claude Code: vigila cada acción de la sesión, una IA aparte la resume en «observaciones» (SQLite y Chroma) y las inyecta al empezar la siguiente sesión. Licencia Apache 2.0 en la parte abierta; su nube, la sincronización de equipos y lo de empresa son cerrados y no están en el repositorio.

**No se instala**, por cuatro razones:
1. Duplica el método ALOIO (bitácora, `/iniciar-sesion`, `/cerrar-sesion`, `INDICE.md`, `estado-vivo`, `aloio-historial`). Ya se decidió no traer lo que duplica el método (D-0049) y GSD se quitó por lo mismo (D-0045).
2. Por defecto pide entrar a su nube (CMEM Pro, 30 días gratis) y su resumidor lee las sesiones: código, resultados de comandos y lo que se cuele (datos de clientes o claves).
3. Al terminar la prueba, el resumidor pasa a gastar de la suscripción de Claude de Gregory.
4. Envía datos de uso por defecto, instala otros programas (Bun y uv) y se mete en cada acción de Claude Code.

**Se toman tres ideas para Ego** (por Desmonte, D-0092, con nota de origen y aviso de licencia; nada de las partes cerradas). Las tres van en **Ego v1**, como parte de su memoria; los demás agentes las reciben al construirse, porque usan la misma memoria (D-0119 (WEB), punto 3).

1. **Búsqueda en tres pasos.** Para recordar, primero se pide una lista corta (un renglón y un número por recuerdo), después lo que pasaba alrededor de los que interesan y al final el detalle solo de los elegidos.
   - **Dónde:** Ego, en la búsqueda en conversaciones pasadas (D-0081; ejemplo: «¿qué le prometimos a Best Vacations sobre el filtro de WhatsApp?»); Komugi, en el cerebro (pasos fijos y medibles para lo que ya hace con `INDICE.md`, D-0083); Shoko y Gon, con el historial de cada cliente; los jefes, al revisar si un error ya se había corregido.
   - **Mejora:** gasta mucho menos IA (su autor dice que unas diez veces menos) y protege el tope de Ego (D-0042); responde más rápido; se equivoca menos porque no mezcla lo que no viene al caso.
2. **Etiqueta «privado».** Lo que Gregory o un cliente escriba entre marcas `<private>…</private>` se usa en el momento y **nunca se guarda en la memoria**.
   - **Dónde:** Ego (mensajes de Telegram); Nanami y Mei Mei (cuentas y montos); Sakura y Shikamaru (documentos de clientes en el diagnóstico de 50 USD); Hinata (datos sensibles que escriba un prospecto). Gojo y Tengen revisan que se cumpla.
   - **Mejora:** lo delicado no queda en la memoria, que es lo que más se lee y se copia; cumple «nunca guarda claves ni datos de clientes» (D-0047) con algo que Gregory controla, no solo con una instrucción; da confianza para delegar.
3. **Cada recuerdo con número y tipo.** Todo recuerdo lleva número y tipo (decisión, error arreglado, alerta de seguridad, pedido de cliente, aprendizaje de Gregory), para citarlo y filtrarlo.
   - **Dónde:** la araña del cerebro muestra qué recuerdos usó Ego, con su número (D-0067); Gojo y Kurapika filtran alertas de seguridad y riesgos legales de todos los agentes; Netero cuenta errores arreglados por área para su informe mensual (D-0074); Ego dice en el resumen diario de las 6:30 cuántas decisiones y alertas hubo, cada una con su número (D-0097); los jefes citan el recuerdo que contradice un trabajo al devolverlo (D-0034).
   - **Mejora:** se puede comprobar de dónde salió cada respuesta y corregir si se basó en algo viejo; los revisores leen solo lo de su tipo; los informes salen con cuentas reales, no estimadas (D-0073).

**Para aplicar en VS Code:**
- Especificación de Ego v1, versión 2 (D-0108): agregar las tres ideas en la memoria de Ego (junto con el punto 3 de D-0119 (WEB)).
- Fichas (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/`): Komugi, Shoko y Gon (idea 1); Nanami, Mei Mei, Sakura, Shikamaru y Hinata (idea 2); Gojo, Kurapika y Netero (idea 3); Tengen revisa que se cumpla la idea 2.
- Ficha de Ging: Claude-Mem queda como caso de Desmonte.
