# Bitácora de errores

Cada error resuelto se anota **en el momento**, con su causa raíz. Leer las lecciones activas al iniciar cada sesión.

## Lecciones activas
_Causas que se han repetido 2 o más veces. Las nueve primeras vienen de los «errores prohibidos» de la bóveda de Obsidian (archivo histórico, con ejemplos de código)._

- **Dexie:** no usar `.where()` ni `orderBy()` sobre un campo sin índice; o se sube la versión del esquema con el índice, o se filtra en memoria tras `.toArray()`.
- **Dexie:** toda tabla que se lea dentro de `db.transaction()` va en su lista, o se lee fuera.
- **Dexie:** `.get([a, b])` con clave compuesta sí funciona (comprobado el 2026-09-21). No «arreglar» ese código.
- **React:** todos los hooks antes de cualquier `return`.
- **React:** dentro de `useLiveQuery` solo consultas; los cambios de estado van en un `useEffect` aparte.
- **Minutos:** un titular que sale no tiene entrada; hay que contar su entrada implícita al inicio.
- **Overlay:** se abre con `window.open()`, nunca con `navigate()` en la misma pestaña.
- **Navegación:** toda página tiene botón Volver; en ventanas abiertas con `window.open()`, `navigate(-1)` no tiene historial.
- **Iconos:** comprobar que el icono de `lucide-react` existe; si no, la pantalla queda en blanco sin aviso.
- **Tarjetas:** comprobar con capturas reales; la negrita sintética de Impact emborrona nombres y números.

## Errores abiertos

- E-0001 · servidor de OBS abierto a la red local.
- E-0002 · faltan `date-fns` y `@date-fns/tz` en `node_modules`.

## Historial

<!-- Añadir entradas nuevas arriba. Siguiente id: E-0004 -->

### E-0003 · 2026-10-21 · resuelto · reconstruido
- **Síntoma**: el cliente se quejó de que algunas jugadas y rebotes no quedaban anotados.
- **Contexto**: anotación rápida en el anotador.
- **Causa raíz**: al registrar una jugada se limpiaba la selección del jugador siguiente que el anotador ya había elegido.
- **Arreglo**: contador de selección (`selectionSeq`) en el estado del partido; incluido en la 2.3.1.
- **Lección**: probar el anotador con selecciones rápidas seguidas, no solo una jugada cada vez.

### E-0002 · 2026-10-23 · abierto
- **Síntoma**: al compilar el instalador 2.3.1 avisó de que faltan `date-fns` y `@date-fns/tz`.
- **Contexto**: son dependencias de `@base-ui/react`. El 2026-10-28 siguen sin estar en `node_modules`.
- **Causa raíz**: FALTA (probablemente una instalación incompleta).
- **Arreglo**: pendiente. Revisar sus fallos conocidos y reinstalar dependencias.
- **Lección**: —

### E-0001 · 2026-10-21 · abierto
- **Síntoma**: el servidor interno que alimenta el overlay de OBS (`electron/main.cjs`, puerto 3737) escucha en toda la red local y sin contraseña.
- **Contexto**: auditoría para el plan del VPS. Comprobado de nuevo el 2026-10-28.
- **Causa raíz**: `server.listen(port)` sin indicar que solo atienda al propio ordenador.
- **Arreglo**: pendiente (fase 0 de la propuesta del VPS). En un pabellón con Wi-Fi compartido, cualquiera conectado podría leer o alterar lo que sale en la transmisión.
- **Lección**: —

<!--
### E-0001 · AAAA-MM-DD · resuelto | abierto
- **Síntoma**: qué se vio.
- **Contexto**: qué se estaba haciendo.
- **Causa raíz**: por qué pasó de verdad.
- **Arreglo**: qué se cambió.
- **Lección**: qué hacer distinto la próxima vez.
-->
