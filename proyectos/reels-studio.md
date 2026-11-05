# Reels Studio (primer cliente: Best Vacations Tours)

> **Estado al día:** rama `estado-vivo` del cerebro (`proyectos/<proyecto>/`), escrita sola por el proyecto en cada subida (D-0079). Esta ficha guarda solo lo que no cambia.

- **Estado: ACTIVO.** Gregory lo está trabajando ahora mismo (dato del 2026-10-26). Lo que sigue refleja el último vistazo al repositorio (2026-10-24) y puede estar desactualizado; la fuente de verdad es el repositorio del proyecto.
- **Qué es:** app de escritorio que convierte el material de agencias de viajes en reels verticales para pautar en Meta, con plantillas JSON.
- **Cómo lo explica Gregory (2026-10-26):** software hecho a la medida de la necesidad del cliente: una aplicación que **edita sus videos automáticamente** a partir de plantillas construidas a medida de videos **ya catalogados como ganadores**. No es conocimiento de turismo, es automatización de video.
- **Repositorio:** `gregorymorillo15-cloud/bestvacationstours-videoapp` (privado)
- **Etapa cero:** chat de hace ~3 días en Claude (instalación de Hypit, referencias, videos de prueba v1 a v5, voz y tipografía). Lo aprendido pasó al `CLAUDE.md`.
- **Fase del ciclo:** 5 (plan por entregas) con la app aún sin código (`apps/` y `engine/` vacíos). Carril B de videos de prueba: B1 Japón, B2 Inglaterra y Escocia y B4 (Monumentos, Euro Disney, Círculo Imperial) aprobados; la Plantilla 2 quedó **oficial v1.5** el 2026-10-25. Pendientes: B3 (Japón con asesoras, Plantilla 1) y B5 (entrevista, Plantilla 3).
- **Último movimiento visto:** 2026-10-25 17:46, «Euro Disney v4 como referencia».
- **Plan de implementación:** `docs/PLAN_IMPLEMENTACION.md` (fases 0 a 7 más el carril B). Fase 0, base, es la siguiente en código.
- **Memoria:** `CLAUDE.md`, `docs/PLAN_IMPLEMENTACION.md`, `docs/APP_SPEC.md`. No tiene aún bitácora de estado con la plantilla ALOIO: FALTA
- **Siguiente paso:** aprobación de Gregory (títulos por destino); empezar el código de `apps/` y `engine/` según el plan.
- **Bloqueos y pendientes:** licencia de Uni Neue sin confirmar; Mistical Spring es versión demo; las 3 músicas del cliente son covers con derechos, no aptas para pauta.
- **Papel en el portafolio:** caso con cliente real; **no mostrar con nombre sin permiso por escrito**.
- **Método ALOIO:** aplicado el 2026-10-28 desde la PC (bitácora y `docs/PLAN.md`). Fase del ciclo: 6, construcción con pruebas; carril A (la app) en fase 0 sin empezar.

## Del cerebro para la próxima sesión de Reels Studio (2026-11-03)
Pedido «Para el cerebro» del 2026-11-03, hecho en la sesión del cerebro de esa noche (D-0176):
- **Agentes listos** (activos si sus exámenes salieron APROBADO; ver `estudio/fichas/estado-de-construccion.md`): ANBU 2 (Arquitecto), ANBU 7 (Revisor web), ANBU 8 (Base de datos, con `sqlite-patterns`), ANBU 10 (Fallas silenciosas), ANBU 12 (Resolvedor de errores), ANBU 13 (Probador web), Ging y Dwun (Desmonte, para Drift en limpio); ANBU 4 suma `ai-regression-testing`, `eval-harness` y `react-testing`. Razor no se construyó: Drift no pide pruebas de equivalencia.
- **Hallazgos de los exámenes sobre el código del proyecto** (para atender con su ANBU, no se tocó el repositorio):
  1. **Crítico** · `apps/desktop/src/main/project/projectStore.ts`, `updateStage` (líneas 104 a 108): un `catch` vacío crea un «Nuevo Proyecto» si `project.json` no se puede leer (también si está dañado) y `saveProject` lo escribe encima: se pierde el proyecto sin aviso (ANBU 10).
  2. **Alto** · `apps/desktop/src/main/index.ts` línea 23: `sandbox: false` sin motivo escrito; y en las líneas 32 y 33 `shell.openExternal` abre cualquier dirección sin revisar que sea `https:` (ANBU 7; pasa también por ANBU 9).
  3. **Prohibido** · `apps/desktop/package.json` trae la orden `format` con `prettier --write` (CLAUDE.md, sección 5): quitarla o cambiarla por `--check`.
  4. Las pantallas no tienen herramienta de pruebas (ni Playwright ni Vitest): proponerlas con la regla de oro antes de cerrar fases con pantallas (ANBU 13 y ANBU 4).
  5. El protocolo de líneas JSON entre la app y el motor no tiene contrato en `schemas/`, y los modelos de zod y pydantic son copias a mano de los esquemas (ANBU 2).

## Uso real de los agentes (traído al cerebro el 2026-11-05, D-0178)
Paso 2 de Reels Studio, 2026-11-05 en la mañana:
- **ANBU 9** encontró dos fallos de seguridad: desde la ventana se podía cambiar la carpeta de trabajo (`carpetaTrabajo`) con `settings:set` sin pasar por el selector de carpetas del sistema, y el botón «abrir en la PC» (`carpeta:abrir-en-pc`) podía ejecutar un archivo con `shell.openPath` porque no exigía que fuera una carpeta (`isDirectory()`).
- **Kakashi** vio que una importación de tipos en `src/shared/api.ts` apuntaba a `src/main/project/settings.ts` (la parte compartida dependía de la parte principal).
- Los tres se cerraron y se probaron antes de aprobar.
