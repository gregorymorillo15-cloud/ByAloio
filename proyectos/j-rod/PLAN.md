# Plan de J-ROD

Cada fase termina solo cuando se cumple su **«Terminado significa»**. No se empieza una fase sin cerrar la anterior, salvo que Gregory lo autorice. Una tarea se marca `[x]` solo cuando su prueba pasó.

Proyecto de cliente: las fases nuevas se agruparán por cobro cuando se defina el plan de la expansión.

## Hecho (reconstruido del historial)

Estas fases se hicieron antes del método y no tenían «Terminado significa». Se marcan como cerradas porque el cliente usa la app y funciona. El detalle está en `docs/bitacora/historia.md`.

- [x] **Base** (2026-04-18/19): base de datos, motor de estadísticas, reloj y pantallas de juego.
- [x] **Overlays** (2026-04-19/21): overlays ESPN, FIBA y NBA, temas, panel de broadcast y play-by-play.
- [x] **Exportación** (2026-04-19/20): PDF, tarjetas para Instagram y publicación automática (fases 13 y 14 de la bóveda).
- [x] **Escritorio** (2026-04-27/28): Electron, empaquetado, icono y firma digital (fase 16 de la bóveda).
- [x] **Mapa de tiros y calendarios** (2026-05-08): mapa de tiros, auditoría de posesiones y exportación de calendarios.
- [x] **Versión 2.3** (septiembre, subida el 2026-10-20): equipos reutilizables (Dexie v4), borrado que conserva la historia, respaldos `.jrod`, datos fuera de AppData, lobby de módulos, retirada del PWA, correcciones del cliente.
- [x] **Versión 2.3.1** (2026-10-21/23): jugadas y rebotes que se perdían, tarjetas legibles en fondo claro, instalador firmado.

## Siguiente

### Fase 1 · Red mínima de pruebas automáticas
Propuesta para antes de la expansión: hoy no hay ninguna prueba, y la expansión cambia cómo se guardan los datos.
- [ ] Elegir la herramienta de pruebas (con revisión de fallos conocidos antes de instalar).
- [ ] Pruebas del motor de estadísticas: puntos, rebotes, minutos y faltas de un partido simulado.
- [ ] Prueba de respaldo: exportar e importar un `.jrod` sin perder nada.
- [ ] Prueba de borrado: borrar un evento conserva equipos, jugadores y estadísticas.

**Terminado significa**: `npm test` corre esas pruebas y pasan; un cambio que rompa el cálculo de puntos o los respaldos hace fallar al menos una.

### Expansión · pendiente de definir el plan de implementación
Gregory decide el plan, el orden y los hitos de cobro. Hasta entonces nada de esto está aprobado.

**Lo que incluye la expansión:**
- Deportes del lobby que faltan: Fútbol, Volley y Softball (hoy muestran «en desarrollo»).
- Sistema de ALOIO en el VPS que el cliente ya compró: web pública de consulta de estadísticas en vivo, transmisiones en vivo de YouTube, datos en la nube y actualizaciones automáticas de la app.

**Requisitos ya conversados con Gregory (2026-10-21):**
- Una sola organización vende el servicio a varias ligas, así que hace falta un nivel «Liga» por encima de Evento.
- Hasta unos 20 técnicos con portátiles cubren unos 20 partidos a la vez. Cada partido lo anota un solo ordenador.
- Varios canales de YouTube (hoy uno), preparado desde el comienzo para varios. La web muestra el directo de cada partido automáticamente.
- La app sigue anotando sin internet y envía los datos al volver la conexión. La nube pasa a ser la copia principal.
- Cuentas de administrador y de técnico; el técnico solo anota los partidos que tiene asignados; cada portátil tiene una llave que se puede anular.
- Actualizar la app desde el VPS sin enviar instaladores y sin perder datos, y nunca con un partido abierto.

**Propuesta de fases del VPS (2026-10-21, sin aprobar):**
0. Cerrar el servidor de OBS a la red local (E-0001).
1. VPS seguro y actualizaciones automáticas.
2. Ligas, cuentas, códigos únicos en lugar de numeración local, migración de los datos actuales y sincronización (la más grande).
3. Web pública en vivo.
4. YouTube con varios canales.

## Ideas para después (no comprometidas)
- Overlays de OBS: usan una fuente no instalada y caen a una letra muy gruesa.
- PDF: separar rebotes ofensivos y defensivos.
- Anotador: la fila del jugador solo muestra puntos y faltas.
- Pasar a fondo claro las tarjetas que siguen oscuras (Resultado, Jugador, % de Campo, Matchup y fichas).
- Quitar los arranques sobrantes de Electron (`electron/main.mjs` y `electron/main.ts`).
