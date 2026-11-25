# Sesión 2026-11-24 10:12

- **Objetivo acordado con Gregory**: paso 9, tramo 1c (el panel y el guardado coinciden), con pruebas de ANBU 4 primero y revisión de ANBU 9, ANBU 10 y Kakashi con el criterio de corte de D-0062; si queda tiempo, el boceto del tramo B para que Gregory lo apruebe. Gregory: «si».
- **Fase del plan**: fase 4 (interfaz), paso 9, tramos 1c y B (`docs/planes/2026-11-23-paso9-panel.md`).
- **Duración aproximada**: de 10:12 a la tarde (con el corte del límite de 5 horas hacia las 13:30).

## Hecho
- Inicio: repositorio limpio y al día con GitHub; 261 pruebas del motor y 1150 de la app en verde; cerebro al día. Ramas viejas `trabajo/2026-11-16-1146` y `trabajo/2026-11-23-1041` ya están dentro de `main` (se pueden borrar).
- **Tramo 1c:** ANBU 4 escribió `apps/desktop/tests/panelYGuardadoCoinciden.test.ts` (52 pruebas, 8784 cambios sobre 8 discos de P1 y P2; el panel acepta 4778 y cada uno se guarda de verdad y se compara campo a campo con lo que muestra el panel). Vista en rojo contra el código anterior al 1a (5 fallos) y con 3 desacuerdos sembrados, en un worktree aparte (E-0056), ya borrado. No encontró desacuerdos nuevos: no hubo cambio de código.
- **Tramo B:** lista `docs/bocetos/2026-11-23-panel-anadidos/LISTA.md` (B1 a B14) escrita antes del boceto `boceto-anadidos.html`, con datos y miniaturas reales de Turquía Icónica P2. Comprobado con capturas de Edge a 1440 px (tres arreglos de maquetación). ANBU 7 lo devolvió (3 altos: la fecha solo dentro del sello con las fechas; la franja naranja es una sola con dos momentos; la fecha y el precio entran juntos y el precio es obligatorio) y lo aprobó en la 2.ª vuelta. Gregory lo aprobó (D-0066).
- Plan y ESTADO al día; los puntos que no abrieron vuelta, copiados enteros (abajo).

## Cambios guardados (commits)
- `2e28978` Tramo B: lista y boceto.
- `97e4445` Pruebas del tramo 1c (ANBU 4).
- `163c28b` Tramo B, vuelta 2: correcciones de ANBU 7.
- `2edbf44` D-0066.
- `de08a57` Plan del paso 9 con las revisiones del 1c y el B.
- Commit de cierre de la documentación (este diario, ESTADO y destinos de Kakashi en el plan).

## Verificación (resultado real)
- Pruebas: `npm test` en `apps/desktop`: 1202 de 1202 en verde, 0 saltadas (comprobado por la sesión y por Kakashi). Motor: 261 en verde al empezar (sin cambios en el motor).
- Revisión de código / tipos: `npm run typecheck` sin errores y Prettier en verde sobre el archivo nuevo (Kakashi). Sin claves ni rutas del usuario en lo nuevo.
- **Agentes:** ANBU 4: prueba del 1c, 2 demostraciones en rojo; ANBU 7: DEVUELTO el boceto (3 altos, 9 medios), APROBADO en 2.ª vuelta; ANBU 9: APROBADO 1c (1 medio, 5 bajos); ANBU 10: APROBADO 1c (3 bajos, 0 desacuerdos en unos 115 000 cambios); Kakashi: APROBADO 1c y el tramo B bien cerrado, DEVUELTA la rama hasta poner al día la documentación (diario, ESTADO, destinos en el plan).

