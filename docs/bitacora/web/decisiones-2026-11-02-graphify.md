# Decisiones de ALOIO del 2 de noviembre de 2026: Graphify, mapa del código para los agentes (D-0146 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`, y para aplicar en `adjudicado`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0145 (WEB), a las 03:53 del 2026-11-02). Rama `ampliar-agentes`.

## D-0146 (WEB) · 2026-11-02 · Graphify sirve para el código, no para el cerebro; prueba en ADJUDICADO
Gregory preguntó cómo buscan información los agentes (respuesta: índice del cerebro, búsqueda por palabras y solo lo necesario, D-0083, D-0120 (WEB), D-0133 (WEB)) y si entonces Graphify «ya no serviría de nada». Tras la explicación: «Sí, anótalo».

**Qué es:** `github.com/Graphify-Labs/graphify` (Graphify Labs), licencia **Apache 2.0** (con archivo MIT del autor), último commit `32e5efe` del 2026-11-01, paquete `graphifyy`. Convierte un proyecto en un **mapa de relaciones** que los agentes consultan en vez de buscar por palabras: qué función llama a cuál, qué archivo depende de cuál. Con el **código** lo hace con tree-sitter, sin IA y sin que nada salga de la máquina; con documentos, PDF, imágenes y videos usa IA (cuesta y manda contenido a un proveedor). No usa base de vectores. Trae servidor MCP, ganchos para Claude Code y Gemini CLI, y una nube de pago (Graphify Cloud).

### 1. Para el cerebro, no
El cerebro son documentos y ya tiene su mapa (`INDICE.md` con los enlaces, la araña del cerebro) y la búsqueda por palabras de Ego. Pasarlo por Graphify sería pagar IA por algo que ya existe.

### 2. Para el código grande, sí: prueba en ADJUDICADO
ADJUDICADO tiene unos **1.135 archivos TypeScript y cerca de 140.000 líneas** (2026-11-01). Ahí la búsqueda por palabras se queda corta.
- **Hoy:** para cambiar cómo se lee un pliego, el agente busca la palabra, abre varios archivos, lee mucho y puede no ver qué otra parte depende del cambio.
- **Con Graphify:** pregunta «¿qué depende de `preparar.ts`?» y recibe la lista exacta. Menos IA gastada y menos cosas rotas por accidente.
- **Quiénes:** ANBU 3 (Explorador) y ANBU 2 (Arquitecto) antes de cambios grandes; después J-ROD, Pixel Fund y el código de Ego cuando crezca.

**Condiciones:**
1. Solo código y sin conexión (`--code-only`); nada de `docs/`, PDF ni videos.
2. **Sin ganchos al principio** (`graphify install` y `graphify hook install` se meten antes de cada búsqueda de Claude Code): se usa a mano y, si demuestra su valor, se decide aparte.
3. Sin Graphify Cloud.
4. Regla de oro: fallos conocidos antes de instalar, versión fija, y su skill por SkillSpector (D-0094) si se usa.
5. La carpeta del mapa va en `.gitignore`.

**Cómo se prueba:** en la próxima tarea grande de ADJUDICADO (por ejemplo, el cambio de lectura de pliegos de D-0138 (WEB)), la exploración inicial con y sin el mapa: cuánto leyó el agente, cuánto gastó y si encontró todo lo que dependía del cambio.

- **Nota dejada en `adjudicado`:** `docs/bitacora/del-cerebro/2026-11-02-graphify.md` (rama `main`, solo ese archivo nuevo, sin tocar código).

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): a Kage Bunshin y a Desmonte (entender rápido un sistema ajeno o viejo sin documentación, con permiso del dueño).

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0146 (WEB).
- Fichas de ANBU 2 y ANBU 3, y de Ging y Dwun (Desmonte): Graphify como herramienta en prueba.
- `gedo-mazo/reserva.md`: la skill de Graphify, en espera hasta el resultado de la prueba.
- En `adjudicado`: lo dice su nota.
