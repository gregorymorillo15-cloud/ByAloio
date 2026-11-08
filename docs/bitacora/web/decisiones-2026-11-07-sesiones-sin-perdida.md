# Decisiones de ALOIO del 7 de noviembre de 2026: sesiones sin pérdida (D-0192 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`, commit `5a1052b`; última de la PC D-0186; última de la web D-0191 (WEB), del logo, subida en esta misma sesión).

## D-0192 (WEB) · 2026-11-07 · Sesiones sin pérdida: ESTADO corto sin borrar nada, cierre ligero, contexto y herramienta en el diario, Gemini en su rama
Gregory pidió revisar en el repositorio cómo abre y cierra las sesiones. La revisión (diarios del 30-oct al 5-nov, `ESTADO.md`, los dos comandos y el historial de `main`) dio:

- **Bien:** todas las sesiones de la PC se cerraron; diario con secciones fijas y resultados reales; errores con causa de fondo y lecciones activas; revisores independientes; rama por sesión que solo entra a `main` si pasa (el código devuelto de los pasos 7 a 9 nunca llegó a `main`).
- **A corregir:** (1) `ESTADO.md` tiene 179 líneas y se contradice («el 6 escrito, en revisión» cuando el paso 6 se cerró el 5-nov; «decisiones D-0001 a D-0175» cuando van por D-0186), y el arranque lo muestra entero en cada sesión; (2) sesiones con muchos temas en un solo diario (el 5-nov: 3 objetivos que terminaron en unos 11); (3) pendientes que se arrastran sin orden; (4) decisiones de la web acumuladas; (5) dos ramas `trabajo/…` abiertas con parte del mismo código; (6) el cambio entre Claude y Gemini es el punto más frágil (D-0178, D-0184, E-0047, E-0048).

Gregory explicó que alarga las sesiones a propósito (trabaja desde la PC del trabajo y aprovecha el tiempo y el cupo que le queda) y que, cuando se acaba el límite, sigue en Gemini y alterna. Eso se respeta: lo que se corrige es que el trabajo no se mezcle ni se pierda. Gregory: «Nítido. Vale, me parece bien».

### 1. ESTADO corto, moviendo sin borrar
1. **Copiar primero:** el `docs/bitacora/ESTADO.md` actual se copia **completo** a un archivo nuevo, `docs/bitacora/estado-detalle.md` (el inventario «Qué funciona hoy», lo hecho por sesión y lo histórico).
2. **Reescribir `ESTADO.md` corto** (unas 40 líneas):
   - las líneas de cabecera **con sus nombres exactos**: Proyecto, Repositorio, Tipo, Agente del proyecto, Fase del ciclo, Fase del plan, Semáforo, **Esperando del cliente** y **Próximo cobro**. Las dos últimas las lee Ego (`central/ego/status_file.py`), y si cambian de nombre Ego dice FALTA;
   - **Lo próximo** (máximo 3, en orden) y **En espera** (lo demás, con el motivo);
   - Bloqueos, Decisiones pendientes de Gregory, Errores abiertos y **Ramas abiertas** (cada `trabajo/…` o `gemini/…` sin unir, con qué contiene y qué falta para unirla);
   - un enlace: «El detalle está en `estado-detalle.md`».
3. **Comprobar que no se perdió nada** con un programa pequeño (por ejemplo `scripts/comprobar-estado.js`, con su prueba): toda línea con texto del ESTADO viejo (el de `git show HEAD:docs/bitacora/ESTADO.md`) tiene que estar en el ESTADO nuevo, en `estado-detalle.md` o en la lista de correcciones. Si falta una, no se guarda. Mostrarle a Gregory el resultado en una línea: «179 líneas: N en ESTADO, M en el detalle, K corregidas, 0 perdidas».
4. **Corregir las contradicciones** al mover (el paso 6 de la fase 2 está hecho, rango real de decisiones, Kakashi activo desde el 2026-11-03) y anotarlas una por una en el diario de esa sesión.
5. **Desde entonces:** `/cerrar-sesion` paso 7 reescribe solo el ESTADO corto; lo que deja de estar vigente pasa a `estado-detalle.md` (o a `historia.md` si se cerró una fase), nunca se borra. Antes de guardar, el agente revisa que el ESTADO no contradiga el diario de la sesión.
6. **Plantilla del kit** (`estudio/metodo-aloio/plantillas/bitacora/ESTADO.md`): las mismas secciones (Lo próximo, En espera, Ramas abiertas) y el archivo `estado-detalle.md` vacío, para todos los proyectos.

