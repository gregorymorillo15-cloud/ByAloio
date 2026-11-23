# Sesión 2026-11-23 09:23

- **Objetivo acordado con Gregory**: relanzar ANBU 9 y ANBU 10 sobre la cuarta vuelta del paso 8; arreglar los dos avisos medios de ANBU 5 (M1 y M2); Kakashi y, con el «sí» de Gregory, unir el paso 8 a `main`. Gregory: «okey».
- **Fase del plan**: fase 4 (interfaz), pasos 8 y 9. Ramas `trabajo/2026-11-16-1146` (paso 8, unida a `main`) y `trabajo/2026-11-23-1041` (plan del paso 9).
- **Después de unir el paso 8, Gregory:** «seguimos con el paso 9»; luego, «cuando Kakashi termine de aprobar el plan cierra la sesión, y lo ejecutaremos en la próxima».
- **Duración aproximada**: 2026-11-23, de 09:23 a 12:45 (corte de un agente por el límite de uso a las ~12:10, E-0055).

## Hecho
- Inicio: sin cambios sin guardar, nada nuevo en GitHub, cerebro al día. Pruebas: app 1035 en verde, motor 241 en verde.
- Relanzados ANBU 9 y ANBU 10 sobre la cuarta vuelta (E-0054): los dos DEVUELTO.
- Gregory pidió que se le explicara mejor la decisión («no entiendo la decisión que tengo que tomar»); con ejemplos contestó: acepta el criterio de corte, deja cambiar las salidas con segunda franja y confirma que el largo cuenta los espacios (D-0062).
- Quinta vuelta (pruebas de ANBU 4 primero, vistas fallar): M1 y M2 de ANBU 5 en el motor; ANBU 10 M1, ANBU 9 M1 y M2 y las salidas en la app.
- ANBU 5, ANBU 9 y ANBU 10 APROBADO la quinta vuelta. Kakashi: código bien, devolvió solo la documentación; puestos al día el plan del paso 8 (cuarta y quinta vuelta y la lista entera «Para el paso 9»), `docs/PLAN.md` y `ESTADO.md`.
- Kakashi APROBADO; con el «sí» de Gregory, **paso 8 unido a `main`** (`bb69993`) y subido. Borrar la rama unida lo bloqueó el modo automático.
- D-0063: Gregory pidió que se le explicara con un ejemplo; eligió que el panel avise al cambiar unas salidas que no se ven.
- **Paso 9:** rama `trabajo/2026-11-23-1041`. ANBU 1 escribió el plan (`docs/planes/2026-11-23-paso9-panel.md`); Gregory aceptó las nueve recomendaciones (D-0064). Kakashi lo DEVOLVIÓ con 14 correcciones (partir los tramos 1, 2 y 10; guardar bloqueado mientras «Probar video» crea ese video; boceto con estados y avisos; B3, B4, B6 y B7 de la primera revisión de ANBU 10 recuperados de la conversación del 18); ANBU 1 las hizo (cortado una vez por el límite de uso, E-0055, y retomado) y Kakashi lo APROBÓ con tres retoques de texto, hechos en la sesión. Sin código del paso 9.

## Cambios guardados (commits)
- `2cecf59` Paso 8, quinta vuelta: pruebas primero de M1 y M2 de ANBU 5 (ANBU 4)
- `c1b7aaa` Paso 8, quinta vuelta: el motor revisa los textos del tour al empezar el render y el aviso concuerda (y D-0062)
- `e65758c` Paso 8, quinta vuelta: pruebas primero de ANBU 9 M1 y M2, ANBU 10 M1 y las salidas de D-0062 (ANBU 4)
- `9343439` Paso 8, quinta vuelta: guardar con tomas sin video, ninguna parte vaciada, precio nunca sobre la asesora y salidas siempre cambiables
- `db6b8b7` y `efdece2` documentación de la quinta vuelta; `bb69993` unión del paso 8 a `main`; bitácora y D-0063 en `main`
- `78d1510` Paso 9: plan por tramos (ANBU 1) y D-0064
- Cierre de sesión 2026-11-23 (plan del paso 9 corregido, E-0055, bitácora)

