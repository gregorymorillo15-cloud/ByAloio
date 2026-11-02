# Origen de lo que hay en Gedo Mazo

Cada fuente con su licencia y qué se puede hacer con ella (D-0096). Al copiar la primera skill de una fuente, su aviso de licencia se guarda tal cual en `licencias/` y aquí se anota la versión o el commit copiado.

| Fuente | Autor | Licencia | Se puede | Para qué | Versión copiada | Decisión |
| --- | --- | --- | --- | --- | --- | --- |
| `github.com/affaan-m/ECC` | Affaan Mustafa | MIT | copiar y adaptar, con su aviso | Base: Construcción y agentes de empresa, Ego | v2.2.3, commit c05b2d66 (licencia confirmada el 2026-10-30). Cinco skills que salieron después de la v2.2.3 (`brownfield-retrospective`, `agent-security-hardening`, `mcp-dependency-review`, `prompt-caching-strategy`, `conventional-commit-review`), más `context-and-decisions` (Komugi, D-0151, 2026-11-02), se toman del commit 159e3899 del 2026-10-16, con dos semanas de uso | D-0049 |
| `github.com/cbrock84/headcount` | Chris Brock | MIT | copiar y adaptar, con su aviso | Finanzas, Legal, Clientes, Comercial, Ego | commit 7d3ddf1 del 2026-10-18 (no publica versiones; licencia confirmada el 2026-10-30) | D-0096 |
| `github.com/NousResearch/hermes-agent` | Nous Research | MIT | copiar y adaptar, con su aviso | Ego | v2026.9.24, commit f97608f (licencia confirmada el 2026-10-30) | D-0081, D-0101 |
| `github.com/cloudflare/security-audit-skill` | Cloudflare | MIT | copiar y adaptar, con su aviso | Maki (auditorías) | commit c1c8a8c del 2026-09-14 (no publica versiones; licencia confirmada el 2026-10-30) | D-0086 |
| `github.com/a16z/lean-rea` | a16z | MIT | — | Ging y Dwun (desmonte) | **No existe** (GitHub responde «no encontrado» el 2026-10-30). Aparece `aicodeking/leanrea` con el mismo nombre y otro dueño: no se usa sin aprobación de Gregory, porque circularon copias falsas de REA con virus (D-0092) | D-0092 |
| `github.com/morluto/rea` | morluto | MIT | copiar y adaptar, con su aviso | Ging y Dwun (desmonte), si hace falta REA completo | FALTA (no se copió nada todavía) | D-0092 |
| `github.com/cathrynlavery/diagram-design` | Cathryn Lavery | MIT; trae íconos y una letra de terceros (MIT, CC0 y SIL OFL 1.1, en `licencias/diagram-design-terceros.md`) | copiar y adaptar, con sus avisos | Sakura, Killua, ANBU 2 y 15, Sai, Komugi | commit b46c970 del 2026-10-16 (no publica versiones; licencia confirmada el 2026-10-30) | D-0095 |
| Propias de ALOIO STUDIOS | ALOIO STUDIOS | de la empresa | todo | Las que escribimos nosotros. Primera: `estudio-y-metodo:bitacora-aloio` (ANBU 15, 2026-11-02) | — | D-0053 |

**La aduana no es una fuente:** SkillSpector (`github.com/NVIDIA/SkillSpector`, NVIDIA, Apache 2.0) se usa como herramienta y no se copia aquí (D-0094, D-0109).

Antes de copiar de una fuente se confirma su licencia en el propio repositorio, porque puede haber cambiado desde que se aprobó.
