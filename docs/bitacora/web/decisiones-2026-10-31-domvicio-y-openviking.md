# Decisiones de ALOIO del 31 de octubre de 2026: Domvicio y OpenViking (D-0132 (WEB) y D-0133 (WEB))

Tomadas en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Números elegidos después de revisar el repositorio (última de VS Code D-0115, última de la web D-0131 (WEB), a las 20:15 del 2026-10-31). Rama `ampliar-agentes`.

## D-0132 (WEB) · 2026-10-31 · Domvicio entra a las ideas a futuro, con Claude Code Game Studios como primera pieza
Gregory: «Otra idea que he tenido siempre es Domvicio. Una plataforma de apuestas con juegos tradicionales dominicanos de mesa. Ya había avanzado algo.» Y después: «es una idea a futuro, y esto nos servirá, así que guárdalo en el cerebro».

1. **Ficha nueva:** `estudio/ideas/domvicio.md`, y una fila en la tabla de `estudio/ideas/LEEME.md`.
2. **El avance anterior no apareció.** Se buscó en el cerebro (las cuatro ramas), en los seis repositorios de GitHub, en Google Drive, en los documentos del proyecto de claude.ai y en los chats anteriores. Queda como FALTA hasta que Gregory lo traiga.
3. **Primera pieza encontrada: Claude Code Game Studios** (`github.com/Donchitos/Claude-Code-Game-Studios`, MIT). Es una plantilla que convierte Claude Code en un estudio de videojuegos: 49 agentes en tres niveles, 74 skills por fase, 15 hooks y 62 plantillas, con un ajuste de cuánta documentación se exige. Sirve como método para construir los juegos. **No trae apuestas, pagos ni mesas en tiempo real.** No se instala ahora; cuando Domvicio arranque, pasa por SkillSpector (D-0094) y se revisa cómo convive con el método ALOIO (D-0049).
4. **Primera pregunta a responder, antes de construir:** el permiso legal para apuestas en República Dominicana (Kurapika y Cheadle). Puede bloquear la idea o cambiarla a una versión sin dinero real.

## D-0133 (WEB) · 2026-10-31 · OpenViking: no se adopta; tres ideas para la memoria de Ego y para Komugi
Repositorio `github.com/volcengine/OpenViking`, de Volcano Engine (ByteDance), último commit `012e1f0` del 2026-10-31, unas 41.000 estrellas. Es una **base de contexto para agentes**: guarda en un sistema de archivos propio (`viking://`) los documentos, los recuerdos y las skills de un agente, y el agente los recorre con `ls`, `tree`, `read` y `grep`. Trae complemento de memoria para Claude Code (recuerda antes de cada mensaje y guarda después de cada turno), servidor, bot, aplicación de escritorio y SDK en Python, Rust, Go y TypeScript.

**No se adopta, por cuatro razones:**
1. **Licencia:** el proyecto principal es **AGPL-3.0**, y además su README **prohíbe reescribirlo entero para volver a publicarlo y exige permiso escrito de Volcano Engine para traducir una parte grande del código a otro lenguaje**. Eso cierra también el camino de Desmonte para reconstruirlo en Python (D-0092): solo se toman ideas generales, sin código ni estructura copiada.
2. **Duplica lo que ya existe:** el cerebro con `INDICE.md`, la bitácora, `/cerrar-sesion` y la memoria de Ego en SQLite con búsqueda por palabras, «sin instalar otro programa» (especificación de Ego v1).
3. **Necesita dos modelos de IA más** (uno de embeddings y otro que lea imágenes) para funcionar: más gasto y más piezas, contra el tope de Ego (D-0042) y D-0129 (WEB).
4. **Su instalación recomendada es un `curl … | bash`** que guarda una clave en la carpeta del usuario, y el complemento para Claude Code se mete en cada mensaje y cada turno, igual que Claude-Mem (D-0120 (WEB)). Revisión de seguridad: no se ejecutó nada; solo se leyó el código.

**Se toman tres ideas (solo la idea), para la memoria de Ego v1 y para Komugi:**
1. **Tres niveles de lectura para cada documento del cerebro:** una frase (qué es), un resumen (lo principal) y el documento completo. Ego y los agentes leen primero la frase, después el resumen y abren el completo solo si hace falta.
   - **Dónde:** Komugi genera la frase y el resumen de cada documento al actualizar `INDICE.md` (D-0083); Ego los usa al buscar en el cerebro. Completa la búsqueda en tres pasos de D-0120 (WEB), que es para recuerdos; esta es para documentos.
   - **Mejora:** gasta menos IA y responde más rápido, porque casi nunca abre un documento entero.
2. **Buscar dentro de una carpeta, no en todo el cerebro.** Cada búsqueda puede limitarse a una carpeta (un cliente, un proyecto, `estudio/ideas/`).
   - **Dónde:** Ego, cuando la pregunta es de un cliente o un proyecto («¿qué le prometimos a Best Vacations?» busca solo en `clientes/best-vacations/`); Shoko y Gon con el historial de cada cliente; Kite en `estudio/ideas/` para el radar (D-0125 (WEB)).
   - **Mejora:** menos resultados que no vienen al caso y menos riesgo de mezclar datos de un cliente con otro.
3. **Memoria de experiencias:** al terminar una tarea con varios pasos (o al arreglar una falla), el agente guarda en una línea qué hizo, qué falló y cómo se arregló, con la firma del error. Antes de una tarea parecida, la busca y la usa como consejo, sin pasar por encima de lo que diga Gregory ni de lo que muestren las herramientas en ese momento.
   - **Dónde:** Construcción (Kakashi y su equipo) antes de tocar código o servidores; Ego al planear encargos. Encaja con `ERRORES.md` y con el tipo «error arreglado» de D-0120 (WEB), punto 3.
   - **Mejora:** no se repite el mismo error ni la misma investigación dos veces.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): no directamente. Se revisó contra ALOIO Academy, Kage Bunshin y Domvicio; ninguna tiene una pieza que OpenViking cubra mejor que lo que ya hay.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0132 (WEB) y D-0133 (WEB).
- Especificación de Ego v1, memoria: agregar las ideas 1 y 2 junto con las de D-0120 (WEB).
- Fichas: Komugi (idea 1), Shoko, Gon y Kite (idea 2), Kakashi y Construcción (idea 3).
- Ficha de Ging: OpenViking queda como caso de Desmonte **cerrado por licencia** (AGPL más prohibición expresa de reescribir y traducir).
- `ESTADO.md`: anotar Domvicio en las ideas a futuro y la pregunta legal pendiente.