## Verificación (resultado real)
- Pruebas: `npm test` (app) 1059 de 1059 en verde, 0 saltadas; `pytest engine/tests` 261 en verde. Antes del arreglo fallaban 76 del motor y 19 de la app, las nuevas o ajustadas.
- Revisión de código / tipos: `npm run typecheck` código 0; `formatoNuevo.mjs` sin avisos (tras formatear `guardarPlan5.test.ts`); `ruff check engine` sin avisos; `npm run build` código 0. mypy, sin instalar.
- **Agentes:** ANBU 9: DEVUELTO (cuarta vuelta: 2 medios y 12 bajos); ANBU 10: DEVUELTO (cuarta vuelta: 2 medios y 10 bajos); ANBU 4: escribió las pruebas de la quinta vuelta (motor y app); ANBU 5: APROBADO con avisos (motor, quinta vuelta); ANBU 9: APROBADO (quinta vuelta, 4 bajos); ANBU 10: APROBADO (quinta vuelta, 8 bajos); Kakashi: DEVUELTO (solo documentación) y APROBADO (unir a `main`); ANBU 1: escribió el plan del paso 9 y sus 14 correcciones; Kakashi: DEVUELTO (plan del paso 9, 14 correcciones) y APROBADO (2.ª revisión, 3 retoques de texto)

## Errores
- E-0053 otra vez: todos los agentes de la sesión se rechazaron la primera vez con el modo automático encendido; arrancaron al repetir la llamada una vez.
- E-0055 (nuevo, subido a «Lecciones activas» con E-0054): ANBU 1 cortado por el límite de 5 horas; retomado con SendMessage.

## Decisiones
- D-0062, D-0063, D-0064

## Lo que aprendimos de cómo trabaja Gregory
- Si una pregunta lleva nombres técnicos («D-0061», «vueltas», «criterio»), no la puede contestar: hay que explicarle qué cambia para la asesora o para el anuncio, con un ejemplo, y darle opciones cerradas.
- Contestó «okey» al objetivo sin contestar las preguntas pendientes: un «okey» no responde a las decisiones; se vuelven a preguntar aparte.
- Con muchas preguntas a la vez (las nueve del paso 9), prefiere aceptar las recomendaciones de golpe si cada una va explicada en una línea con su recomendación.
- Decide cuándo cerrar: pidió parar cuando el plan estuviera aprobado y ejecutar en la próxima sesión.

## Pendiente para la próxima sesión
- El paso 8 quedó unido a `main` (`bb69993`) y subido, con el «sí» de Gregory. Queda en GitHub la rama `trabajo/2026-11-16-1146`, ya unida: borrarla si Gregory quiere (el modo automático no lo dejó).
- Paso 9: seguir `docs/planes/2026-11-23-paso9-panel.md` desde el tramo 1a, en una rama nueva desde `main`; el boceto del tramo B se puede hacer a la vez y lo aprueba Gregory antes de los tramos 8 a 10.
- Al abrir: apagar el modo automático (E-0053).

## Hallazgos de la cuarta vuelta (`1a9cae7..257ac86`), copiados enteros
Clasificados con el criterio de D-0062. Guiones de ataque en la carpeta temporal de la sesión (`scratchpad/ataque/` de ANBU 9 y `scratchpad/anbu10v4/` de ANBU 10); pueden borrarse.

