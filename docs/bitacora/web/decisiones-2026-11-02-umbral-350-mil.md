# Decisiones de ALOIO del 2 de noviembre de 2026: aviso de contexto a los 350 mil tokens (D-0169 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`; última de la PC D-0166, última de la web D-0168 (WEB), a las 22:12 del 2026-11-02). **Cambia D-0153 (WEB)** (aviso al 50 %).

## D-0169 (WEB) · 2026-11-02 · El agente recomienda cerrar la sesión a los 350 mil tokens, con el porcentaje de su ventana real
Tras corregir el medidor (E-0041 (WEB)), Gregory: «Por ahora fijémoslo en 350 mil tokens. Cuando llegue ahí, que me recomiende parar diciéndome el porcentaje que hay referente a lo que él mismo considera como 100 %».

**Cómo queda (`scripts/contexto.js`, también en el kit):**
1. **Umbral:** 350 mil tokens (variable `ALOIO_UMBRAL_TOKENS` para cambiarlo). Si la ventana del modelo es tan chica que nunca llegaría a 350 mil (por ejemplo, 200 mil), avisa al 50 % de esa ventana, como antes.
2. **El aviso dice tokens y porcentaje de la ventana real:** «La sesión lleva 350 mil tokens, el 35 % de su ventana de 1 millón; te recomiendo cerrarla con /cerrar-sesion y seguir en una nueva».
3. **Repite** cada décima parte más del umbral (cada 35 mil tokens), no en cada mensaje. Si Gregory sigue, no se insiste.
4. **La barra** (solo en la terminal de Claude Code) muestra «Contexto: 20 % (200 mil de 1 millón)» y «conviene cerrar la sesión» desde los 350 mil.
5. **Ventana de 1 millón fijada** en `.claude/settings.json` (`ALOIO_VENTANA_CONTEXTO=1000000`, en el cerebro y en el kit), porque las sesiones de la PC pasaron de 200 mil sin resumirse. **Falta confirmarlo con `/context` en la PC:** si dice 200 mil, se quita esa línea.

**Pruebas:** 12 en `scripts/contexto.test.js` (31 de 31 con las de Gedo Mazo): sin aviso a los 340 mil, aviso a los 350 mil con «35 % de 1 millón», sin repetir hasta los 385 mil, ventana chica al 50 %, umbral cambiable y aviso sin la barra (panel de VS Code).

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0169 (WEB), anotando que cambia D-0153 (WEB).
- Comprobar con `/context` el tamaño de la ventana; comprobar que el aviso llega en el panel de VS Code cuando una sesión pase de 350 mil.
- Llevar el kit corregido a ADJUDICADO, J-ROD, Pixel Fund y Reels Studio en la próxima versión del método.
