# Estado del proyecto J-ROD

_Última actualización: 2026-10-26 · reconstruido a partir del historial de git y del código; pendiente de confirmar por Gregory._

## Fase actual
Versión **2.3.0** (aplicación «J-ROD by Aloio»). Fase del ciclo ALOIO: FALTA

## Qué funciona (según el código y los cambios registrados)
- Estadísticas de baloncesto en vivo: reloj, motor de estadísticas, pantallas de juego, mapa de tiros y auditoría de posesiones.
- Panel de control de broadcast y overlays para OBS (estilos ESPN, FIBA y NBA) con relay local.
- Exportación a PDF, tarjetas para Instagram y calendarios; publicación automática en Instagram (Fases 14 y 15 del historial).
- Módulo de equipos reutilizables entre eventos; un jugador en varios equipos; sustituciones arrastrando.
- Respaldos `.jrod`.
- Instalador de escritorio para Windows (Electron) con firma digital.

## Cómo trabajar en local
- `npm run dev` (web) · `npm run electron:dev` (escritorio) · `npm run build` · `npm run lint`.
- Stack: React, Vite, TypeScript, Dexie (base local), Zustand, Tailwind, Electron.
- El certificado de firma (`cert.pfx`) está fuera de git; no se sube.

## A medias
FALTA

## Próximos pasos
FALTA (Gregory define)

## Bloqueos
FALTA

## Pruebas
No hay archivos de pruebas automáticas en el repositorio. Riesgo: cambios sin red de seguridad.