**Abren la quinta vuelta (cumplen el criterio):**
- **ANBU 10 M1 (regresión de la cuarta vuelta):** `cambiosPermitidos.ts:109-111` y `:284-285` revisan entrada, encuadre, «falta el archivo» e inicio de la canción en TODAS las tomas y en la música, también en lo que no cambió. Con una toma sin video en el plan (caso normal), cambiar el precio: el panel dice bien y el guardado lo rechaza con «falta el archivo de una toma». Arreglo: revisar cada número solo si cambió frente a la toma del disco de la que sale; «falta el archivo» solo si alguna toma de origen tenía archivo; inicio de la canción solo si cambió frente a `enDisco.musica`.
- **ANBU 9 M1:** vaciar `shots` de una parte de voz en off la convierte en «La asesora a cámara» (`cambiosPermitidos.ts:74` `p.shots ?? []`; `tomasQueNoValen` 188-219 no mira la parte que se queda sin tomas; vista `vista.ts:386-389`, motor `compose.py:97-100`). Se cuela si el plan del disco ya tenía un problema de voz sin imagen (se «mueve»). Arreglo: tratar una parte de la P1 sin tomas como toma de la asesora implícita, o rechazar con ASESORA si `delDisco.tomas.length > 0 && grupo.tomas.length === 0`.
- **ANBU 9 M2 = ANBU 10 B1:** al guardar, mover el precio no exige la regla 11 (precio nunca sobre la asesora) como `moverPrecio` (`cambios.ts:772-774`); `momentoQueNoVale` (`cambiosPermitidos.ts:221-231`) solo llama a `revisarMomentoPrecio`. Con el precio del disco ya sobre la asesora, moverlo a 3,7/4,5/5/5,5 se guarda. Arreglo: meter en `revisarMomentoPrecio` (P1) `revisarCalidadEdl(plan).precioSobreFootage.ok` con el mismo motivo que `moverPrecio`.
- **Cambio de Gregory (D-0062):** cambiar las ciudades de salida vale aunque haya segunda franja propia (quitar `SIN_SALIDAS` de `cambios.ts:638` y su uso en el guardado).

**Van al paso 9 (no cumplen el criterio):**
- ANBU 10 M2 (medio): una toma de foto pasa a «video» sin cambiar su `.jpg` (`cambiosPermitidos.ts:101-105`); el guardado lo acepta y la regla 6 da bien; el motor P2 la dibuja como foto (`shots.py:52`). Arreglo: si el tipo pasó de foto a video, exigir `revisarNombreArchivo(toma.media, 'video')`.
- ANBU 10 B2: P2 con `precio_en_sello: false`, el guardado deja mover la fecha (el panel no). Decidir la regla.
- ANBU 10 B3 = ANBU 9 B4: el momento del precio y la fecha se revisan redondeados al fotograma pero se guardan sin redondear (`cambios.ts:693-705`, `721-727`).
- ANBU 10 B4: quitar V1-19 y mover el precio a 33,68 sale bien en el panel y el guardado dice «se juntaron dos tomas donde entra la fecha». Decidir si la fecha cae en un corte y aplicarlo igual en `moverPrecio` y `quitarToma`.
- ANBU 10 B5: tope total de 1000 caracteres: si la frase dicha ya ocupa 800, el panel acepta una descripción de 250 y el guardado la rechaza con un mensaje que no es verdad («ni pasar de 300») (`cambios.ts:438`).
- ANBU 10 B6: se puede quitar «provisional» sin volver a elegir el video (`cambiosPermitidos.ts:50`). ANBU 9 B6: y se puede poner. Permitir solo igual o quitar al cambiar el video.
- ANBU 10 B7: `codigo()` en `guardarPlan.ts:47-49`, `119-121`, `146-149` da «error» para todo; registrar `err.name` y cambiar «Vuelve a intentarlo» por «si vuelve a pasar, avisa».
- ANBU 10 B8: barrera del motor tarde → **arreglado hoy** (`c1b7aaa`, M1 de ANBU 5).
- ANBU 10 B9: añadir tomas a una parte solo de la asesora se rechaza con el mensaje de «cambio de tipo» y no con el de la asesora (`cambiosPermitidos.ts:103-105`).
- ANBU 10 B10 = ANBU 9 B5: el guardado deja mover un corte cualquiera y que la segunda parte «salte» del clip; tiempos fuera del fotograma (`cambiosPermitidos.ts:200-216`).
- ANBU 10 B11: si cambia el video de una toma, la descripción del clip anterior se puede quedar (`cambiosPermitidos.ts:114-118`); leído, no corrido.
- ANBU 9 B1: caracteres que no se ven y no son de formato pasan en los textos (U+3164, U+115F, U+FFA0, U+2800, U+034F, U+FE0F, U+E000, U+FFFC, acentos combinados en serie, U+0336 tacha el precio); «vacío» se mira con `trim()` (`cambios.ts:85`, `607-640`).
- ANBU 9 B2: una mitad de carácter suelta (U+D800) se guarda y el render cae con `UnicodeEncodeError` (`compose_p2.py:93`, `compose.py:137`). Arreglo: `isWellFormed()` en la app y U+D800–U+DFFF en la barrera del motor.
- ANBU 9 B3: nombre hecho solo de acentos combinados → división por cero en `p2_ass.py:91` (`getlength` da 0). Lo resuelve B1; en el motor, parar si el largo es ≤ 0.
- ANBU 9 B7: la licencia de la música se puede borrar sin cambiar la canción, en el guardado (`cambiosPermitidos.ts:297-299`) y en el panel (`cambios.ts:788-793`); con Japón P2 desaparece el aviso «PENDIENTE… solo prueba interna». En las tomas, borrar fuente/licencia/enlace también se deja (la vista dice «Sin anotar»).
- ANBU 9 B8: `enlace = 'https://'` a secas vale (`cambios.ts:388`); leerlo con `new URL()` y exigir dominio.
- ANBU 9 B9: una licencia inventada sobre el mismo video se guarda; límite ya documentado (`guardarPlan4.test.ts:608`).
- ANBU 9 B10: en la P2, una toma de video puede usar el archivo de la cámara de la asesora (`cambiosPermitidos.ts:135-137`, `cambios.ts:438`); hoy teórico.
- ANBU 9 B11: 20 000 tomas tardan 1,0 s y 40 000, 3,7 s en el proceso principal; tope de tomas antes de revisar (p. ej. el doble de las del disco más 50).
- ANBU 9 B12: cambiar solo el inicio de la canción da «los cambios no coinciden con el video…»; motivo concreto (`cambiosPermitidos.ts:296-299`).
- ANBU 5 (aviso, decide Kakashi): el motor no rechaza los demás caracteres de control (nulo, tabulador) en un plan escrito a mano.
- ANBU 4 (nota): en la P2, `departures` se revisa aunque `franja2` la reemplace y no se dibuje.