**Qué cambia:** el arranque muestra unas 40 líneas en vez de 179 (menos contexto gastado al empezar) y la sesión nueva no se encuentra con datos viejos mezclados con los actuales. La memoria de fondo no cambia de lugar: sigue en `DECISIONES.md`, `ERRORES.md`, los diarios, `historia.md` y git.

### 2. Cierre ligero al cambiar de tema
Cuando dentro de una misma sesión se pasa a otro tema grande (otro objetivo, otro paso del plan, otro proyecto), antes de empezarlo:
- commit de lo hecho en la rama de la sesión;
- un bloque en el diario, que se va escribiendo durante la sesión: `### Tema N: <nombre>`, con lo hecho, la verificación real y lo pendiente.

No se corre el cierre completo; sigue la misma sesión. Al cerrar de verdad, `/cerrar-sesion` usa esos bloques. Así, una sesión larga y aprovechada deja cada tema separado y fácil de retomar. Se escribe en `/iniciar-sesion` (nuevo paso 8) y en la plantilla del diario.

### 3. Dos líneas nuevas en el diario
En `docs/bitacora/sesiones/_PLANTILLA.md`, debajo de «Duración aproximada»:
- `- **Herramienta**: Claude Code / Gemini (Antigravity o CLI) / Codex / claude.ai (web)` (si se alternó, cuál hizo qué).
- `- **Contexto al cerrar**: N mil tokens (P % de la ventana)` (lo da `/context` o el aviso de `scripts/contexto.js`; si no hay dato, FALTA). Sirve para ver si el tope de 350 mil (D-0169 (WEB)) se cumple de verdad.

### 4. Gemini y otras herramientas
1. **Rama propia:** el trabajo hecho con Gemini (u otra herramienta que no sea Claude Code) va siempre a una rama `gemini/AAAA-MM-DD-HHMM` y **nunca entra a `main`** sin que Claude lo revise con los ANBU que toquen y Kakashi lo apruebe (lo que se hizo a mano en D-0184 pasa a ser regla).
2. **Mismo cierre:** la herramienta hace los pasos de `.claude/commands/cerrar-sesion.md` a mano, con su diario en la misma plantilla y la línea «Herramienta». No marca tareas como hechas ni une ramas: eso lo hace Claude después de revisar.
3. **Al volver a Claude:** `/iniciar-sesion` paso 2 ya revisa lo que cambió la otra herramienta (D-0178); se suma revisar si hay ramas `gemini/…` sin revisar y proponer su revisión como primer objetivo.
4. Se escribe en `AGENTS.md` (Gemini lo carga desde `GEMINI.md`) y en su plantilla del kit.

### 5. Ramas abiertas a la vista
`trabajo/2026-11-05-1518` (pasos 7 a 9, tercera vuelta) y `trabajo/2026-11-05-pasos-7-9` (respaldo de reglas, D-0181) siguen abiertas con parte del mismo código. Van en «Ramas abiertas» del ESTADO corto. Al trabajar cualquiera de las dos, primero se decide si el respaldo de reglas pasa a la rama del 05-1518 o a una propia, para que no queden dos copias del código de los pasos 7 a 9.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): a ALOIO Academy (D-0168 (WEB)), como parte del método que se enseña, y al kit que se entrega a los clientes.

**Para aplicar en VS Code** (en una rama de sesión, con revisión de Kakashi antes de unir a `main`):
- `docs/bitacora/DECISIONES.md`: copiar D-0191 (WEB) y D-0192 (WEB).
- Punto 1: crear `docs/bitacora/estado-detalle.md`, el programa de comprobación con su prueba, y reescribir `ESTADO.md` corto; mostrarle a Gregory la línea de la comprobación y las contradicciones corregidas.
- `.claude/commands/cerrar-sesion.md`, paso 7: ESTADO corto, mover y no borrar, revisar contradicciones; paso 5: usar los bloques de tema del diario.
- `.claude/commands/iniciar-sesion.md`: nuevo paso 8 (cierre ligero al cambiar de tema); paso 2: buscar ramas `gemini/…` sin revisar.
- `docs/bitacora/sesiones/_PLANTILLA.md`: líneas «Herramienta» y «Contexto al cerrar» y bloques `### Tema N`.
- `AGENTS.md`: punto 4 (rama `gemini/…` y mismo cierre).
- Kit del método: las mismas plantillas y comandos en `estudio/metodo-aloio/plantillas/`, versión 6 en `KIT-VERSION` y `regularizar/v6.md` para todos los proyectos que usan el kit (los de la tabla «PROYECTOS EN VIVO» del arranque).
- Marcar D-0187 a D-0192 en la tabla de `docs/bitacora/web/LEEME.md` al pasarlas.
