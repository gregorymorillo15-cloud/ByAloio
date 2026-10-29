# Historia de construcción

Cómo se construyó J-ROD, fase por fase. Sirve para que Gregory revise en el futuro cómo lo hizo y para la metodología y el portafolio. Se reconstruyó el 2026-10-28 al aplicar el método y se completa al cerrar cada fase.

**Fuentes usadas:** historial de cambios de git (2026-04-18 a 2026-10-28); dos conversaciones guardadas de Claude Code en la PC (2026-09-18/21 y 2026-10-21/23); la bóveda de Obsidian del proyecto (`Basket/MEmoria dle proyecto con obsidean/`, archivo histórico); `CAMBIOS-2026-09-15.md` (archivo histórico). Las conversaciones de abril y mayo no están guardadas en la PC. La copia completa, sin capturas, secretos ni datos de contacto, está en el repositorio privado `aloio-historial` (`j-rod/conversaciones/`) desde el 2026-10-28 y se actualiza en cada cierre de sesión.

## Etapa cero
- **Fechas:** antes del 2026-04-18. FALTA: no hay registro de chats de claude.ai.
- **Dónde:** la especificación de esa época es `CONTEXTO_PROYECTO.md` de la bóveda de Obsidian.
- **Qué se decidió:** app para un solo usuario, sin servidor, con base local; el overlay como función estrella; las estadísticas se recalculan desde cero a partir de las jugadas (D-0011).

## Fase · Base, overlays y exportación
- **Fechas:** 2026-04-18 a 2026-04-21.
- **Qué se construyó:** base de datos, motor de estadísticas, reloj y pantallas de juego; overlays ESPN, FIBA y NBA con partículas y catálogo de temas; exportación a PDF y tarjetas para Instagram; publicación automática en Instagram; PWA; panel de broadcast y play-by-play.
- **Decisiones que marcaron el camino:** D-0011.
- **Errores importantes y lección:** los «errores prohibidos» de Dexie y React (ver Lecciones activas de `ERRORES.md`).
- **Qué se aprendió para el método:** sin pruebas automáticas, las lecciones quedaron solo como lista escrita.

## Fase · Aplicación de escritorio
- **Fechas:** 2026-04-27 a 2026-04-28.
- **Qué se construyó:** Electron, empaquetado, icono, firma digital y overlay de OBS servido desde la propia app. El certificado quedó fuera de git.

## Fase · Mapa de tiros y calendarios
- **Fechas:** 2026-05-08.
- **Qué se construyó:** mapa de tiros, auditoría de posesiones, arreglos del overlay y exportación de calendarios.

## Fase · Versión 2.3: robustez y correcciones del cliente
- **Fechas:** 2026-09-15 a 2026-09-21 (subida a GitHub el 2026-10-20).
- **Qué se construyó:** equipos reutilizables entre eventos (Dexie v4) y sustituciones arrastrando; fichas de jugador en el overlay y faltas técnicas al entrenador; borrado que conserva la historia; sistema de respaldos `.jrod` tras la pérdida de datos de un cliente; recuperación de tres partidos del torneo DGA 2026 desde planillas PDF y tarjetas de Instagram; lobby de módulos; correcciones del cliente; auditoría completa (los logos pesaban demasiado y el overlay no recibía datos en la app instalada); retirada del PWA; datos movidos a `Documentos\J-ROD\datos`.
- **Decisiones que marcaron el camino:** D-0006, D-0007, D-0008, D-0009, D-0010.
- **Errores importantes y lección:** la pérdida de datos al limpiar temporales mostró que los datos no pueden vivir en carpetas del sistema; la regla falsa sobre `.get()` con clave compuesta mostró que una regla sin comprobar hace desconfiar del código sano.
- **Qué se aprendió para el método:** la memoria vivía en Obsidian, fuera del repositorio, y los cambios de septiembre tardaron un mes en llegar a GitHub.

## Fase · Versión 2.3.1
- **Fechas:** 2026-10-21 a 2026-10-23.
- **Qué se construyó:** arreglo de jugadas y rebotes perdidos; tarjetas de Instagram en fondo claro y legibles para personas mayores; simulador de partidos solo para desarrollo; instalador 2.3.1 firmado. Gregory planteó la expansión al VPS (D-0005).
- **Decisiones que marcaron el camino:** D-0005.
- **Errores importantes y lección:** E-0003.
- **Qué se aprendió para el método:** el plan del VPS quedó solo en la memoria privada de Claude Code y no en el proyecto; por eso no aparecía al revisar el repositorio.

## Fase · Método ALOIO v1
- **Fechas:** 2026-10-27 a 2026-10-28.
- **Qué se hizo:** llegó el kit del método; se unió la 2.3.1 a `main`; se creó la bitácora, el plan, las reglas y el arranque automático; se retiró GSD. El proyecto queda en expansión, con el plan por definir.
- **Decisiones que marcaron el camino:** D-0001, D-0002, D-0003, D-0004.
