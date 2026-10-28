# Estado del repositorio ALOIO HQ

_Última actualización: 2026-10-27 (segunda sesión, noche)_

## Fase actual
Capas 1 y 2 del sistema ALOIO (cerebro y control de proyectos), en etapa cero. Hoy se diseñó a **Ego** y el **método ALOIO v1**, con su kit.

## Qué hay
README, `CLAUDE.md` (borrador con FALTA), método ALOIO (`estudio/metodologia.md`) y su kit (`estudio/metodo-aloio/`), diseño de Ego (`estudio/ego.md`), plan de siete capas, fichas de los cuatro proyectos e investigación operativa de Gemini con su filtro.

## Decisiones de esta sesión
D-0028 a D-0040: SRL con Jan Hernández al 10 %; sin n8n; Ego (puerta única, vigía, bandeja, Telegram, encargos); jefes de departamento con agente jefe que revisa; nombres «Ego + proyecto»; conexión de solo lectura a los cinco repositorios; etapa cero = fases 0 a 5; método ALOIO para todos; archivo de construcción; investigación filtrada.

## Proyectos (primera lectura de Ego, 2026-10-27)
Ver la tabla en `estudio/ego.md`. Ningún proyecto está regularizado todavía con el método ALOIO.

## Próximos pasos
1. **Gregory, en su PC (urgente):** subir `cleanupPeriodDays` en `.claude/settings.json` de su usuario para que Claude Code no borre las conversaciones viejas (D-0039).
2. ~~Subir el kit a los cuatro proyectos~~ **Hecho el 2026-10-27** (aprobado por Gregory): cada repositorio tiene `docs/metodo-aloio/` (kit v1 y copia del método) y `REGULARIZAR-METODO-ALOIO.md`.
3. Gregory regulariza cada proyecto desde su PC con «trae lo nuevo de GitHub» y «aplica el método ALOIO», en este orden: J-ROD, Reels Studio, ADJUDICADO, Pixel Fund.
4. Crear el repositorio privado `aloio-historial` (D-0039).
5. Construir Ego (después de regularizar): llave de solo lectura, lectura de los cinco repositorios, primer resumen por Telegram.
6. Decisiones pendientes de Gregory: nombre de los agentes jefe, si Jan aporta capital o trabajo, lista de lo delicado. (GSD, semáforo y Rowboat ya decididos: D-0043 a D-0045.)
9. **Etapa cero de Ego (en curso):** decidido que vive en `central/` de este repositorio, en Python, con omniroute en pruebas y Anthropic en producción, tope 50 USD/mes (D-0041, D-0042). Falta: especificación de Ego v1, `docs/PLAN.md`, `central/CLAUDE.md` y lo que hace Gregory (bot de Telegram, llave de GitHub de solo lectura, espacio en el servidor mediano).
7. Siguen de antes: identidad visual (Gregory la piensa con calma), lista de cosas delicadas, permiso de Best Vacations para mostrarlo, regenerar la clave expuesta de Pixabay, consultas al abogado (estatutos de la SRL, límites laborales del panel).
8. Esperar las demás partes de la investigación de Gemini y filtrarlas igual.
