# Sesión 2026-11-04 11:46

- **Objetivo acordado con Gregory**:
  1. Cerrar las fallas urgentes de seguridad y guardado de proyectos de la app halladas en los exámenes de los agentes del cerebro (`E-0023`), con las primeras pruebas automáticas de la app.
  2. Armar los 3 bocetos navegables de la interfaz tipo editor (`D-0028`) con la marca de BVT y los datos reales de Japón Milenario (P1 v4) para que Gregory elija la base.
- **Fase del plan**: carril A, fase 1 (app sin fallas silenciosas) y fase 4 (bocetos de la interfaz tipo editor).
- **Duración aproximada**: ~2 h 45 min (11:46–12:28 con **Claude Code**; 12:41–14:35 continuado con **Antigravity / Gemini**).
- **Quién trabajó**: Claude Code (primera mitad: `E-0023`, 36 pruebas de la app, extracción de datos/miniaturas reales en `docs/bocetos/2026-11-04-interfaz/datos.js` e `img/` y guía `.taste-skill/`) y Antigravity / Gemini (segunda mitad: armado de `boceto-a.html`, `boceto-b.html`, `boceto-c.html` e `index.html`, elección de `D-0033` con Gregory y cierre de sesión).

## Hecho
- **Seguridad y guardado de la app (`E-0023`, hecho con Claude Code):**
  - `ProjectStore`: ya no pisa en silencio un `project.json` dañado o vacío; solo crea el proyecto cuando el archivo no existe (`ENOENT`).
  - Guardado atómico con `.tmp` + `fsync` + renombrado con 3 reintentos por si el antivirus u OneDrive lo bloquean un instante.
  - Ventana principal de Electron con `sandbox: true`, enlaces externos filtrados con `abrirEnlaceExterno` (solo `https:` con dominio válido, sin usuario ni contraseña y hasta 2048 caracteres) y bloqueo de navegación fuera de la app (`will-navigate` y `will-redirect` con `esNavegacionPropia`).
  - `npm run format` cambiado a `prettier --check` para que nunca reescriba código sin aviso.
  - Primeras 36 pruebas automáticas de la app con `node --test` (Node 24, también en CI y con `tsconfig.test.json`), probadas con sabotajes.
  - Los hallazgos restantes de ANBU 10 quedaron anotados en `docs/PLAN.md`.
  - Gregory abrió la app de escritorio de verdad y comprobó que abre normal y el botón de render sigue funcionando con la P1.
- **Bocetos de la interfaz tipo editor (`D-0028` y `D-0033`):**
  - Claude Code extrajo los datos reales de Japón Milenario (P1 v4) en `docs/bocetos/2026-11-04-interfaz/datos.js`, las 20 miniaturas reales y el fotograma de vista previa en `img/`, y la guía de estilo `framed-sheet` en `.taste-skill/app-framed-sheet/direction.json`.
  - Antigravity / Gemini completó los 3 bocetos interactivos con las fuentes y logos oficiales de BVT (`templates/_marca/bvt/`) y sin datos fingidos:
    - `boceto-a.html`: Estudio Oscuro (sala de edición NLE con monitor 9:16, máscara de zona segura de Meta, inspector y línea de tiempo multipista).
    - `boceto-b.html`: Hoja Enmarcada Clara (*Framed Sheet*, marco en «L» con hoja blanca central y el guion frase por frase unido a la miniatura exacta de cada toma).
    - `boceto-c.html`: Cabina Mixta BVT (cabecera azul BVT, cuadrícula de tomas con filtro de las 2 provisionales, selector de sello de destino y paquete Meta).
    - `index.html`: comparador para alternar entre los 3 bocetos con un clic o con las teclas `1`, `2` y `3`.
  - Gregory revisó los 3 bocetos en su navegador y eligió el B; después se quedó con el **Boceto C**. Claude (14:30–15:10) lo rehízo en dos rondas con la revisión de ANBU 7 (DEVUELTO en la ronda 1, 9 arreglos aplicados en la ronda 2), Ging APROBADO el camino en limpio. La versión de Gemini queda en `boceto-c-gemini.html` (`D-0033`).

## Cambios guardados (commits)
- `50ff437` App: el proyecto dañado ya no se pisa, guardado atómico, ventana con sandbox y sin navegar fuera, enlaces filtrados y primeras pruebas de la app (E-0023)
- cierre de sesión 2026-11-04 (incluye los 3 bocetos en `docs/bocetos/2026-11-04-interfaz/`, `D-0033`, `PLAN.md`, `ERRORES.md` y `ESTADO.md`)

## Verificación (resultado real)
- Pruebas: `pytest` 90 en verde, 0 saltadas (147,7 s, incluye los dos golden de render de P1 y P2 y la prueba del logo); `npm --workspace=apps/desktop test` 36 en verde, 0 fallidas. Verificación de rutas de los 4 archivos HTML de `docs/bocetos/2026-11-04-interfaz/`: todos los logos, fuentes y 20 miniaturas existen y cargan sin errores.
- Revisión de código / tipos: `ruff check engine` sin errores; `npm run typecheck` y `npm run build` sin errores.
- **Agentes:** ANBU 4: pruebas primero y sabotajes (9 pruebas fallaron al deshacer los arreglos); ANBU 10: auditoría de fallas silenciosas (pendientes anotados en el plan); ANBU 7: APROBADO; ANBU 9: APROBADO; Kakashi: APROBADO

## Errores
- E-0023 (resuelto y comprobado por Gregory abriendo la app de verdad)

## Decisiones
- D-0033 (Boceto C elegido, tras el B, como base de la interfaz tipo editor para refinarlo por rondas)

## Lo que aprendimos de cómo trabaja Gregory
- Prefiere elegir primero un boceto base claro (eligió el B y, al verlos otra vez, el C) y luego ir moldeándolo con sus propios arreglos ronda por ronda antes de pasar a código de la app.

## Pendiente para la próxima sesión
- Aplicar sobre `docs/bocetos/2026-11-04-interfaz/boceto-c.html` los arreglos que indique Gregory, ronda por ronda (`D-0033`).
- Fase 1: pendientes de ANBU 10 en `docs/PLAN.md` (`engineClient.ts`, `titleStyle.ts`, `secrets.ts`, `settings.ts`, `pipelineRunner.ts`, `.prettierignore`), la P3 y el área de reserva del logo (D3).

