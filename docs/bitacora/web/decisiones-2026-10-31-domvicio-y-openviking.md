# Decisiones de ALOIO del 31 de octubre de 2026: Domvicio y OpenViking (D-0132 (WEB) y D-0133 (WEB))

Tomadas en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Números elegidos después de revisar el repositorio (última de VS Code D-0115, última de la web D-0131 (WEB), a las 20:15 del 2026-10-31). Rama `ampliar-agentes`.

## D-0132 (WEB) · 2026-10-31 · Domvicio entra a las ideas a futuro, con Claude Code Game Studios como primera pieza
Gregory: «Otra idea que he tenido siempre es Domvicio. Una plataforma de apuestas con juegos tradicionales dominicanos de mesa. Ya había avanzado algo.» Y después: «es una idea a futuro, y esto nos servirá, así que guárdalo en el cerebro».

1. **Ficha nueva:** `estudio/ideas/domvicio.md`, y una fila en la tabla de `estudio/ideas/LEEME.md`.
2. **El avance anterior no apareció.** Se buscó en el cerebro (las cuatro ramas), en los seis repositorios de GitHub, en Google Drive, en los documentos del proyecto de claude.ai y en los chats anteriores. Queda como FALTA hasta que Gregory lo traiga.
3. **Primera pieza encontrada: Claude Code Game Studios** (`github.com/Donchitos/Claude-Code-Game-Studios`, MIT). Es una plantilla que convierte Claude Code en un estudio de videojuegos: 49 agentes en tres niveles, 74 skills por fase, 15 hooks y 62 plantillas, con un ajuste de cuánta documentación se exige. Sirve como método para construir los juegos. **No trae apuestas, pagos ni mesas en tiempo real.** No se instala ahora; cuando Domvicio arranque, pasa por SkillSpector (D-0094) y se revisa cómo convive con el método ALOIO (D-0049).
4. **Primera pregunta a responder, antes de construir:** el permiso legal para apuestas en República Dominicana (Kurapika y Cheadle). Puede bloquear la idea o cambiarla a una versión sin dinero real.

## D-0133 (WEB) · 2026-10-31 · OpenViking: no se adopta; tres ajustes pequeños a lo que ya existe
Repositorio `github.com/volcengine/OpenViking`, de Volcano Engine (ByteDance), último commit `012e1f0` del 2026-10-31, unas 41.000 estrellas. Es una **base de contexto para agentes**: guarda en un sistema de archivos propio (`viking://`) los documentos, los recuerdos y las skills de un agente, y el agente los recorre con `ls`, `tree`, `read` y `grep`. Trae complemento de memoria para Claude Code (recuerda antes de cada mensaje y guarda después de cada turno), servidor, bot, aplicación de escritorio y SDK en Python, Rust, Go y TypeScript.

**No se adopta, por cuatro razones:**
1. **Licencia:** el proyecto principal es **AGPL-3.0**, y además su README **prohíbe reescribirlo entero para volver a publicarlo y exige permiso escrito de Volcano Engine para traducir una parte grande del código a otro lenguaje**. Eso cierra también el camino de Desmonte para reconstruirlo en Python (D-0092): solo se toman ideas generales, sin código ni estructura copiada.
2. **Duplica lo que ya existe:** el cerebro con `INDICE.md`, la bitácora, `/cerrar-sesion` y la memoria de Ego en SQLite con búsqueda por palabras, «sin instalar otro programa» (especificación de Ego v1).
3. **Necesita dos modelos de IA más** (uno de embeddings y otro que lea imágenes) para funcionar: más gasto y más piezas, contra el tope de Ego (D-0042) y D-0129 (WEB).
4. **Su instalación recomendada es un `curl … | bash`** que guarda una clave en la carpeta del usuario, y el complemento para Claude Code se mete en cada mensaje y cada turno, igual que Claude-Mem (D-0120 (WEB)). Revisión de seguridad: no se ejecutó nada; solo se leyó el código.

**Se toman tres ideas (solo la idea). Tamaño real, revisado con Gregory el mismo día: OpenViking no trae nada grande; dos de las tres ideas ya existen en parte. Son ajustes pequeños, no un sistema nuevo.**

1. **Agregar los títulos de cada documento a `INDICE.md`.** El primer nivel (una línea por documento) **ya existe** en el índice (D-0083). Lo que falta es un nivel en medio: la lista de títulos de cada documento, para abrir solo la parte que hace falta.
   - **Hoy:** para algo de `DECISIONES.md`, Ego abre el documento entero.
   - **Con el ajuste:** Ego ve en el índice que lo de pagos es D-0099 y abre solo esa parte.
   - **Cómo:** con código, en el mismo `scripts/indice-cerebro.js`, **sin IA**. Solo para documentos largos (decisiones, especificaciones, fichas, planes).
   - **Mejora:** ahorro real en los documentos que más se leen. Prioridad media.
2. **Buscar dentro de una carpeta.** La búsqueda de Ego en SQLite acepta limitarse a una carpeta (un cliente, un proyecto, `estudio/ideas/`).
   - **Hoy:** busca en todo el cerebro; con dos archivos en `clientes/` no se nota.
   - **Con el ajuste:** «¿qué le prometimos a Best Vacations?» busca solo en lo de ese cliente.
   - **Mejora:** sobre todo de **seguridad**: con varios clientes, evita mezclar datos de uno al preparar algo para otro. Cuesta casi nada en SQLite. **Es la más valiosa: dejarla prevista en Ego v1**, aunque hoy se note poco.
   - **Dónde:** Ego; Shoko y Gon con el historial de cada cliente; Kite en `estudio/ideas/` para el radar (D-0125 (WEB)).
3. **Consultar `ERRORES.md` antes de actuar.** La memoria de errores **ya existe**: `ERRORES.md` guarda cada error con su causa y su solución. Lo que falta es usarlo antes de actuar, no solo al iniciar la sesión.
   - **Cómo:** **solo una regla**, sin sistema nuevo: «antes de tocar un servidor, un despliegue o algo que ya falló, busca en `ERRORES.md`».
   - **Dónde:** fichas de Construcción (Kakashi y su equipo).
   - **Mejora:** no se repite un error ya resuelto.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): no directamente. Se revisó contra ALOIO Academy, Kage Bunshin y Domvicio; ninguna tiene una pieza que OpenViking cubra mejor que lo que ya hay.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0132 (WEB) y D-0133 (WEB).
- Especificación de Ego v1, §2.9 (búsqueda): agregar la búsqueda limitada a una carpeta (idea 2).
- `scripts/indice-cerebro.js`: agregar la lista de títulos de los documentos largos (idea 1), sin IA, con su prueba. Komugi lo cuida.
- Fichas: Shoko, Gon y Kite (idea 2); Kakashi y su equipo de Construcción, la regla de consultar `ERRORES.md` antes de actuar (idea 3).
- Ficha de Ging: OpenViking queda como caso de Desmonte **cerrado por licencia** (AGPL más prohibición expresa de reescribir y traducir).
- `ESTADO.md`: anotar Domvicio en las ideas a futuro y la pregunta legal pendiente.
