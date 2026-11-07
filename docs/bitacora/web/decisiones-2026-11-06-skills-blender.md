# Decisiones de ALOIO del 6 de noviembre de 2026: skills propias de Blender, después de Ego v1 (D-0187 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`; última de la PC D-0186, también en la rama `trabajo/2026-11-05-1518`; última de la web D-0170 (WEB), a las 22:15 del 2026-11-06). En la conversación se llamó primero D-0171 (WEB); se corrigió antes de guardarla aquí.

## D-0187 (WEB) · 2026-11-06 · Skills propias de ALOIO para Blender, después de Ego v1; blender-skills a la reserva
Gregory pidió analizar `github.com/arjun988/blender-skills` y después preguntó si podemos hacer skills propias que nos ayuden a mejorar mucho en Blender. Gregory: «Anótalo para después de v1».

### 1. blender-skills (arjun988): no se instala; se toman piezas
**Qué es:** licencia **MIT**, versión 1.3.0, último commit `904f095` del 2026-11-06. Son 94 skills y 175 referencias, todo en Markdown y sin programas propios. Para actuar dentro de Blender usa **BlenderMCP** (`ahujasid/blender-mcp`). Está pensado para Cursor, Claude Code, Kiro y Codex.

**Por qué no se instala:**
- **Mucho relleno:** 83 de las 175 referencias tienen 5 líneas o menos y la skill típica tiene unas 28 líneas de consejos generales. Pasó de 23 a 94 skills el mismo día (2026-07-10).
- **No está al día con nuestro Blender:** está pensado para Blender 4 y casi no trae código (2 archivos con ejemplos de Python). Hay valores con nombres de antes de la 4.0 ("Specular 0.5"). Nosotros usamos la 5.2.2.
- **Está orientado a videojuegos** (Unity, Unreal, límites de polígonos, packs de terror y de géneros), no a los personajes ni a la oficina de ALOIO.
- **BlenderMCP sin versión fija:** `uvx blender-mcp` baja la última versión cada vez y su configuración solo funciona en Windows (`cmd /c`). Choca con la regla de oro. Además, ese complemento puede ejecutar cualquier código en Blender y descargar recursos de afuera.

**Piezas que se toman** (adaptadas, con nota de origen): `reference-image-match.md` y `visual-match-checklist.md` (analizar la referencia, igualar la cámara, comparar con capturas en bucle), `naming-conventions.md` (`COL_`, `SM_`, `MAT_`), `validation-checklist.md`, y las ideas útiles de `archviz`, `set-dressing`, `lighting` y `export-pipeline` (glTF).

**BlenderMCP es otra decisión aparte.** Cambiaría la forma de trabajar: hoy Gregory corre los programas en su PC; con MCP, Claude manejaría Blender en vivo. Si se adopta, que sea con la versión fija, después de revisar sus fallos conocidos (nivel 1) y probarlo.

### 2. Skills propias de ALOIO para Blender (después de Ego v1)
**Qué se necesita:**
1. Los programas que ya funcionan: `central/oficina/personajes/scripts/` y `central/oficina/edificio/scripts/`, con sus LEEME.
2. Los errores que ya pasaron en Blender y cómo se arreglaron.
3. La documentación oficial de Blender 5.x (notas de versión): lo que cambió desde la 4.
4. Las reglas de estilo aprobadas: cuerpo del kit, rostro del anime, ropa real, sin símbolos (D-0056, D-0059); oficina sobria con formas redondeadas (D-0062, D-0064).
5. Pruebas: 3 o 4 tareas reales (armar un agente nuevo, ponerle una pose, exportar la oficina para la web), hechas con y sin la skill. Falta comprobar si se puede correr Blender sin pantalla en la nube con el paquete `bpy` de pip para probar los programas antes de correrlos en la PC.

**Cómo se organizarían:**
- **Blender base de ALOIO:** la versión 5.2.2, convenciones de nombres, revisión antes de guardar o exportar, y comparar con la referencia mediante capturas.
- **Personajes:** el proceso completo con el kit de Envato, de la copia del kit hasta el personaje sentado y con pose.
- **Escenarios:** la central y futuros espacios (escala, luz, cámaras, muebles del paquete Business Illustration).
- **Después, si hace falta:** exportar para 3D en vivo en la web (glTF).

Cada una pasa por SkillSpector (D-0094) antes de usarse.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): a los videos de producto y canales de contenido con IA (D-0167 (WEB)), si llevan personajes o escenarios 3D.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0187 (WEB).
- `gedo-mazo/reserva.md`: blender-skills (arjun988), con las piezas que se toman; BlenderMCP, en espera de su propia decisión.
- `docs/bitacora/ESTADO.md`, pendientes de después de Ego v1: «skills propias de Blender (D-0187 (WEB))».
- Nada que cambiar en `docs/PLAN.md` ni en la especificación de Ego.
