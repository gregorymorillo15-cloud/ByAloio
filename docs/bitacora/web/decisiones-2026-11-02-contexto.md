# Decisiones de ALOIO del 2 de noviembre de 2026: aviso de contexto al 50 % (D-0153 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `personajes-oficina`; última de la PC D-0152, última de la web D-0150 (WEB), a las 09:29 del 2026-11-02).

## D-0153 (WEB) · 2026-11-02 · Cada sesión muestra cuánto contexto lleva y, desde el 50 %, el agente recomienda cerrarla
Gregory: «¿Es posible ver qué porcentaje de la ventana de contexto está ocupado en cada sesión? Me gustaría que parte de nuestro método sea que, una vez la ventana de contexto de cada sesión esté a un 50 %, el agente recomiende cerrar la sesión diciéndome qué porcentaje está lleno.» Tras la propuesta: «Sí, hazlo ahora y cárgalo para iniciar a trabajar en la PC».

**Lo que Gregory quiere lograr (09:33):** «ahorrar IA, tener un trabajo de calidad, que el agente siempre pueda hacer el mejor trabajo y tener un control en cada sesión».

**Por qué:** pasada la mitad, el agente reparte su atención entre mucha conversación vieja y, si la sesión se alarga, Claude Code la resume sola y se pierden detalles. Cerrar a tiempo deja todo bien guardado en la bitácora.

**Cómo funciona (lo calcula el código, no la IA):**
1. **Barra de abajo de Claude Code:** muestra «Contexto: 37 %» (con «conviene cerrar la sesión» desde el 50 %). Usa el porcentaje que el propio Claude Code entrega a la barra.
2. **Aviso al agente:** antes de cada mensaje de Gregory, un gancho (`UserPromptSubmit`) lee ese porcentaje. Desde el 50 % le pide al agente que avise en una línea: «La sesión va en 52 % de contexto; te recomiendo cerrarla con /cerrar-sesion y seguir en una nueva». Repite solo al pasar de tramo (60 %, 70 %…), no en cada mensaje. Si Gregory decide seguir, no se insiste.
3. **Sin la barra**, el aviso calcula el porcentaje con la última respuesta guardada de la conversación. Si no hay datos, no inventa un número y no avisa.
4. **Nunca frena la sesión:** ante cualquier error, se queda callado.
5. El umbral se puede cambiar con la variable `ALOIO_UMBRAL_CONTEXTO` (por defecto 50).

**Archivos:** `scripts/contexto.js` (modos `barra` y `aviso`) con 7 pruebas en `scripts/contexto.test.js` (pasan junto con las de Gedo Mazo: 26 de 26, con `node --test scripts/contexto.test.js scripts/revisar-gedo-mazo.test.js`); `.claude/settings.json` (barra y gancho nuevos; el arranque de siempre queda igual). En el kit del método: `plantillas/scripts/contexto.js`, su prueba, `plantillas/claude/settings-gancho.json` y la tabla de `estudio/metodo-aloio/README.md`.

**Límites:** funciona en Claude Code (VS Code y terminal), que necesita Node, como los demás scripts del cerebro. En la app de claude.ai el agente no puede medir su propio porcentaje con exactitud.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0153 (WEB).
- Al abrir la sesión: comprobar que abajo aparece «Contexto: N %». Si no aparece, revisar que `node` funcione en la terminal.
- Nota: `node --test scripts/` (la carpeta entera) falla en Node 22 también sin estos cambios; las pruebas se corren nombrando los archivos.
- Kit del método: incluir el medidor en la próxima versión (hoy v3) y llevarlo a ADJUDICADO, J-ROD, Pixel Fund y Reels Studio con su `REGULARIZAR-METODO-ALOIO.md`.
