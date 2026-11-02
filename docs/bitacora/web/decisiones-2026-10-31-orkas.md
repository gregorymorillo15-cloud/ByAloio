# Decisiones de ALOIO del 31 de octubre de 2026: skills de Orkas (D-0127 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0126 (WEB), a las 10:44 del 2026-10-31). Rama `ampliar-agentes`.

## D-0127 (WEB) · 2026-10-31 · Orkas: no se instala; sus skills de SEO y GEO y la de recrear video entran por la aduana
Gregory: «sí». Repositorio `github.com/Orkas-AI/Orkas`, MIT, commit 53894cf del 2026-10-31.

**Qué es:** app de escritorio (Mac y Windows) con un «Comandante» que reparte el trabajo entre 16 agentes especialistas: video, voz, imágenes, investigación, SEO, artículos, presentaciones, interfaces, Office y tiendas en línea. Puede usar también Claude Code, Codex y Hermes. Tiene proyectos con memoria, tareas para personas y agentes, avance automático y tareas programadas.

**No se instala la app:**
- Está en TypeScript y Electron, y la central va en Python con código propio (D-0029, D-0041).
- Sus agentes se mejoran solos: revisan su actividad y cambian sus skills sin aprobación. Eso choca con la línea roja del ciclo de aprendizaje (D-0124 (WEB)).
- Con su cuenta envía a su empresa cuándo se abre y se cierra la app, con el identificador del usuario.
- Su modelo incluido pasa por sus servidores.
- Su tienda de agentes baja paquetes de un almacenamiento en la nube de Tencent; nunca se usa directo.

**Se copian sus skills por la aduana** (como ECC: copiar, traducir, adaptar, nota de origen y aviso MIT; SkillSpector y, si hace falta, Gojo). Cheadle revisa la licencia de cada una, porque algunas traen programas o piezas de terceros. Ruta en el repositorio: `resources/builtin/marketplace/agents/<id>/skills/`.

1. **Primera tanda: SEO y GEO, 12 skills** del agente SeoGeoAgent: `seo-tech-audit`, `seo-crawl`, `seo-cwv` (velocidad), `seo-schema` (datos estructurados), `seo-keywords`, `seo-content`, `seo-opportunity`, `seo-backlink-value`, `seo-monitor`, `seo-report`, `geo-probe` y `geo-score`. **GEO** mide si un sitio aparece citado en las respuestas de las IA.
   - **Para:** ANBU 14 (SEO), Sakura y Neji.
   - **Mejora:** el diagnóstico de 50 USD gana un hallazgo vendible («tu negocio aparece o no cuando alguien le pregunta a una IA»), y las páginas web que construye ALOIO salen mejor posicionadas.
   - Se combinan con `lectura-web-ligera` (Lightpanda, D-0121 (WEB)).
2. **Segunda tanda: recrear un video de referencia** (`video-craft`, del agente VideoStudio, con su guía `reference-recreation.md`). Analiza el gancho, el orden de la información, el ritmo y el cierre de un video, y propone qué mantener y qué cambiar antes de producir.
   - **Para:** Reels Studio (Best Vacations Tours) y Sai.
   - Antes de adaptarla, comparar con la skill `desmontar-referencia` de Reels Studio (D-0092) y quedarse con lo mejor de las dos.
3. **Candidatas, por decidir más adelante:** diseño de interfaces de UIDesigner (`ui-taste`, `ui-design-review` y las demás) para ANBU 7 y las landing pages, e imágenes de ImageStudio (`image-design-review`, `image-compose` y las demás) para Sai.
4. **Pixel Fund:** los agentes de inversiones de Orkas (riesgo de cartera, pruebas de estrategias) quedan solo como referencia de análisis. Ningún agente usa dinero real (D-0035, D-0057).
5. **ALOIO Academy:** anotado en `estudio/ideas/aloio-academy.md` como otra fuente para la pieza 4 (lecciones en video, voz y diapositivas) y la pieza 2 (investigación). No cubre la pieza en falta (títulos).

**Para aplicar en VS Code:**
- `gedo-mazo/ORIGEN.md`: agregar Orkas (MIT, commit 53894cf) y su aviso de licencia en `gedo-mazo/licencias/`.
- Escanear con SkillSpector la primera tanda (12) y después `video-craft`, con la lista de falsas alarmas y la línea roja (D-0123 (WEB)). Llevarlas a Gregory en el lote.
- Fichas: ANBU 14, Sakura y Neji (SEO y GEO); Sai (recrear video).
- Reels Studio: proponer a su agente la comparación con `desmontar-referencia`.
