# Sesión 2026-11-13 09:53

- **Objetivo acordado con Gregory**: cerrar la conexión con la IA (segunda vuelta de los hallazgos de ANBU 10, 9 y 7; sección «IA» de Ajustes; prueba real con Gregory) y, si da tiempo, empezar la lectura del documento del tour. Gregory aún no tiene el material de los 2 videos del cliente.
- **Fase del plan**: carril A, fase 2 (IA).
- **Rama**: se sigue en `trabajo/2026-11-13-0835` (la de la sesión de la mañana, sin unir a `main` a propósito).
- **Duración aproximada**: 2026-11-13, 09:53–…

## Hecho
- Inicio: sin cambios pendientes, nada nuevo en GitHub. Pruebas: motor 180/180, app 594/594 (0 saltadas), tipos sin errores.
- Gregory preguntó si se puede llegar al 60 % hoy: no (faltan ~22 puntos, casi toda la fase 2, y su cierre necesita la clave de Anthropic). Corrección dada: la tarea `AIEngine` no se marca hasta probar con Claude (D-0027), así que cerrar hoy la conexión con NVIDIA sube poco el porcentaje. Gregory eligió seguir con el plan acordado.
- Plan de la sección «IA» de Ajustes: `docs/planes/2026-11-13-ajustes-ia.md`.
- ANBU 4 escribió primero 33 pruebas de la 2.ª vuelta (`iaSegundaVuelta.test.ts`, 30 en rojo) y 31 de Ajustes (`ajustesIA.test.ts`, en rojo).
- Arreglos de la 2.ª vuelta: causa técnica saneada de cada fallo en la consola del main y en el registro (`fallo`); modelo que respondió en registro, costo y resultado; uso a medias = desconocido; reloj que solo avanza (`performance.now`) para tiempos y topes; `detalle` no enumerable; base64 suelto tapado en `sanear`; botón de prueba con `maxTokens` 1000 y pausa de 15 s; registro en memoria con tope de 1000; la ventana ya no lee el ajuste `ia` (`getDesdeVentana`); mensaje de `sin_clave` sin «pausa» (D-0053).
- Sección «IA» de Ajustes: `Ajustes.tsx`, `shared/ajustesIA.ts`, canal `ia:estado`.
- 4 pruebas viejas quedaron en rojo por cambios de diseño aprobados (modelo que respondió, pausa, canal `estado`); las ajustó ANBU 4 con sabotaje visto en rojo, no la sesión principal.
- Formato: el revisor marcó `Marco.tsx` y `app.css` (el «0» que se vio era del filtro, no del revisor: lección E-0036); arreglado con Prettier.
- Verificación: app 658/658 (0 saltadas), `npm run typecheck` 0, formato 0, `npm run build` 0.
- Revisiones de la 2.ª vuelta: ANBU 9 APROBADO (5 bajos), ANBU 7 APROBADO con avisos (9 medios, 3 bajos), ANBU 10 DEVUELTO (1 medio: los fallos de antes de llamar no dejaban causa).
- Gregory decidió D-0054 (tope de 90 s, texto neutro de «falta la clave», «Guardada», NVIDIA rechazada al guardar en la app instalada).
- 3.ª vuelta: ANBU 4 escribió 27 pruebas (`iaTerceraVuelta.test.ts`, 21 en rojo). Arreglado: todo ErrorIA escrito una vez (`yaEscritos`), error raro y aviso del probador escritos, pausa solo tras llegar al servicio, `tiempoMaxMs` 90 s, `claveGuardable`, icono de llave, foco que vuelve, Escape, zona `role="status"` fija, etiqueta visible, resultado borrado al guardar. App 685/685, tipos, formato y build con código 0. ANBU 10: APROBADO.
- Kakashi: APROBADO para guardar en la rama (con `ESTADO.md` al día); sabotaje de la traba de NVIDIA (5 formas, todas en rojo) y sin clave cubiertos; modelo que no existe cubierto por partes. Commit `e2510a6` subido.
- Con el «sí» de Gregory, la clave de NVIDIA se copió de `~/.aloio/nvidia.key` a la caja fuerte de la versión de pruebas (`%APPDATA%/reels-studio-desktop/secrets.enc`) con un programa de un solo uso, sin mostrarla; comprobada al releer y programa borrado.
- **Prueba real de Gregory (2026-11-13): «Funciona. Respondió NVIDIA (modelo mistralai/mistral-large-4-1t-a52b) en 51,1 s.»** Dentro del tope de 90 s (N2: margen de 39 s en esta prueba).
- Gregory: el mensaje de un modelo mal escrito se queda como está por ahora.

## Pendientes de la conexión con la IA (lista de ANBU 10, para no perderla)
- B1: en los fallos que cobran tokens, el registro anota el modelo pedido (hoy NVIDIA cuesta 0).
- B2: «Guardada» aunque la clave no se pueda descifrar (`hasSecret`), mientras la prueba dice que falta.
- B5: la causa técnica solo va a la consola y a un registro en memoria; **el archivo de registro debe existir antes de que la IA trabaje en la app del cliente** (etapa de clasificar).
- N1: la pausa se salta tras `peticion_invalida` o `cancelado` aunque hayan llegado al servicio (4xx, respuesta vacía); decidirla por si hubo llamada real (`estadoHttp` o uso).
- N2: el tope de 90 s puede dar un falso «tardó demasiado» (NVIDIA midió 56–92 s): medirlo en la prueba real.
- N3: si se guarda una clave con una prueba en curso, aparece el resultado de la prueba vieja.
- N4: un error que no sea de la IA saliendo de `pedirJSON` no lo escribe el motor; las etapas futuras deben escribirlo.
- Los 6 bajos de ANBU 10 de la 1.ª vuelta no quedaron escritos y no se pueden reconstruir (lección: anotar siempre la lista completa de una revisión).
- Avisos bajos de ANBU 9: base64 con «-» y «_» o partido en líneas; nombre del modelo del servicio sin tope de largo; rutas con el usuario en errores de guardar clave.
