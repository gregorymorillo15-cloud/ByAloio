# Estado del proyecto

_Última actualización: 2026-10-28 16:25 · por: cierre de la sesión de Claude Code que aplicó el método ALOIO v1_

- **Proyecto:** J-ROD («J-ROD by Aloio»), estadísticas de baloncesto en vivo con overlays para OBS
- **Repositorio:** `gregorymorillo15-cloud/j-rod`
- **Tipo:** cliente · Juan Alberto Rodríguez · Juanalbertordriguez06@hotmail.com
- **Agente del proyecto:** no aplica (proyecto de cliente)
- **Fase del ciclo ALOIO (0 a 8):** Basket está en 8, entregado y en uso. La expansión vuelve a la etapa cero (fases 0 a 5): falta definir su plan de implementación.
- **Fase del plan (`docs/PLAN.md`):** Expansión · pendiente de definir el plan de implementación (0 %)
- **Semáforo:** amarillo. La app funciona y el cliente la usa, pero la expansión está parada hasta que se defina su plan.
- **Próximo cobro (solo clientes):** FALTA (los hitos de cobro de la expansión se fijan junto con su plan)

## Qué funciona hoy
El cliente usa la app en sus torneos y funciona. Versión **2.3.1**.
- Estadísticas de baloncesto en vivo: reloj, motor de estadísticas, anotador, mapa de tiros y auditoría de posesiones.
- Panel de broadcast y overlays para OBS (estilos ESPN, FIBA y NBA, nueve temas), con fichas de jugador.
- Exportación a PDF, tarjetas para Instagram (en fondo claro y legibles desde la 2.3.1) y calendarios; publicación automática en Instagram.
- Equipos reutilizables entre eventos; un jugador en varios equipos; sustituciones arrastrando.
- Lobby de módulos: Basket activo; Fútbol, Volley y Softball con pantalla «en desarrollo».
- Datos en `Documentos\J-ROD\datos` (no se borran al limpiar temporales), respaldos `.jrod` y respaldo al cerrar.
- Instalador de Windows (Electron) firmado: `J-ROD by Aloio Setup 2.3.1.exe`.

## Qué se hizo desde la última revisión
- 2026-10-21: arreglo de jugadas y rebotes que se perdían; tarjetas de Instagram legibles; simulador de partidos para pruebas.
- 2026-10-23: instalador 2.3.1 compilado y firmado.
- 2026-10-28: rama de la 2.3.1 unida a `main`; método ALOIO v1 aplicado; GSD retirado de la carpeta `Basket` (D-0045 del cerebro); cliente confirmado; conversaciones copiadas a `aloio-historial`, que se repite en cada cierre (D-0012).

## Próximos pasos
1. Definir con Gregory el plan de implementación de la expansión: deportes pendientes del lobby y sistema de ALOIO en el VPS (web de consulta, transmisiones, nube, actualizaciones automáticas). Hay una propuesta de fases del 2026-10-21 en `docs/PLAN.md`, sin aprobar.
2. Antes de construir la expansión, una red mínima de pruebas automáticas.
3. Cerrar el servidor de OBS a la red local (E-0001), con o sin VPS.

## Bloqueos
- La expansión espera que Gregory defina su plan de implementación.

## Decisiones pendientes de Gregory
- Plan, orden y alcance de la expansión (qué deporte primero; qué parte del VPS primero).
- Proveedor y dominio del VPS (el cliente ya lo compró; datos no registrados aquí).
- Hitos de cobro de la expansión.
- Confirmar que el instalador 2.3.1 se entregó al cliente.

## Riesgos y errores abiertos
- E-0001: el servidor de OBS escucha en toda la red local, sin contraseña.
- E-0002: faltan `date-fns` y `@date-fns/tz` en `node_modules`.
- La revisión de código (`npm run lint`) ya falla: 41 errores y 4 avisos de forma, anteriores al método. No rompen la app.
- Deuda heredada de la bóveda de Obsidian (2026-09-18, sin volver a comprobar): borrar un equipo deja plantillas y partidos huérfanos; los minutos jugados no se recalculan tras una sustitución hasta la siguiente jugada; gestión de plantillas triplicada en tres pantallas; selector de los 9 temas de overlay copiado en cuatro archivos.

## Pruebas
- No hay pruebas automáticas. `npm run build` pasa (2026-10-28). `npm run lint` falla con 45 avisos previos.

## Gasto en IA del mes
- FALTA (no se mide)

## Dónde está todo
- Plan: `docs/PLAN.md`
- Especificación: no hay especificación formal; la más completa es `CONTEXTO_PROYECTO.md` de la bóveda de Obsidian (archivo histórico, fuera del repositorio)
- Historia: `docs/bitacora/historia.md`
- Conversaciones completas (limpias): repositorio privado `aloio-historial`, carpeta `j-rod/`; se actualiza en cada cierre de sesión
- Cambios de septiembre: `CAMBIOS-2026-09-15.md` (archivo histórico)