## Puntos que no abrieron vuelta (D-0062), copiados enteros
Destinos de Kakashi: M-1 y B-2 de ANBU 9 → **tramo 2a**; el resto → **«Para el paso 10»**.
- **ANBU 9 M-1 (medio) → tramo 2a:** un `why` del disco con un tabulador (`'Dice\t«Kioto»: templos'`). `cambiarToma` (`cambios.ts:508-510`) conserva la frase heredada sin revisarla y el panel acepta; el guardado (`revisarLoQueSeVe`, `cambiosPermitidos.ts:245-247`) rechaza con «La descripción de la toma no puede llevar saltos de línea ni caracteres invisibles…». La asesora ve un cambio que no se guarda, con un motivo que no entiende. Arreglo: pasar el `why` final por `revisarLoQueSeVe` en `cambiarToma`, o quitar los invisibles de la frase heredada. No abre vuelta porque `why` no sale en el video (solo existe en `engine/reels_engine/models.py:128`).
- **ANBU 9 B-2 → tramo 2a:** lo mismo con una frase heredada de 990 caracteres (el panel limita la descripción a 300; el guardado, el texto entero a 1000). El `why` real más largo hoy: 164.
- **ANBU 9 B-3 → paso 10:** con `media_in = -5` en el disco (`leerEdl.ts:12` lo admite), `cortarToma` (`cambios.ts:551`) solo mira el tope de 3600 y acepta; el guardado rechaza con «entre 0 y 3600». Arreglo: revisar la segunda parte con `revisarEntradaClip`, o rechazar las entradas negativas al leer el plan.
- **ANBU 9 B-1 → paso 10:** los discos de la prueba son solo las dos referencias; faltan discos con valores raros del motor (`why` con tabulador o largo, entrada negativa, encuadre fuera de 0 a 1, tomas sin archivo, foto o «provisional» en la P2).
- **ANBU 9 B-4 → paso 10:** la prueba manda el plan pasado por JSON; el puente de Electron (tramo 6) conserva `undefined` y `-0`. Arreglo: `structuredClone` al llamar a `guardarPlan`, o probarlo en el tramo 6.
- **ANBU 9 B-5 → paso 10:** no se compara el orden de los campos (D-0046). Cosmético.
- **ANBU 10 B1 → paso 10:** mínimo de cobertura de 1 cambio aceptado por función y disco (`panelYGuardadoCoinciden.test.ts:188-200`, `:490`); poner mínimos en lo que toca precio y asesora (p. ej. `moverPrecio` ≥ 50 en las P2 con fecha).
- **ANBU 10 B2 → paso 10:** en la P1 el panel solo acepta 14 de 347 cortes; ninguno junto al precio ni a la asesora. Añadir el disco «P1 sin V2b-2» (comprobado aparte: 0 desacuerdos).
- **ANBU 10 B3 → paso 10:** `intentarGuardar` (`:108-113`) no deja el disco como estaba si el guardado rechaza; hoy no esconde nada.
- **Bajos de ANBU 7 (2.ª vuelta) → tramos 8 y 10 (D-0066):** el texto de «Por qué» del guardado es de ejemplo; las flechas tienen que mover la elección en la lista de videos; el sello pequeño usa letra de 7 a 8 px; en una P2 sin precio el mínimo de 2 s dice «El precio» y debería decir «La fecha» (`cambios.ts` l. 111 y 723).

## Errores
- Ninguno nuevo. El límite de 5 horas cortó a ANBU 9 y ANBU 10 (lección activa de E-0054 y E-0055); se retomaron con SendMessage al reiniciarse, sin darlos por revisados.
- El modo automático siguió encendido: cada agente necesitó repetir la llamada una vez (E-0053), y todos arrancaron al segundo intento.
- La captura de Edge sin ventana a veces no guarda la imagen; repetirla una vez, sin quitar su salida, basta.

## Decisiones
- D-0066 (Gregory aprueba el boceto del tramo B).

## Lo que aprendimos de cómo trabaja Gregory
- Para revisar un boceto le sirve que se le abra directamente en el navegador («¿cómo puedo ver los bocetos?»).
- Un boceto que se le enseña tiene que decir lo que la app hace de verdad: ANBU 7 encontró tres sitios donde no era así, y él habría aprobado eso. Revisar los textos del boceto contra el código antes de enseñárselo.

## Pendiente para la próxima sesión
- Con el «sí» de Gregory, unir `trabajo/2026-11-24-1012` a `main`.
- Gregory: qué nombre ve la asesora para cada video en «Cambiar toma» (antes del tramo 10a).
- Paso 9, tramo 2a (con el M-1 y el B-2 de ANBU 9).
- Borrar las ramas viejas `trabajo/2026-11-16-1146` y `trabajo/2026-11-23-1041` (ya unidas a `main`), si Gregory quiere.

## Segunda parte: tramo 2a (rama `trabajo/2026-11-24-1420`, desde las 14:20)
Gregory pidió seguir con el tramo 2a y dejó la PC trabajando sola: «apruebo todo a partir de ahora sin detenerte nunca». Se sigue el
plan tramo a tramo, con pruebas primero, revisiones y Kakashi; sin instalar nada nuevo ni tocar decisiones que son suyas.