## Hallazgos de la quinta vuelta, copiados enteros
**ANBU 5 (motor, `c5091c8..c1b7aaa`): APROBADO con avisos.** 261 pruebas del motor en verde, `ruff check` limpio, mypy sin instalar. Para el paso 9:
- B1: el aviso dice «En el nombre del tour hay el signo {»; lo natural es «hay un signo {» y «una barra invertida (\\)» (`ass_base.py:9-10` y `:27`; cambiar también la tabla `NOMBRE_DE_LA_MARCA` y los casos de `test_el_mensaje_concuerda_con_el_dato`, test :197-201).
- B2: `_espiar_revision` y `_marcar_constante` (`test_textos_tour_motor.py:271-306`) recorren `sys.modules`: dependen de qué módulos estén cargados, y si salta el límite de 60 s el hilo sigue vivo. Opcional: parchear solo los módulos conocidos.
- Nota: `revisar_textos_tour(tour: dict, …)` sin parámetros; `dict[str, object]` cuando se instale mypy.
- Dato: `ruff format --check engine` reformatearía 45 de 47 archivos (todo el motor, anterior a este cambio).

**ANBU 9 (app, `c5091c8..9343439`): APROBADO.** 1059 pruebas en verde, tipos limpios; sus guiones de la cuarta vuelta confirman arreglados su M1 y su M2 (P1). Guiones nuevos `scratchpad/v5/g/s12.mts` y `s13.mts`. Para el paso 9 (todos bajos):
- B-1: un número fuera de tope del disco (entrada del clip, encuadre) se copia a una toma vecina que lo pisa, aunque tenga otro video, o se conserva al cambiar el video (`cambiosPermitidos.ts:163-170`). Arreglo: saltar la revisión solo si alguna toma del disco tiene el mismo video y el mismo número.
- B-2: una toma con video puede quedarse sin él si pisa un poco a una toma del disco sin video; arreglar una toma en el mismo guardado esconde que otra perdió el suyo (`cambiosPermitidos.ts:173`). Arreglo: aceptar sin archivo solo si la toma conserva un borde de una toma del disco sin archivo.
- B-3 (anterior a esta vuelta, teórico): en la P2, mover la fecha y el precio no exige la regla 11 si el disco ya los tenía sobre una toma de la asesora (`cambios.ts:681-699`); los comentarios de `cambios.ts:720-721` y `cambiosPermitidos.ts:24` prometen más de lo que se comprueba en la P2. Arreglo: la regla 11 al final de `revisarMomentoPrecio` para las dos plantillas, con prueba P2.
- B-4: «sale de» se decide con una millonésima de segundo (`EPSILON`, `cambiosPermitidos.ts:128-129`, `:228`); los cortes usan medio fotograma. Pedir al menos medio fotograma, o aplicar B-1 y B-2.
- Nota: una toma que pisa a la asesora menos que `EPSILON` se guarda (no se ve; ya pasaba antes).

**ANBU 10 (app y motor, `c5091c8..9343439`): APROBADO.** 1059 de la app y 261 del motor en verde; su M1, el M1 y el M2 de ANBU 9 y las salidas de D-0062 comprobados con sus guiones; el aviso del motor comprobado con el motor de verdad (para en el 2 %, sin crear nada en la carpeta). Guiones en `scratchpad/anbu10v5/`. Para el paso 9 (todos bajos):
- B1: el motor revisa siete textos de la P2 aunque el video no los dibuje (fechas largas sin `fecha_en`, precio con `precio_en_sello: false`, salidas con segunda franja) y pide «corrígelo en el panel», pero el panel no deja corregirlos («Este video no muestra la fecha»): ese video no se puede crear (`p2_ass.py:71`, `compose_p2.py:68` frente a `cambios.ts:630-635`). Ya pasaba antes. Arreglo: que el motor revise solo lo que dibuja, o que el panel deje cambiar un dato oculto que no pasaba sus reglas.
- B2 = ANBU 9 B-3: en la P2, mover la fecha no exige la regla 11 (`cambios.ts:681-698`); teórico hoy (ninguna P2 trae tomas de la asesora). Kakashi decide si sube a medio. El comentario de `moverPrecio` («incluye la regla 11») no vale para la P2.
- B3 ≈ ANBU 9 B-2: mover 0,1 s el corte entre una toma sin video y la de al lado permite borrarle el archivo a la de al lado (`cambiosPermitidos.ts:173`). Arreglo: aceptar sin archivo solo si a la toma del disco en ese mismo lugar ya le faltaba, o si sale de quitar otra.
- B4: cortar una toma que entra cerca del segundo 3600: el panel acepta y el guardado rechaza con un número que la asesora no escribió (`cambios.ts:521-525` frente a `cambiosPermitidos.ts:163-166`).
- B5: vaciar una parte de voz en off da el mensaje de la toma de la asesora (`cambiosPermitidos.ts:207`); mensaje propio, p. ej. «una parte del video se quedó sin tomas: saldría la asesora a cámara».
- B6: con segunda franja, cambiar las salidas da bien y no se ven (D-0062). Gregory decide si el panel avisa sin rechazar.
- B7 = ANBU 5 B1: «hay el signo {».
- B8: «No se puede guardar el plan…: No se puede poner el precio ahí. …» (dos veces «No se puede», y mayúscula tras los dos puntos) (`cambios.ts:723`, `guardarPlan.ts:59`, `:143`).
- Ya anotado: la barrera del motor deja pasar nulo, tabulador y U+2028 (aviso de ANBU 5).
- De paso: el panel rechaza volver a elegir la misma canción de Japón con otro inicio porque está fuera de la carpeta del video (ANBU 9 B12).
