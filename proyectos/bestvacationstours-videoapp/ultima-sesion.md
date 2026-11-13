# Sesión 2026-11-13 09:53

- **Objetivo acordado con Gregory**: cerrar la conexión con la IA (2.ª vuelta de los hallazgos de ANBU 10, 9 y 7, sección «IA» de Ajustes y prueba real con Gregory) y, si daba tiempo, empezar la lectura del documento del tour. Gregory aún no tiene el material de los 2 videos del cliente.
- **Fase del plan**: carril A, fase 2 (IA): tarea «`AIEngine` con adaptador de Claude y salida validada».
- **Duración aproximada**: 2026-11-13, 09:53–12:45 (Claude Code, Opus 5.5). Rama: `trabajo/2026-11-13-0835` (la de la mañana, sin unir a propósito).

## Hecho
- Inicio: sin cambios pendientes, nada nuevo en GitHub; motor 180/180, app 594/594, tipos sin errores.
- Gregory preguntó si se llega al 60 % hoy: no (faltan ~22 puntos y el cierre de la fase 2 necesita la clave de Anthropic). Se le corrigió una estimación (E-0042): la tarea `AIEngine` no se marca hasta probar con Claude (D-0027).
- Plan de la sección «IA» de Ajustes: `docs/planes/2026-11-13-ajustes-ia.md`.
- 2.ª vuelta (pruebas primero de ANBU 4: 33 + 31): causa técnica saneada de cada fallo; modelo que respondió; uso a medias = desconocido; reloj que solo avanza; `detalle` no enumerable; base64 suelto tapado; botón de prueba con `maxTokens` 1000 y pausa; registro en memoria con tope; la ventana no lee el ajuste `ia`; texto de `sin_clave`; canal `ia:estado`; pantalla `Ajustes.tsx`.
- Gregory decidió D-0054 (tope de 90 s, texto neutro de «falta la clave», «Guardada», NVIDIA rechazada al guardar en la app instalada).
- 3.ª vuelta (27 pruebas de ANBU 4): todo fallo escrito una vez (también antes de llamar), pausa solo tras llegar al servicio, `tiempoMaxMs`, `claveGuardable`, icono de llave, foco, Escape, zona `role="status"` fija, resultado borrado al guardar.
- Kakashi: APROBADO para guardar en la rama (sabotaje de la traba de NVIDIA en 5 formas, todas en rojo).
- Con el «sí» de Gregory, la clave de NVIDIA se copió de `~/.aloio/nvidia.key` a la caja fuerte de la versión de pruebas sin mostrarla (programa de un solo uso, borrado).
- **Prueba real de Gregory: «Funciona. Respondió NVIDIA (modelo mistralai/mistral-large-4-1t-a52b) en 51,1 s.»**
- Revisión doble (santa-method): 1.ª ronda devuelta por la pausa (4.ª vuelta: `llamadasHechas` y filtro `modeloValido`, 25 pruebas); 2.ª ronda devuelta por E-0044. Gregory eligió cerrar y arreglarlo en la próxima (D-0055).
- Limpieza: copia de sabotaje de Kakashi borrada (enlace a `node_modules` quitado antes). Queda un archivo suelto suyo, sin claves, en `C:\Users\lramirez\AppData\Local\Programs\Git\tmp_ai_index.bak` (Gregory puede borrarlo a mano).

## Cambios guardados (commits)
- Rama `trabajo/2026-11-13-0835`: `e2510a6` (2.ª y 3.ª vuelta y Ajustes), `e78b9dd` (4.ª vuelta), y el cierre de sesión 2026-11-13. `main` no cambia (D-0055).

