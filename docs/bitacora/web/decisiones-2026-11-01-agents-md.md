# Decisiones de ALOIO del 1 de noviembre de 2026: AGENTS.md y GEMINI.md para otras herramientas (D-0141 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0140 (WEB), a las 00:17 del 2026-11-01). Rama `ampliar-agentes`.

## D-0141 (WEB) · 2026-11-01 · `AGENTS.md` y `GEMINI.md` en el cerebro, en los cuatro proyectos y en la plantilla del método
Gregory notó que no tenía `AGENTS.md` y pidió incluirlo: «sé que probaré otras herramientas como Codex o Gemini CLI».

- **Por qué:** Claude Code lee `CLAUDE.md`; Codex y Cursor leen `AGENTS.md`; Gemini CLI lee `GEMINI.md`. Sin esos archivos, otra herramienta trabajaría en los repositorios sin las reglas de ALOIO.
- **`CLAUDE.md` sigue siendo la fuente.** No se copia su contenido a otros archivos, porque dos copias terminan diciendo cosas distintas.
- **`AGENTS.md`:** dice que se lea `CLAUDE.md` entero y se siga como si fuera para esa herramienta, y repite solo lo esencial por si no lo hace: español llano, cómo hacer a mano `/iniciar-sesion` y `/cerrar-sesion`, memoria en `docs/bitacora/`, seguridad, aprobación y anotar en el diario qué herramienta trabajó. Se dejaron esas líneas porque Codex no puede importar otro archivo: si no abre `CLAUDE.md`, al menos tiene las reglas que protegen.
- **`GEMINI.md`:** importa `AGENTS.md` y `CLAUDE.md` con `@./`, así Gemini CLI carga las instrucciones completas sin copiarlas.
- **Dónde quedaron:**
  - Cerebro (rama `ampliar-agentes`): raíz y `estudio/metodo-aloio/plantillas/`.
  - `adjudicado` (`main`, commit `17b8b38`), `j-rod` (`main`, `d572cc3`), `egos-pixel-fund` (`main`, `a516c74`) y `bestvacationstours-videoapp` (`main`, `80f3e2a`): solo esos dos archivos nuevos, sin tocar código.
- **El único `AGENTS.md` que había** estaba dentro de una carpeta de videos promocionales de ADJUDICADO; no tiene que ver y no se tocó.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0141 (WEB).
- `docs/metodo-aloio/README.md` y kit del método: agregar `AGENTS.md` y `GEMINI.md` a lo que se copia a cada proyecto nuevo (junto con la subida de versión de D-0137 (WEB)).
- Si cambia una regla esencial en `CLAUDE.md` (idioma, seguridad, aprobación), revisar que `AGENTS.md` siga diciendo lo mismo.
