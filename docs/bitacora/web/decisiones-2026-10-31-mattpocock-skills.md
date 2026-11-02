# Decisiones de ALOIO del 31 de octubre de 2026: skills de Matt Pocock (D-0130 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0129 (WEB), a las 13:33 del 2026-10-31). Rama `ampliar-agentes`.

## D-0130 (WEB) · 2026-10-31 · mattpocock/skills: no se instala; seis skills o ideas entran por la aduana
Gregory: «sí». Repositorio `github.com/mattpocock/skills`, de Matt Pocock, licencia MIT, commit 4ae2317 del 2026-10-31. Unas 30 skills terminadas (programación y productividad) y 8 en construcción.

**No se instala como plugin:** se actualiza solo y eso choca con D-0049 (las novedades nunca se traen solas). Revisión de seguridad: ningún programa se conecta afuera; el único que maneja claves es la plantilla de `wizard`, que las escribe en `.env`. Lo elegido se copia, se traduce, se adapta al método ALOIO, lleva nota de origen y aviso MIT, y pasa por SkillSpector con la lista de falsas alarmas y la línea roja (D-0094, D-0123 (WEB)).

**Ya cubierto en Gedo Mazo** (no se duplica): `tdd-workflow`, `grill-me`, `systematic-debugging`, `code-review`, `decision-questionnaire`, `deep-research` y `grounded-citations`, `chief-of-staff`, retrospectivas.

**Calidad:** ninguna cifra está medida (regla de oro). La escala de abajo es cualitativa; la real sale de la prueba de 10 casos de D-0129 (WEB). Ninguna baja la calidad si se respetan sus cuidados.

| # | Qué entra | Área y agentes | Cómo estaba | Qué mejora | Calidad | Cuidados |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Glosario del proyecto** (`domain-modeling` y su formato de glosario) | Estudio y método: lo cuida Komugi; lo usan todos; un glosario por proyecto | Komugi tenía asignado un glosario (`context-and-decisions`, ECC) sin escribir, sin formato ni lista de palabras a evitar; los proyectos no tenían el suyo. `voz/` cubre cómo escribe Gregory, no qué significa cada término | Una palabra por cosa, definición de una o dos frases y la lista «evitar» (ejemplo: «Diagnóstico: el servicio de 50 USD. Evitar: auditoría, consulta»), actualizado mientras se conversa. Es la base de la skill de voz y glosario pendiente (D-0116 (WEB)) | Sube algo, sobre todo entre agentes; además ahorra IA (lista 1 de D-0129 (WEB)) | Un glosario viejo enseña la palabra equivocada: Komugi lo revisa en el paquete semanal |
| 2 | **«Explícamelo otra vez»** (`wait-what`) | Ego (Telegram) y Construcción (Claude Code) | La regla de lenguaje llano existe, pero cuando falla Gregory tiene que pedir y explicar qué no entendió | Un comando: el agente repite con contexto, en llano y con el glosario | Trabajo: igual. Comprensión de Gregory antes de aprobar: sube algo. Costo mínimo | En español y con el glosario de ALOIO (el original usa inglés técnico simplificado) |
| 3 | **Asistente paso a paso** (`wizard`) | Construcción (Kakashi lo arma, ANBU 15 lo documenta); Seguridad lo revisa. A futuro, para entregar instalaciones a clientes | Los pasos de la PC llegan en el chat uno a uno (preferencia del 10-30); se copian valores a mano, se reexplica cada vez y una clave puede terminar pegada en la conversación (contra D-0116 (WEB) punto 7) | Se escribe una vez y se repite igual: abre la página, dice qué tocar, pide la clave con escritura oculta, la guarda donde va y muestra cuántos pasos faltan. Primer uso: la llave de GitHub de solo lectura de la fase 1 de Ego | Sube mucho en seguridad y en errores de copiado | Está hecho en bash: la PC de CERTV no tiene WSL; confirmar si tiene Git Bash (FALTA) o pasarlo a PowerShell. Comprobar que `.env` está en `.gitignore` y alinearlo con la bóveda de llaves de Ego (D-0081) |
| 4 | **«¿Se puede deshacer?» y «¿qué toca si sale mal?»** (de la skill `pr`) | Construcción (cierre de fase de Kakashi), Ego (bandeja) y todos los jefes en lo de nivel 1 | El cierre de fase trae su «Terminado significa» y un resumen; no dice si se puede revertir ni qué rompe si falla | Dos líneas fijas en cada pedido de aprobación: puerta de ida y vuelta o de un solo sentido, y hasta dónde llega el daño | Trabajo: igual. Decisiones de Gregory: sube algo | Si el agente duda, se marca «de un solo sentido»; el jefe lo revisa |
| 5 | **Dos ideas de `to-questionnaire`** para mejorar `decision-questionnaire` (no es skill nueva) | Ego (para Yan, el abogado o el contador) y Sakura (antes del diagnóstico, uso nuevo) | Ego ya tiene `decision-questionnaire` (Hermes) | Preguntar solo lo que la otra persona sabe y Gregory no; ordenar de lo más importante a lo menos, porque quizás conteste una sola vez | Sube poco | Cuestionarios cortos: un cliente no termina uno largo |
| 6 | **Buscar fallas difíciles** (`diagnosing-bugs`), por comparar con `systematic-debugging` | Construcción (ANBU 12) | ANBU 12 tiene `systematic-debugging` (headcount), que aún no pasó la aduana; no se comparó línea por línea | Antes de arreglar, una prueba que falla con ese error; luego reducir, probar hipótesis, arreglar y dejar la prueba para que no vuelva | Sube mucho en errores difíciles, si de verdad hace más que la de headcount | Más tiempo e IA (lista 3 de D-0129 (WEB): no se ahorra). Se queda la mejor de las dos o se unen |