## Verificación (resultado real)
- Pruebas: app 710 de 710, 0 saltadas (`npm --workspace apps/desktop run test`, código 0); motor 180 de 180 (`pytest engine/tests`, código 0).
- Revisión de código / tipos: `ruff check engine`, `npm run typecheck`, `npm --workspace apps/desktop run format` y `npm run build`, todos con código 0 (mirado del programa, no del filtro: E-0041). Prueba real de Gregory con la app abierta: bien (51,1 s).
- **Agentes:** ANBU 4: escribió las pruebas (116 nuevas en 4 vueltas) y ajustó 16 viejas por cambios aprobados, con sabotaje (no revisa); ANBU 9: APROBADO (5 bajos); ANBU 7: APROBADO (9 medios y 3 bajos, arreglados en la 3.ª vuelta); ANBU 10: DEVUELTO (1 hallazgo medio); ANBU 10: APROBADO (3.ª vuelta, 4 bajos); Kakashi: APROBADO (guardar en la rama; unir, condicionado); ANBU 9 revisión doble A (Opus): DEVUELTO (1 hallazgo medio); ANBU 9 revisión doble B (Sonnet): APROBADO (1 medio y 1 bajo, no bloqueantes); ANBU 9 revisión doble 2.ª ronda A (Opus): APROBADO (3 bajos); ANBU 9 revisión doble 2.ª ronda B (Sonnet): DEVUELTO (1 hallazgo medio, E-0044)

## Errores
- E-0040, E-0041, E-0042 y E-0043 (resueltos); E-0044 (abierto).

## Decisiones
- D-0054, D-0055.

## Lo que aprendimos de cómo trabaja Gregory
- Pregunta por metas de avance («¿qué tan posible es llegar a un 60 % hoy?») y acepta bien una respuesta honesta y una corrección a tiempo.
- Elige las opciones recomendadas cuando se le explica qué se sacrifica; delega lo operativo («hazlo tú así como dices») pero quiere la prueba real en sus manos.
- Ante la 2.ª devolución prefiere cerrar con orden antes que forzar la unión.

## Pendiente para la próxima sesión
1. **E-0044 primero**: `secrets:set` con mensaje fijo y detalle saneado a la consola; prueba de ANBU 4 que fuerce un fallo de escritura; revisión doble con revisores nuevos (uno Opus, otro Sonnet); si los dos aprueban, compilar (E-0038) y unir a `main` con el «sí» de Gregory.
2. Los 2 videos del cliente, en cuanto llegue el material.
3. Fase 2: lectura del documento del tour (texto con herramientas, D-0052) y el archivo de registro de la IA (B5) antes de la etapa de clasificar.

## Pendientes bajos de la conexión con la IA (listas completas, E-0040)
- ANBU 10: B1 (en los fallos que cobran tokens, el registro anota el modelo pedido); B2 («Guardada» aunque la clave no se pueda descifrar, `hasSecret`); B5 (la causa técnica solo va a la consola y a un registro en memoria: **el archivo de registro debe existir antes de la etapa de clasificar**); N2 (el tope de 90 s puede dar un falso «tardó demasiado»: en la prueba real tardó 51,1 s); N3 (si se guarda una clave con una prueba en curso, aparece el resultado viejo); N4 (un error que no sea de la IA saliendo de `pedirJSON` no lo escribe el motor). N1 quedó arreglado en la 4.ª vuelta.
- Los 6 bajos de ANBU 10 de la 1.ª vuelta no se pueden reconstruir (E-0040).
- ANBU 9 (2.ª vuelta): base64 con «-» y «_» o partido en líneas; `secrets:set` acepta «nvidia» en la app instalada (arreglado, D-0054); rutas con el usuario en errores de guardar clave (= E-0044); el texto de error del servicio va a la consola saneado (si algún día se guarda en archivo, escribir solo el código).
- Revisión doble: O1 respuesta del servicio sin tope de tamaño (`http.ts`, `respuesta.text()`); O3 con esquemas `strict` de zod, los nombres de campo que invente el modelo llegarían a la consola (tenerlo en cuenta en la etapa de clasificar); la pantalla puede leer `carpetaTrabajo`, con el usuario en la ruta (anterior a este cambio); los errores de un canal de Electron se escriben en la consola sin `sanear` (hoy no exponen nada).
- Kakashi: el modelo mal escrito muestra «La app armó mal el pedido…» y no hay prueba de punta a punta con el botón (Gregory: se queda así, D-0055).
- ANBU 7 (bajos): el formulario de la clave queda debajo de la fila, no dentro.
