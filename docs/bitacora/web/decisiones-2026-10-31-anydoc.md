# Decisiones de ALOIO del 31 de octubre de 2026: anydoc, documentos a Markdown antes de dárselos a la IA (D-0138 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`, y para aplicar en `adjudicado`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0137 (WEB), a las 22:51 del 2026-10-31). Rama `ampliar-agentes`.

## D-0138 (WEB) · 2026-10-31 · Los agentes leen Markdown, no el PDF ni el Word entero: anydoc en ALOIO y prueba en ADJUDICADO
Gregory: «Sí, y aprovéchalo para ALOIO, porque a menudo gastaremos IA en PDF que podemos ahorrarnos con esto, de manera que nuestros agentes no lean documentos tan grandes en esos formatos sino Markdown.»

Gregory abrió esta revisión después de D-0135 (WEB). Entra porque se aplica dentro de la construcción (no agrega piezas al diseño).

**Qué es:** `github.com/firecrawl/anydoc`, de Firecrawl, licencia **MIT**, versión 0.2.4, último commit `e7178e0` del 2026-10-23. Biblioteca en Rust, con versiones para Node, Python y el navegador, y una skill para Claude Code. Convierte Word, PowerPoint, Excel, OpenDocument (`.odt`), RTF, EPUB, CSV y **PDF con texto** a Markdown en milisegundos, **sin IA y sin conexión**. No hace OCR: un PDF escaneado falla con el aviso «necesita OCR». El OCR en la nube de Firecrawl solo se usa si uno lo activa (manda el documento entero a Firecrawl).

**Fallos conocidos (búsqueda del 2026-10-31):** no se encontraron avisos de seguridad de anydoc. Los que existen son de **otros productos de Firecrawl** (su servidor de scraping, CVE-2024-56800, CVE-2025-57818 y CVE-2026-72904, y su servidor MCP); **ninguno de esos se instala**. Antes de instalar, VS Code repite la revisión con `npm audit` y OSV (regla de oro).

### 1. Regla para todo ALOIO: primero a Markdown, después a la IA
- Antes de que un agente o Ego le dé a la IA un documento de Word, Excel, PowerPoint, OpenDocument, RTF o un **PDF con texto**, lo convierte a Markdown con anydoc y le da **el Markdown**.
- **Por qué ahorra:** la IA cobra un PDF página por página como imagen además del texto; el Markdown es solo texto. Con los títulos y el índice (D-0133 (WEB)) el agente abre solo la parte que necesita.
- **Los escaneados** (anydoc dice «necesita OCR») siguen como hoy: el PDF o la imagen a la IA. **El OCR en la nube de Firecrawl queda apagado** para todo documento de clientes o interno; solo se podría considerar para documentos públicos, como decisión aparte.
- **El original no se toca.** El Markdown se guarda junto a su huella (SHA-256): si el documento no cambió, no se vuelve a convertir.
- **Si el documento depende de lo visual** (formularios, sellos, firmas, planos), el agente puede pedir el PDF además del Markdown; lo dice y por qué.
- **Dónde:** Ego (lectura del cerebro y de los proyectos: los `.docx` y `.odt` que hay en los repositorios); Sakura y Shikamaru (documentos del cliente en el diagnóstico de 50 USD); Kite (investigaciones que llegan en Word o PDF); Komugi (que el índice del cerebro pueda listar también esos documentos); todos los ANBU cuando lean documentos.
- **Skill:** `estudio-y-metodo:leer-documentos` en Gedo Mazo, hecha a partir de la skill de anydoc (`skills/convert-documents-to-markdown/SKILL.md`, MIT), pasada por SkillSpector (D-0094), traducida y con estas reglas. Encaja con D-0129 (WEB): ahorra sin arriesgar calidad.

### 2. ADJUDICADO: prueba antes de cambiar
- **Hoy** (revisado en el código, commit `422464e`): cada documento del pliego se convierte a **un PDF** (Word, Excel y PowerPoint con LibreOffice; ZIP, RAR y 7z abiertos y unidos) y la IA recibe el PDF entero (`apps/backend/src/pliego/preparar.ts`). Un Excel de renglones convertido a PDF puede salir cortado entre páginas.
- **Propuesta:** los documentos con texto van a la IA como Markdown; los escaneados siguen por el camino de hoy.
- **Condición antes de cambiar nada:** prueba con **3 pliegos reales** de la DGCP con el comando que ya existe (`npm run documentos-probar-uso -w @adjudicado/backend`), por los dos caminos. Se compara: costo de IA por lectura, si la IA encontró los mismos datos (montos, plazos, requisitos, renglones) y el tiempo. Si el Markdown pierde algo importante, se queda el PDF para ese tipo de documento.
- Con la prueba buena: plan con TDD en `docs/superpowers/plans/` del proyecto, como todo en ADJUDICADO.
- **Posible ganancia de seguridad** (a confirmar): si los documentos de Office ya no pasan por LibreOffice para la IA, se reduce su uso. LibreOffice se sigue necesitando para los documentos de la oferta, así que no se quita.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): poco; a ALOIO Academy, para convertir material de estudio en lecciones.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0138 (WEB).
- Gedo Mazo: crear `estudio-y-metodo:leer-documentos` por la aduana (`ORIGEN.md`, `licencias/`, escaneo en `escaneos/`).
- Especificación de Ego v1, lectura del cerebro y de los proyectos (fase 1): los documentos que no son Markdown se leen convertidos.
- Fichas: Sakura, Shikamaru, Kite y Komugi; regla común de Construcción para los ANBU.
- En `adjudicado`: ya quedó la nota `docs/bitacora/del-cerebro/2026-10-31-anydoc.md` (commit `bdf15e3` en `main`, solo ese archivo nuevo). Su agente, al traer lo nuevo, debe anotar en su `DECISIONES.md` la prueba de los 3 pliegos como tarea en `docs/PLAN.md`, con la revisión de fallos conocidos de `@firecrawl/anydoc` antes de instalarlo.