**Queda fuera:**
- `setup-pre-commit`: corre Prettier reescribiendo archivos (prohibido en `CLAUDE.md`).
- `handoff` y `claude-handoff`: duplican `/cerrar-sesion`.
- `to-spec`, `to-tickets`, `triage`, `wayfinder`, `implement` e `implement-spec`: duplican el plan por fases del método ALOIO y piden un gestor de tareas.
- `migrate-to-shoehorn` y `scaffold-exercises`: de sus cursos de TypeScript.
- `ask-matt`: índice de sus propias skills.
- Las 8 en construcción (`skills/in-progress/`): todavía cambian.
- `research`, `code-review`, `tdd`, `grill-me`, `grilling`, `retro`, `writing-for-agents`, `codebase-design`, `improve-codebase-architecture` y `prototype`: ya cubiertas o sin ganancia clara frente a lo que hay.

**En reserva:**
- `git-guardrails-claude-code`: bloquea comandos peligrosos de git, pero también el `push` normal. Se mira si Construcción necesita frenos para `reset --hard`, `push --force` o borrar ramas.
- `teach`: pieza de ALOIO Academy (ver abajo).

**¿Sirve a una idea a futuro?** Sí, a **ALOIO Academy**. `teach` enseña en varias sesiones: un archivo con el motivo del alumno, lecciones en HTML, fuentes de confianza («nunca confíes en lo que el modelo cree saber») y registros de lo aprendido para calcular qué enseñar después. Suma a la pieza 3 (rutas de estudio) y a la deseable de memoria de cada alumno. No cubre la pieza en falta (validez de los títulos). Anotado en `estudio/ideas/aloio-academy.md`.

**Para aplicar en VS Code:**
- `gedo-mazo/ORIGEN.md`: agregar `mattpocock/skills` (MIT, commit 4ae2317) y su aviso de licencia en `gedo-mazo/licencias/`.
- Escribir en `gedo-mazo/borradores/` las adaptaciones: `estudio-y-metodo:glosario` (con la skill de voz y glosario de D-0116 (WEB)), `estudio-y-metodo:explicamelo-otra-vez`, `construccion:asistente-paso-a-paso` (versión para Windows) y `construccion:buscar-fallas-dificiles` (después de comparar con `systematic-debugging`). Con `allowed-tools` en el encabezado (D-0123 (WEB)) y por la aduana.
- `gedo-mazo/skills/ego/decision-questionnaire/`: agregar las dos ideas del punto 5 (vuelve a pasar por la aduana).
- Especificación de Ego v1 y formato de la bandeja: las dos líneas del punto 4 en cada pedido de nivel 1.
- Fichas: Komugi (glosario), Ego y Kakashi (puntos 2 y 4), Kakashi y ANBU 15 (punto 3), ANBU 12 (punto 6), Sakura (punto 5).
- Confirmar en la PC de CERTV si hay Git Bash.
- `gedo-mazo/reserva.md`: copiar las filas nuevas de `gedo-mazo/borradores/web-2026-10-31/reserva-web.md`.