- **Tramo 2a (caracteres y textos):**
  - ANBU 4: pruebas primero (`695c33c`): lista compartida `tests/fixtures/caracteres-prohibidos.json` (la leerá el motor en el tramo 3),
    `edlCambios6.test.ts`, `guardarPlan8.test.ts` y un escenario nuevo en `panelYGuardadoCoinciden.test.ts`. 30 en rojo por la razón
    esperada. Después (`14cc135`) quitó `delete plan.musica.licencia` de dos pruebas viejas que contradecían la fila nueva (mismo caso
    que la lectura 1 de Kakashi en el 1b).
  - Arreglo (`e940548`): `RAROS` y `tieneCaracterProhibido` en `cambios.ts`, las mismas funciones en panel y guardado; motivos
    separados para caracteres, 1000 en total y 300 de descripción; la frase heredada del `why` se limpia y el total pasa por la revisión
    del guardado (cierra M-1 y B-2 del 1c); enlace leído con `new URL()`; con la misma canción la licencia se queda y con el mismo video
    el origen no se borra (en el panel y en el guardado).
  - 1.ª vuelta: ANBU 9 DEVUELTO (M-1 medio: marcas U+20D0–U+20FF que tachan o envuelven el precio, «1⃥999»); ANBU 10 APROBADO con un
    medio sin vuelta (B: vaciar el origen del mismo video se conservaba sin avisar).
  - 2.ª vuelta: pruebas de ANBU 4 (`7b4406d`, 21 en rojo) y arreglo (`4fcb67e`): marcas envolventes, «que nunca se ven» y no asignados;
    vaciar a propósito el origen del mismo video se rechaza; el guardado usa `mismoArchivo`; la frase heredada se parte antes de
    limpiarla; motivo propio cuando la frase llena el tope. ANBU 9 y ANBU 10 APROBADO. 1266 pruebas de la app en verde.
  - Kakashi: APROBADO el 2a (comprobó él mismo el rojo de las dos vueltas, 30 y 21), aceptó las decisiones del constructor y B-6, y
    pasó B-8 = N1 al tramo 2b.
- **Agentes:** ANBU 4: pruebas del 2a en dos vueltas y ajuste de dos pruebas viejas; ANBU 9: DEVUELTO 2a (1 medio), APROBADO en la
  2.ª vuelta (1 bajo nuevo); ANBU 10: APROBADO 2a en las dos vueltas (1 medio sin vuelta en la 1.ª, 2 bajos nuevos en la 2.ª).
- **Error de herramienta (sin número; se repite el aviso de ANBU 4):** al escribir archivos, algunas tildes de comentarios se guardaron
  como códigos `\u00e1` y un `\u` dentro de un script se convirtió en el carácter. Se vio, se arregló con un script que monta los
  códigos por piezas, y se comprobó que no queda ninguno en el código. Lección: tras editar con caracteres especiales, buscar `\u00` y
  caracteres raros sueltos antes del commit.

### Puntos del tramo 2a que no abrieron vuelta (D-0062), copiados enteros
- **ANBU 9 B-8 = ANBU 10 N1 → tramo 2b (Kakashi):** la limpieza de la frase heredada recorta antes de cambiar «: » por espacio: un `why` del disco
  como `":<tab>Kioto: templos"` deja `" Kioto: Gion"` (el guardado lo rechaza con «un texto cambiado no puede empezar ni terminar con
  espacios»), y `"a :<tab>b: x"` deja dos espacios. Arreglo de una línea: tras `.replace(/: /g, ' ')`, `.replace(/ {2,}/g, ' ').trim()`,
  con los dos casos en la prueba del panel y del guardado. Guion: `scratchpad/anbu9-2a/vuelta2.ts`.
- **ANBU 9 B-3 → paso 10:** enlaces que se aceptan: con usuario y contraseña (un usuario y una contraseña escritos delante del sitio, separados por «@»), los que parecen de
  Artlist y van a otro sitio (`https://artlist.io@evil.example/…`), formas raras (`https:///artlist.io/…`, `https://x`, `https://.`,
  `https://127.0.0.1/`) y sitios con letras cirílicas que imitan a las latinas. `esEnlaceConSitio` (`cambios.ts`) solo mira `https:` y
  que haya sitio; el filtro para abrir enlaces (`apps/desktop/src/main/security/externalLinks.ts`, `esEnlaceExternoSeguro`) sí rechaza
  usuario y contraseña: reglas copiadas, no compartidas. Arreglo: mover ese filtro a `shared/`, usarlo en los dos lados y exigir un
  punto en el sitio. Caso: `scratchpad/anbu9-2a/casos.ts`, sección B.
- **ANBU 9 B-6 → aceptado por Kakashi como está; llega al tramo 10a:** con el mismo video o la misma canción, un origen del disco que ya no vale (p. ej. un enlace
  `http://`) no se puede quitar, solo cambiar por uno bueno. La asesora no queda atascada para guardar. Caso: `casos.ts`, sección D.
