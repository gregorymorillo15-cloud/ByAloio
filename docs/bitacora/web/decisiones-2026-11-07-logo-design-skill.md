# Decisiones de ALOIO del 7 de noviembre de 2026: se adopta logo-design-skill (D-0191 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`, commit `5a1052b`; última de la PC D-0186; última de la web D-0190 (WEB)). Se guardó primero solo en el proyecto de claude.ai y se sube aquí en la misma sesión (E-0012).

## D-0191 (WEB) · 2026-11-07 · logo-design-skill (kaankiziltug) se adopta como la skill de logos de ALOIO
Gregory: «Logo-design-Skill definitivamente necesitamos esto, tiene bibliotecas de logos y todo para comparar».

### 1. Qué es (revisado en la nube)
- `github.com/kaankiziltug/logo-design-skill`, licencia **MIT**, último commit `bbf31e5` del 2026-11-06, unas 3.100 estrellas, 31 commits desde el 2026-09-26.
- Formato abierto de Agent Skills: sirve en Claude Code, Codex y Gemini CLI.
- `SKILL.md` de 223 líneas + 14 referencias (2.078 líneas: proceso, brief, tipos de marca, SVG, color, tipografía, pruebas, crítica, rediseño, sistema de identidad).
- 9 programas de Python **sin dependencias**: buscar en la biblioteca, auditar SVG, hoja de conceptos, hoja de pruebas (16 px, una tinta, fondo oscuro, comparar con la competencia), tablero de presentación al cliente con maquetas por industria y exportar variantes (favicon, ícono de app, webmanifest).
- **Biblioteca de 1.432 logos reales en SVG** clasificados por tipo, técnica, geometría e industria (14 MB).
- Obliga a un **punto de control**: muestra los conceptos y espera que se elija uno antes de hacer el kit completo. Encaja con cómo trabaja Gregory.

### 2. Revisión de seguridad (nivel 1)
- Prueba propia del repositorio (`tools/smoke_test.py`): **todo pasó**.
- Los programas de la skill no se conectan a internet. `render_png.py` solo llama a convertidores de imagen locales (rsvg-convert, Inkscape, Chrome).
- Lo único que se conecta a internet es `tools/traffic/collect.py` (estadísticas de GitHub del autor). **No se copia:** está fuera de la carpeta de la skill.
- Falta pasarla por SkillSpector (D-0094) antes del primer uso.

### 3. Cuidado con la biblioteca
Los 1.432 logos son **marcas registradas de sus dueños**. La licencia MIT no los cubre (`TRADEMARKS.md` del repositorio de origen). Reglas:
- Solo sirven para estudiar y comparar. Nunca se copian, se calcan ni se imitan, y la skill ya lo indica.
- No se usan en materiales de ALOIO ni de clientes.
- Si algún repositorio de ALOIO se hiciera público, la carpeta `assets/library/svg/` no va dentro: se queda en local o se descarga aparte.

### 4. Dónde se usa
- **Marcas propias:** ALOIO / ByAloio, CASBI (al reencauzarlo), Pixel Fund, Domvicio y ALOIO Academy.
- **Servicio a clientes:** logo, favicon y kit básico como extra del estudio, si Gregory lo decide. Es otra decisión aparte, con su precio (nivel 1).
- Puede ir con `huashu-design` y `design-taste-frontend` cuando el logo pase a la web.

### 5. Regla de oro
Versión fija (`bbf31e5`), copia guardada en el repositorio, sin `/plugin marketplace` que baje la última versión cada vez. Para actualizarla: revisión nueva y nueva nota.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): a ALOIO Academy (su marca) y a los videos de producto y canales de contenido (D-0167 (WEB)), que necesitan marca propia.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0191 (WEB).
- Entrada por la aduana de Gedo Mazo (D-0052, D-0094): `skills/logo-design` del commit `bbf31e5`, sin `tools/`, `tests/`, `evals/` ni `docs/`; catálogo con origen y licencia (la biblioteca anotada como marcas de terceros, solo de referencia); SkillSpector con su resultado.
- Instalarla donde se usan las skills en Claude Code (`.claude/skills/logo-design/`) una vez aprobada por SkillSpector.
- Primera prueba real: un logo de una marca propia (sugerido: ByAloio o Pixel Fund), del brief al punto de control.
