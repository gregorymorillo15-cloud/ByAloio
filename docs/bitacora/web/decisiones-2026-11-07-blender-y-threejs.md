# Decisiones de ALOIO del 7 de noviembre de 2026: Blender para fabricar, Three.js para mostrar, y aligerar como requisito (D-0190 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`; última de la PC D-0186; última de la web D-0189 (WEB), a las 09:37 del 2026-11-07). Completa `docs/especificacion/oficina-3d.md`, que dejaba sin elegir «la biblioteca 3D para páginas web».

## D-0190 (WEB) · 2026-11-07 · La oficina 3D: Blender fabrica, Three.js muestra en la página, y todo se aligera antes de ir en vivo
Gregory preguntó qué es mejor para la oficina y el 3D, Blender o Three.js. Respuesta: no compiten; hacen trabajos distintos y la oficina necesita los dos. Gregory: «Sí, sobre todo lo de aligerar, es súper importante».

### 1. El reparto
- **Blender (el taller):** fabrica y arma todo con los programas de Python (personajes, edificio, muebles, materiales y poses) y hornea la luz y las sombras (D-0059, D-0062, D-0064, `oficina-3d.md`). No cambia.
- **Three.js (el escenario):** es la biblioteca de la página que muestra la oficina en vivo en el navegador: cámara, clics en los agentes y, cuando exista Ego v1, los agentes moviéndose según lo que hacen.
- **El puente:** los modelos salen de Blender en **glTF** (`.glb`), el formato estándar para 3D en la web, que Three.js lee directamente.

**Por qué Three.js:** es la biblioteca 3D para la web más usada, tiene licencia MIT y mucha documentación (la IA la maneja bien), lee glTF sin más, y la referencia de oficina de agentes de Gregory la usa (`estudio/referencias/agentes-ia-3d.md`). Alternativas descartadas por ahora: Babylon.js (más pesada, pensada para videojuegos) y PlayCanvas (depende de su editor en línea).

**Sigue valiendo la regla de oro de `oficina-3d.md`:** antes de usarla se revisan sus fallos conocidos, se fija la versión y se guarda una copia en el repositorio (no se carga de internet), no se deja a la vista qué tecnología ni qué versión es, y se le explica a Gregory y se espera su sí (nivel 1).

### 2. Aligerar es requisito, no detalle
Hoy cada personaje del kit pesa **cerca de un millón de triángulos** (`central/oficina/personajes/LEEME.md`): sirven para fotos, no para la oficina en vivo con siete u ocho en pantalla.

**Regla:** ningún modelo entra a la página sin haber pasado por el aligerado y por su comprobación. El aligerado se hace en Blender, con programa (como lo demás), y deja:
1. **Menos triángulos**, sin que se note desde la distancia de la cámara de la oficina (la cifra objetivo por personaje y por escena se fija al construir, midiendo en la PC de Gregory y en un teléfono; hoy es FALTA).
2. **Texturas más pequeñas y luz horneada,** para no calcular sombras en vivo.
3. **El esqueleto y las poses conservados,** para poder animarlos después.
4. **Una medida antes y después** (triángulos, peso del archivo y fluidez de la página), guardada junto al modelo.
5. **El original intacto:** el modelo pesado se queda para fotos; el aligerado es una copia aparte.

**Dónde se cumple:** en la entrega «Los seis jefes y Ego sentados en sus áreas, aligerados para ir en vivo» de `oficina-3d.md` (sección 5). La skill propia de Blender para exportar a la web (D-0187 (WEB)), cuando se haga, incluye este aligerado como paso obligatorio.

**Cuándo:** no cambia el orden. La oficina en vivo sigue después de Ego v1 (D-0048, D-0135 (WEB)).

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0190 (WEB).
- `docs/especificacion/oficina-3d.md`, sección «Página»: la biblioteca es Three.js (con la regla de oro); sección de personajes: la regla de aligerar con sus cinco puntos.
- `central/oficina/personajes/LEEME.md` y `central/oficina/edificio/LEEME.md`: enlazar esta decisión en «lo que falta».
- D-0187 (WEB): la skill de exportar a la web lleva el aligerado como paso obligatorio.