- **ANBU 9 B-7 → paso 10:** el tope de tres marcas seguidas se esquiva con dos marcas sobre espacios finos (U+200A) repetidos; carga el
  texto de acentos pero no tapa nada. Caso: `casos.ts`, sección A.
- **ANBU 10 N2 → tramo 3:** la regla de «no asignados» (`\p{Cn}`) depende de la versión de Unicode del programa. Hoy panel y guardado
  corren en el mismo; el motor en Python puede llevar otra. La prueba del tramo 3 con el fixture incluye un carácter sin asignar y otro
  asignado hace poco.
- **ANBU 10 C → paso 10:** si el disco no tiene escrito el segundo de inicio de la canción y la asesora vuelve a elegir la misma sin
  cambiar nada, el panel lo toma como 0, lo ve como «otro inicio» y quita el porqué (el guardado coincide). El motor escribe 0.0 por
  defecto (`models.py:89`).
- **ANBU 10 D → tramo 7:** ir de la canción A a la B y volver a la A, guardando cada paso, deja la A sin su licencia (se borra el aviso
  «PENDIENTE… solo prueba interna», que Exportar querrá). Deshacer un cambio de canción, o un cambio de inicio que quitó el porqué, lo
  rechaza el guardado con «solo pueden cambiar … y la música». Ya pasaba antes: `musicaQueNoVale` no recibe lo que hizo la app.
- **ANBU 10 G → paso 10:** el motivo del origen se repite («La fuente, la licencia o el enlace de la toma no son válidos: la licencia
  lleva…»); sugerencia: «La licencia de la toma no vale: lleva…» (habría que ajustar las pruebas antiguas que fijan el comienzo).
- **ANBU 10 H → tramo 2b:** un dato del tour del disco con un carácter que ahora se prohíbe (p. ej. «©️») hace rechazar cualquier
  corrección de ese dato con «caracteres invisibles o especiales», y la asesora ve un «©» normal. Hoy 0 casos en los planes reales.
  Propuesta: ofrecer quitar los invisibles o decir cuál es.
- **Kakashi (bajo nuevo) → paso 10:** la música compara el nombre exacto, sin `mismoArchivo`: elegir «Cancion.mp3» cuando el
  disco dice «cancion.mp3» se trata como otra canción y quita la licencia (el guardado coincide).
- Guiones: `scratchpad/anbu9-2a/` (`casos.ts`, `invisibles.ts`, `vuelta2.ts`) y `scratchpad/anbu10-2a/` (`casos.ts`, `casos2.ts`,
  `barrido.ts`).

## Cierre (2026-11-25 09:56)
- **Verificación (resultado real):** en `main` (con el 2a), `node --test` de la app: 1266 en verde, 0 saltadas; `npm run typecheck` sin
  errores; `npm run build` bien antes de unir. Motor: `pytest engine/tests` 261 de 261 en verde (código de salida 0). En la rama `trabajo/2026-11-24-1535` (2b a medias): 1324
  pruebas, 1281 en verde y 43 en rojo, todas en los tres archivos nuevos de ANBU 4, y 10 errores de tipos solo en esos archivos.
- **Agentes (sesión entera):** ANBU 4: pruebas del 1c (52) y del 2a (dos vueltas), ajuste de dos pruebas viejas, 2b a medias; ANBU 7:
  DEVUELTO boceto B (3 altos, 9 medios), APROBADO en la 2.ª vuelta; ANBU 9: APROBADO 1c (1 medio sin vuelta), DEVUELTO 2a (1 medio),
  APROBADO 2a en la 2.ª; ANBU 10: APROBADO 1c, APROBADO 2a (1 medio sin vuelta) y APROBADO 2a en la 2.ª; Kakashi: APROBADO 1c y la rama
  tras la documentación, APROBADO 2a tras cuatro arreglos de documentación.
- **Errores:** E-0057 (límite de 5 horas, dos veces), E-0058 (las herramientas convierten `\u`; a «Lecciones activas»), E-0059 (la
  copia al cerebro tomó un ejemplo por una clave).
- **Decisiones:** D-0066 (boceto B aprobado), D-0067 (Gregory deja trabajar a la sesión sola).

## Pendiente para la próxima sesión (actualizado al cierre)
- Retomar el tramo 2b en la rama `trabajo/2026-11-24-1535`: que ANBU 4 termine sus pruebas (están a medias) y seguir el tramo.
- Gregory: qué nombre ve la asesora para cada video en «Cambiar toma» (antes del tramo 10a).
- Si la sesión abre con el modo automático encendido, apagarlo (E-0053): cada agente necesitó repetir la llamada una vez.

