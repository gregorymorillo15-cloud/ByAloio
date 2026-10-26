# Plan de J-ROD (reconstruido del historial)

## Hecho
| Fecha | Qué |
| --- | --- |
| 2026-04-19 | Motor de estadísticas, reloj, pantallas de juego, overlays ESPN, FIBA y NBA, temas, exportación a PDF y tarjetas para Instagram |
| 2026-04-20 | Publicación automática en Instagram y configuración PWA (Fases 14 y 15) |
| 2026-04-21 | Panel de broadcast y módulo play-by-play |
| 2026-04-27/28 | Electron, empaquetado, icono y firma digital |
| 2026-05-08 | Mapa de tiros, auditoría de posesiones y calendarios |
| 2026-09-15 | Equipos reutilizables entre eventos (migración Dexie v4), borrado en cascada, sustituciones por arrastre |
| 2026-10-20 | Versión 2.3: módulos, respaldos `.jrod`, exportación y overlay |

## Siguiente
FALTA. Propuesta: definir con Gregory el objetivo de la versión 2.4 y escribir su plan por entregas con criterio de «terminado».

## Deuda conocida
- Sin pruebas automáticas.
- Carpeta `electron/` con varios archivos de arranque (`main.cjs`, `main.mjs`, `main.ts`): decidir cuál es el vigente.
