# Decisiones de ALOIO del 6 de noviembre de 2026: plugin claude-code-setup como segunda opinión (D-0188 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`; última de la PC D-0186; última de la web D-0187 (WEB), del mismo día, a las 22:15 del 2026-11-06). En la conversación se llamó primero D-0172 (WEB); se corrigió antes de guardarla aquí.

## D-0188 (WEB) · 2026-11-06 · claude-code-setup: pasa por SkillSpector y se corre una vez en el cerebro como segunda opinión
Gregory pidió revisar el plugin «Claude-code-setup». Tras la revisión: «Sí, anótalo».

**Qué es:** plugin oficial de Anthropic en `github.com/anthropics/claude-plugins-official` (`plugins/claude-code-setup`), licencia **Apache 2.0**, versión 1.0.0, revisado en el commit `0412be7` del 2026-11-06. Trae una sola skill, `claude-automation-recommender`. Analiza un repositorio y recomienda las 1 o 2 mejores automatizaciones de cada tipo: hooks, skills, servidores MCP, subagentes y plugins. **Es de solo lectura:** no crea ni cambia archivos. Sus referencias (unas 1.200 líneas) traen ejemplos de hooks (bloquear cambios a `.env` y a archivos de bloqueo, formatear y revisar después de editar), plantillas de subagentes revisores y cuándo conviene cada cosa.

**Límites:** está pensado para quien empieza con Claude Code y para proyectos web típicos (React, Prisma, Supabase, Jest). ALOIO ya tiene más que eso (`CLAUDE.md`, `AGENTS.md`, Gedo Mazo, `/iniciar-sesion`, exámenes), así que mucho de lo que recomiende ya existe. No sabe de Blender ni del método ALOIO.

### Lo decidido
1. **Pasa por SkillSpector** (D-0094) antes de instalarlo, con versión fija.
2. **Se corre una vez en el cerebro** como segunda opinión sobre la configuración. Lo útil (sobre todo hooks de protección que falten) se anota y se aplica con aprobación de Gregory. Al ser de solo lectura no reabre la etapa de revisiones (D-0135 (WEB)). Después se puede correr en ADJUDICADO, J-ROD, Pixel Fund y Best Vacations Tours.
3. **Para clientes:** queda como punto de partida en el diagnóstico (Sakura) y en la auditoría de agentes de IA (D-0144 (WEB)), para dejarle a una empresa su Claude Code bien configurado. También sirve a la pieza P11 de la etapa cero (arnés del repositorio base, D-0183).

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0188 (WEB).
- Revisión de SkillSpector del plugin; si pasa, instalarlo y correrlo en el cerebro («recommend automations for this project»), y guardar el informe en `docs/bitacora/`.
- Fichas de Sakura (Diagnóstico) y de la auditoría de agentes: mencionarlo como herramienta de apoyo.
