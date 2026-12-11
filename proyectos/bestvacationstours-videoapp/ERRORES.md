# Bitácora de errores

Cada error resuelto se anota **en el momento**, con su causa raíz. Las lecciones activas se leen al iniciar cada sesión.

Los errores E-0001 a E-0010 se **reconstruyeron** el 2026-10-28 a partir de las conversaciones y la memoria del proyecto.

## Lecciones activas
_Causas que se han repetido 2 o más veces._

- **Retomar una sesión que no se cerró fiándose de lo escrito** (2026-11-04 con Gemini, E-0031 y E-0046). Un agente cortado sin informe se relanza con el mismo encargo. Al abrir, `git status` y lo que cambió en la bitácora mandan sobre `ESTADO.md`; lo que esté sin guardar se reconstruye y se pregunta antes de tocarlo.
- **Cambiar más de lo que Gregory pidió daña lo aprobado** (E-0006, E-0007 y E-0043). En cada ronda se cambia solo lo pedido, sobre la última versión aprobada, y se conserva el ritmo de la plantilla. En código: formato solo a los archivos tocados y `git status` antes de cada commit.
- **La prueba también puede ser la equivocada** (E-0033 y E-0039). Si una prueba pasa antes del arreglo o se cuelga, se revisa primero la prueba; la corrige ANBU 4 sin debilitarla y con sabotaje visto en rojo. Toda prueba con promesas manejadas a mano lleva su propio límite de tiempo.
- **Buscar footage «de banco» en lugar del estilo del cliente** (E-0008, rechazado dos veces). Siempre celular vertical, calle, gente y vivencias. El dron es el último recurso.
- **Falta la pieza nativa de rollup en `node_modules`** (E-0030, E-0036 y E-0038; las dos últimas, a las 14:20). `npm run build` dice «Cannot find module @rollup/rollup-win32-x64-msvc» sin que nadie haya tocado esas piezas; lo probable es que el antivirus aparte el archivo `.node`. No se toca el código: `npm ci` con las mismas versiones del `package-lock.json` (D-0048) y volver a compilar. Antes de unir una rama, compilar siempre. Si pasa una tercera vez, revisar con Gregory si el antivirus lo pone en cuarentena.
- **Fiarse de un resultado automático sin mirarlo de cerca** (E-0009, E-0010, E-0015, E-0017, E-0018, E-0021, E-0026, E-0032, E-0036, E-0041 y E-0048). Una toma «aprobada» o con etiquetas del banco se mira en su fotograma antes de reutilizarla (E-0048). En un informe, mirar el código de salida del programa, no el del filtro que corta su salida (E-0036, E-0041). Una revisión que no tiene los datos dice «no se pudo revisar», nunca «bien». Cada sospecha de la voz se verifica antes de cortar, y lo ya transcrito no se vuelve a transcribir. Una prueba solo vale si falla cuando el trabajo está mal: antes de marcar `[x]`, estropear algo a propósito y ver que la prueba lo detecta (un sabotaje de cada tipo: parejo, local, de imagen y de texto, E-0017), y abrir el resultado real (el video, no solo el informe).
- **Los agentes no arrancan con el modo automático encendido** (E-0051 el 18 y el 19, E-0053 el 20). Context Mode cambia la llamada después de que el modo automático la revisa. Al abrir sesión, apagar el modo automático (Shift+Tab); si está encendido, repetir la llamada una sola vez con el texto exacto que devuelve el rechazo.

- **El límite de uso de 5 horas corta a los agentes** (E-0054, E-0055 y E-0057, dos veces el 2026-11-24). Una sesión con muchas revisiones largas lo alcanza hacia las 5 horas. Lanzar las revisiones largas temprano, guardar cada tramo en cuanto se aprueba y, si un agente se corta, retomarlo con SendMessage (o relanzarlo con el mismo encargo si no se puede); nunca darlo por revisado.
- **Las herramientas convierten los códigos `\u` al escribir** (E-0058: ANBU 4 y la sesión, 2026-11-24). Al escribir un archivo o
  una orden, un `\uXXXX` puede quedar convertido en el carácter, y unas tildes de un comentario quedaron como `\u00e1`. Los
  caracteres raros se escriben con `String.fromCodePoint` o montando el código por piezas; antes de cada commit, buscar `\u00` en
  los comentarios y caracteres invisibles sueltos en el código.

## Errores abiertos

- E-0015 · fases 1 y 2 de la app marcadas como terminadas sin estarlo (render que falla, IA simulada, datos de Japón en el código)

- E-0001 · errores de la locutora en las voces del cliente
- E-0002 · licencias de fuentes sin confirmar (Uni Neue y Mistical Spring)
- E-0003 · Waltograph en Euro Disney: licencia no comercial y parecida a la marca Disney
- E-0004 · las músicas del cliente son covers con derechos
- E-0005 · origen dudoso de clips de Euro Disney
- E-0027 · fallo suelto de una prueba de marca del motor, sin reproducir
- E-0049 · el motor no mide el ancho de las franjas del header (un texto largo sale cortado sin aviso)

## Historial

<!-- Añadir entradas nuevas arriba. Siguiente id: E-0073 -->

### E-0074 · 2026-12-11 · resuelto
- **Qué pasó**: en el meme de Black Friday v1, Escobar desapareció del video; solo se veían el fondo y el texto.
- **Causa**: en `tools/recetas/meme_recorte.py`, el segundo `ImageDraw.floodfill` de Pillow 13 (para quedarse con la figura que toca el borde de abajo) no cambió ningún punto, y al quedarse solo con lo marcado la máscara quedó vacía. El primer relleno, desde la esquina sobre un marco, sí funciona; no se confirmó por qué falla el segundo.
- **Arreglo**: la figura se elige con `figura_de_abajo` (crecimiento desde la fila de abajo con numpy, a 1/4 del tamaño, 0,3 s por cuadro). Se comprobó con un cuadro (29 % de figura) y en la hoja de cuadros.
- **Lección**: probar la máscara con un cuadro antes de renderizar todo; no fiarse del segundo relleno de Pillow.

### E-0073 · 2026-12-11 · resuelto
- **Qué pasó**: el primer render del meme iba a tardar más de 10 minutos para 14 s de video.
- **Causa**: rellenar huecos con `ImageDraw.floodfill` (recorre punto por punto en Python) y engordar el borde con `MaxFilter(19)` de PIL, los dos a 1080×1920 en cada cuadro.
- **Arreglo**: el relleno a 1/4 del tamaño y el borde con un máximo separable en numpy: 3,5 min en total.
- **Lección**: operaciones punto a punto de PIL solo a tamaño chico; para bordes, numpy.

### E-0072 · 2026-12-09 · resuelto
- **Qué pasó**: en la pizarra v2 el cierre se leía «¿QUIERES GARANTIZAR TU CUPOHOY?».
- **Causa**: `_render_texto` de `tools/recetas/pizarra.py` parte cada tramo de color por espacios y descarta el espacio inicial de un tramo (`" HOY?"`); el espacio entre tramos solo se conserva si va al final del tramo anterior.
- **Arreglo**: escribir el espacio al final del tramo anterior (`"GARANTIZAR TU CUPO "`, `"HOY?"`). Se vio en el fotograma final antes de entregar.
- **Lección**: en `pizarra.py`, el espacio entre colores va siempre al final del tramo de la izquierda; revisar el fotograma de cada texto nuevo.

### E-0071 · 2026-12-04 · resuelto
- **Qué pasó**: el instalador de Voicebox lanzado con `/S` (silencioso) desde Git Bash abrió la pantalla de bienvenida y se quedó esperando 10 minutos sin instalar nada.
- **Causa**: Git Bash convierte los argumentos que empiezan por `/` en rutas de Windows (`/S` → `S:/`), así que el instalador nunca recibió la orden de instalar en silencio. Se vio leyendo el texto de su ventana.
- **Arreglo**: cerrar el instalador y lanzarlo con `MSYS_NO_PATHCONV=1 ./instalador.exe /S`.
- **Lección**: en Git Bash, toda opción de Windows con barra (`/S`, `/quiet`, `/D=`) va con `MSYS_NO_PATHCONV=1` o con doble barra (`//S`).

### E-0070 · 2026-12-04 · resuelto
- **Qué pasó**: `subprocess.run(['bin/win/ffmpeg.exe', ...])` desde Python falló con «el sistema no puede encontrar el archivo», aunque el archivo existía.
- **Causa**: en Windows, `CreateProcess` no busca un programa por ruta relativa con barras normales desde la carpeta actual.
- **Arreglo**: las recetas usan siempre la ruta absoluta (`RAIZ / "bin" / "win" / "ffmpeg.exe"`), como `tools/recetas/pizarra.py`.
- **Lección**: en recetas y scripts de prueba, llamar a ffmpeg con ruta absoluta.

### E-0069 · 2026-12-03 · resuelto en parte (quedan copias y ramas para Gregory)
- **Síntoma**: al abrir la sesión quedaban 4 copias de trabajo viejas en la carpeta temporal (scratchpad): `a2/wt` de `372d308d…`, `tramo5` y `wt3` de `66e77a9c…` y `stub-2b` de `a964aa0c…`. Dentro tenían atajos (junctions) a carpetas reales del proyecto: `bin`, `EFECTOS DE SONIDO`, `FUENTES`, `pruebas`, `videos`, `node_modules` y `apps/desktop/node_modules`.
- **Contexto**: copias de sesiones anteriores (por sus nombres, del 2b, del tramo 5 y del A-2), hechas para que ANBU 4 y los constructores trabajaran sin pisarse; los atajos evitaban copiar los videos y `node_modules`. El cierre del 2026-12-02 ya avisó de la de `a2/wt`.
- **Causa raíz**: al terminar cada sesión no se quitaron los atajos ni las copias. Borrar una copia así con una orden que sigue atajos puede borrar los videos y carpetas reales a los que apuntan.
- **Arreglo**: se quitaron solo los atajos (0 restantes); `videos` y `node_modules` reales intactos. El modo automático **no dejó** borrar las copias ni las ramas ya unidas (`trabajo/2026-11-25-blackfriday`, `trabajo/2026-11-27-2b`, `trabajo/2026-11-27-tramo3`, `trabajo/2026-11-27-tramo5`, `trabajo/2026-12-02-3b`): quedan para Gregory. `trabajo/2026-11-24-1535` tiene 1 commit sin unir: no se toca. La carpeta vacía `C:ideo` sigue sin tocar.
- **Lección**: las copias de trabajo con atajos a carpetas reales son peligrosas al borrarlas. Al terminar cada sesión, quitar primero los atajos (`rmdir` del atajo, nunca borrar su contenido) y después la copia con `git worktree remove`.

### E-0068 · 2026-12-02 · resuelto
- **Síntoma**: al correr las pruebas del grupo 3b + 4L, una prueba escribió en `C:\video\work`, fuera de la carpeta temporal de la prueba.
- **Contexto**: pruebas de ANBU 4 del grupo 3b + 4L (rama `trabajo/2026-12-02-3b`).
- **Causa raíz**: la prueba usaba una ruta de trabajo fija en lugar de una carpeta temporal propia (el caso «ruta sin unidad» `\video` de la prueba de `project_path` en `test_limpieza_4l.py`: el motor de entonces la resolvía contra la unidad actual; ahora la prueba usa `monkeypatch.chdir` a su carpeta temporal).
- **Arreglo**: se borró `C:\video\work` y ANBU 4 corrigió la prueba para que escriba solo en su carpeta temporal.
- **Lección**: toda prueba que escribe en disco usa una carpeta temporal creada por ella misma; antes de aprobar, mirar que no quede nada fuera de ella.

### E-0067 · 2026-12-02 · resuelto
- **Síntoma**: ANBU 5 devolvió el A-2 del tramo 3b (A1): la lista cerrada de formatos de audio que se pone delante de cada `-i` no tenía `aac`, `flac`, `matroska` ni `webm`, así que audios que la app sí deja elegir no se habrían podido abrir.
- **Contexto**: A-2 del tramo 3b (`63a73c2`), 1.ª vuelta; ANBU 9 lo aprobó.
- **Causa raíz**: la lista se midió solo con los archivos de audio que hay en el repositorio, no con los tipos que la app deja elegir a la asesora.
- **Arreglo**: 2.ª vuelta (`456e0f9`, `8378ed0`, `1bfc1c1`, `69af681`) con los formatos que faltaban; ANBU 5 y ANBU 9 APROBADO.
- **Lección**: una lista cerrada se mide contra todo lo que la app deja elegir (sus filtros de archivos y extensiones), no solo contra los archivos del repositorio.

### E-0066 · 2026-11-30 · resuelto
- **Síntoma**: con la vista previa en pausa, el motor no podía reemplazar el video al volver a crearlo y se perdía el render (ANBU 10, en un Electron de prueba con el motor real).
- **Contexto**: primera versión de `registrarProtocolo.ts` (tramo 5); no llegó a `main`.
- **Causa raíz**: el flujo de lectura dejaba el archivo abierto mientras la ventana no pedía más datos.
- **Arreglo**: `leerPorTrozos.ts` abre y cierra en cada trozo y comprueba que sea el mismo archivo antes y después de leer.
- **Lección**: en Windows, un archivo que la app muestra no se deja abierto: se prueba el reemplazo con la lectura parada.

### E-0065 · 2026-11-30 · resuelto
- **Síntoma**: `p4_render.py` no arranca en Python 3.11 (lo vio Kakashi).
- **Contexto**: receta de la P4; el proyecto declara Python 3.11 o más y esta PC usa 3.12.
- **Causa raíz**: una barra invertida dentro de las llaves de un f-string, que solo vale desde 3.12.
- **Arreglo**: el texto se une en una variable aparte; los gráficos de los 3 videos salen iguales.
- **Lección**: las recetas de `tools/` también se revisan con ruff con la versión declarada del proyecto (py311).

### E-0064 · 2026-11-30 · resuelto
- **Síntoma**: `guardarPlan7` falla en una copia limpia sin `pruebas/`: «solo 37 pasos» (pide 40).
- **Contexto**: `pruebas/` no va en git; con ella pasa. Ya fallaba antes de la P4 (ANBU 4 y Kakashi lo comprobaron).
- **Causa raíz**: el mínimo de 40 cuenta con planes que solo están en la PC de trabajo.
- **Arreglo**: `referencia/` se cuenta aparte (37 o más) y, si existe `pruebas/`, también el total (40 o más). Rojo visto en una copia limpia (37 de 40); verde con y sin `pruebas/`; los dos sabotajes, en rojo. Lo escribió la sesión y no ANBU 4 (el modo automático no dejó lanzarlo); ANBU 4 y Kakashi lo revisaron después: APROBADO los dos (commit `05f32cf`). Kakashi pide además que cada plan leído dé al menos un paso (con `pruebas/` el total es 144 y el 40 queda holgado).

### E-0063 · 2026-11-25 · resuelto
- **Síntoma**: los videos 1 y 3 de Black Friday no se renderizaron («invalid literal for int(): '2160

3240'»).
- **Contexto**: `tools/recetas/p4_render.py`, toma del palacio de Seúl (Pixabay) con marca de rotación.
- **Causa raíz**: se leía el tamaño con ffprobe en CSV; la rotación añade líneas y el ancho y el alto salían mezclados. Además, las tomas de celular rotadas se medían al revés.
- **Arreglo**: `tamano_visible()` lee en JSON y cambia ancho y alto si la rotación es de ±90° (commit `657097f`).
- **Lección**: leer siempre ffprobe en JSON, nunca en CSV, cuando el video puede traer datos extra.

### E-0062 · 2026-11-25 · resuelto
- **Síntoma**: los títulos «Turquía & Dubái» y «Dubái & Egipto» salían vacíos.
- **Contexto**: `tools/recetas/p4_titulos.py` (títulos en SVG pasados a PNG con Chrome).
- **Causa raíz**: el signo «&» sin escapar rompe el SVG y Chrome pinta una página de error transparente.
- **Arreglo**: todo texto se pasa por `html.escape` antes de entrar al SVG (commit `bbfdadc`).
- **Lección**: texto del cliente que entra en SVG, HTML o ASS se escapa siempre.

### E-0061 · 2026-11-25 · resuelto
- **Síntoma**: tomas de banco que no eran del lugar o traían marca ajena: «pirámide» que era una playa, «pirámides de Giza» que eran Teotihuacán, «Cristo Redentor» que era el Cristo Rei de Lisboa, un globo de Capadocia con el nombre de la agencia Hanatour.
- **Contexto**: búsquedas en Pixabay para la plantilla 4 (Black Friday).
- **Causa raíz**: la búsqueda devuelve por etiquetas sueltas y la miniatura de Pixabay es el primer fotograma (a veces solo cielo).
- **Arreglo**: hojas con fotogramas al 30 % y 70 % de cada clip, lectura de las etiquetas antes de bajar y revisión del video montado cuadro a cuadro. Se cambiaron las cuatro tomas.
- **Lección**: ninguna toma de banco entra sin mirar su contenido y sus etiquetas; buscar también nombres de otras agencias en carteles y globos.

### E-0060 · 2026-11-25 · resuelto
- **Síntoma**: Gregory notó «baja calidad» en el video 2 de Black Friday (v2).
- **Contexto**: tomas horizontales de 1920×1080 pasadas a vertical y salida a 7,7 Mb/s.
- **Causa raíz**: una horizontal Full HD deja solo 607 px de ancho útil en vertical y se estira ×1,78; además la salida iba muy comprimida.
- **Arreglo**: escalado lanczos, salida CRF 15 (≈13 Mb/s), aviso automático si una toma se estira, y solo tomas 4K o verticales a pantalla completa (las Full HD solo en franjas de collage) (commit `bbfdadc`).
- **Lección**: para un 9:16 a pantalla completa, la fuente horizontal debe ser 4K o la toma debe ser vertical.

### E-0059 · 2026-11-24 · resuelto
- **Síntoma**: al subir, la copia al cerebro avisó: «no se copiaron por parecer contener una clave o dirección de servidor:
  ultima-sesion.md».
- **Contexto**: el diario y el plan llevaban, como ejemplo de un hallazgo de ANBU 9, un enlace con usuario y contraseña delante del sitio.
- **Causa raíz**: el filtro de `scripts/cerebro.sh` (`SECRETO`) toma por una credencial un usuario y una contraseña escritos antes de «@» en un enlace. No era una clave real.
- **Arreglo**: el ejemplo se escribió en palabras («un usuario y una contraseña escritos delante del sitio, separados por «@»»); la
  copia pasó sin aviso.
- **Lección**: en la bitácora, los ejemplos de enlaces con credenciales o direcciones de servidor se describen en palabras.

### E-0058 · 2026-11-24 · resuelto
- **Síntoma**: tras editar `cambios.ts`, seis líneas de comentarios tenían las tildes como códigos (`est\u00e1n`), y un script con
  `\u115f` escrito dentro no encontró lo que buscaba porque el código se había convertido en el carácter.
- **Contexto**: tramo 2a (caracteres prohibidos). ANBU 4 avisó de lo mismo en su informe (la consola convierte `\uXXXX`).
- **Causa raíz**: las herramientas de escritura y la consola de esta sesión convierten las secuencias `\uXXXX` del texto que se les pasa;
  un cambio que llevaba separadores de línea literales hizo que el archivo guardara las tildes de ese bloque como códigos.
- **Arreglo**: un script que monta los códigos por piezas arregló los comentarios y amplió la regla; comprobado que no queda ningún
  `\u00` en comentarios ni caracteres raros sueltos en el código (Kakashi lo comprobó también).
- **Lección**: subida a «Lecciones activas» (dos casos).

### E-0057 · 2026-11-24 · resuelto a medias (el tramo 2b se retoma en la próxima sesión)
- **Síntoma**: «You've hit your 5-hour limit» dos veces: hacia las 13:30 cortó a ANBU 9 y ANBU 10 (revisión del 1c) y hacia las 16:00 a
  ANBU 4 a mitad de las pruebas del tramo 2b.
- **Contexto**: sesión del 2026-11-24 desde las 10:12, con Gregory fuera («apruebo todo… sin detenerte nunca», D-0067) y unos 20
  agentes largos (1c, boceto B, 2a en dos vueltas, Kakashi).
- **Causa raíz**: el límite de uso de la cuenta, como en E-0054 y E-0055.
- **Arreglo**: ANBU 9 y ANBU 10 se retomaron con SendMessage a las 13:41 y terminaron. Las pruebas a medias del 2b se guardaron en
  su rama `trabajo/2026-11-24-1535` (`aaa3a76`, 43 en rojo y 10 errores de tipos solo en esos tres archivos) sin unir a `main`; ANBU 4 se
  retoma en la próxima sesión con SendMessage (o con el mismo encargo si no se puede).
- **Lección**: ya en «Lecciones activas». Se suma: con Gregory fuera, guardar y subir cada tramo en cuanto se aprueba (se hizo) y no
  empezar un tramo grande cerca del límite.

### E-0056 · 2026-11-24 · resuelto (se retomaron los tres agentes)
- **Síntoma**: ANBU 4 (sabotajes del tramo 1b), ANBU 9 y ANBU 10 (revisión del 1b) se cortaron a la vez: «You've hit your 5-hour limit · resets 5:20pm».
- **Contexto**: sesión desde el 2026-11-23 12:57 con el tramo 1a completo (dos vueltas) y el 1b en marcha; unos 15 agentes largos.
- **Causa raíz**: el límite de uso de 5 horas de la cuenta (tercera vez, tras E-0054 y E-0055). No es un fallo del código.
- **Arreglo**: cada tramo se había guardado al aprobarse y la rama se subió a GitHub; tras el reinicio se retomó a cada agente con SendMessage y siguió donde estaba. ANBU 4 trabajaba en un worktree aparte, así que el repositorio quedó limpio.
- **Lección**: ya está en «Lecciones activas». Se suma: los sabotajes de ANBU 4 van siempre en un worktree aparte cuando hay revisores trabajando a la vez en el repositorio.


### E-0055 · 2026-11-23 · resuelto (el agente siguió tras el corte)
- **Síntoma**: ANBU 1 se cortó al empezar las 14 correcciones de Kakashi al plan del paso 9: «You've hit your 5-hour limit · resets 12:20pm».
- **Contexto**: sesión del 2026-11-23 desde las 09:23, con 17 agentes largos (revisiones de la cuarta y la quinta vuelta del paso 8, pruebas, Kakashi y el plan del paso 9).
- **Causa raíz**: el límite de uso de 5 horas de la cuenta, como en E-0054; no es un fallo del código ni del agente.
- **Arreglo**: el agente no había cambiado nada; a las 12:19 se le pidió seguir con el mismo encargo (SendMessage), sin empezar uno nuevo.
- **Lección**: segunda vez (E-0054 y E-0055): subida a «Lecciones activas». En una sesión con muchas revisiones largas, cerrar los tramos importantes antes de las 5 horas y, si corta, retomar el mismo agente en lugar de lanzar otro.

### E-0054 · 2026-11-20 · resuelto a medias (se relanzan en la próxima sesión)
- **Síntoma**: ANBU 9 y ANBU 10 se cortaron al empezar la revisión de la cuarta vuelta del paso 8, sin informe: «You've hit your 5-hour limit».
- **Contexto**: tarde del 2026-11-20; la sesión había lanzado ya 8 agentes largos (pruebas y revisiones de la tercera y la cuarta vuelta). ANBU 5 sí terminó.
- **Causa raíz**: el límite de uso de 5 horas de la cuenta; no es un fallo del código ni de los agentes.
- **Arreglo**: la cuarta vuelta queda guardada y subida en la rama, sin unir a `main`; las dos revisiones se relanzan con el mismo encargo en la próxima sesión (está en el diario).
- **Lección**: como E-0046, un agente cortado sin informe se relanza con el mismo encargo; no se da por revisado. En una sesión con muchas vueltas, lanzar las revisiones largas antes de que se acabe el tiempo de uso.

### E-0053 · 2026-11-20 · resuelto (cada vez)
- **Síntoma**: otra vez, como en E-0051, cada llamada a un agente se rechazaba la primera vez: «un gancho cambió la llamada después de que el modo automático la revisó».
- **Contexto**: la sesión del 2026-11-20 arrancó con el modo automático encendido (E-0051 lo daba por apagado). Pasó con ANBU 4 (dos veces), ANBU 9, ANBU 10 y ANBU 5.
- **Causa raíz**: la misma de E-0051 (Context Mode añade sus instrucciones a la llamada después de la revisión del modo automático), más que el modo automático volvió a estar encendido al abrir la sesión.
- **Arreglo**: repetir una sola vez la llamada con el texto exacto que devuelve el rechazo (ya con las instrucciones de Context Mode); la segunda vez arranca. Si se rechaza otra vez, no se reintenta y se le dice a Gregory.
- **Lección**: subida a «Lecciones activas» (tercera vez). Al abrir sesión, mirar si el modo automático está encendido.

### E-0052 · 2026-11-19 · resuelto
- **Síntoma**: tras escribir `cambios.ts` y `guardarPlan.ts`, sus pruebas no cargaban: «Invalid regular expression: missing /».
- **Contexto**: paso 8, segunda vuelta; el patrón de caracteres prohibidos incluía los separadores de línea de Unicode (U+2028 y U+2029).
- **Causa raíz**: los separadores quedaron escritos como caracteres reales y no como `\u2028` y `\u2029`; dentro de un patrón de JavaScript un separador de línea corta la línea. Reemplazarlos desde la terminal tampoco sirvió, porque las barras de la orden se perdían por el camino.
- **Arreglo**: se reescribió la línea con un pequeño programa que arma la barra por su código; se comprobó byte a byte y las pruebas pasaron.
- **Lección**: los caracteres invisibles o de salto se escriben siempre con su código (`\u2028`), nunca tal cual; y después de cambiar un patrón, comprobar el archivo byte a byte.

### E-0051 · 2026-11-18 · resuelto (con el modo automático apagado)
- **Síntoma**: los agentes (Kakashi, ANBU 4, 7, 9 y 10) no arrancaban: «el modo automático no dio veredicto porque un gancho cambió la llamada».
- **Contexto**: paso 8; pasó el 2026-11-18 y otra vez el 2026-11-19, siempre con el modo automático encendido.
- **Causa raíz**: el complemento Context Mode añade sus instrucciones a cada llamada de un agente después de que el modo automático la revisa; como lo revisado ya no es lo que se ejecuta, no la deja pasar.
- **Arreglo**: modo automático apagado (Shift+Tab). Con los permisos abiertos de D-0059 no hay preguntas y los agentes arrancan. Context Mode se queda (Gregory, 2026-11-19).
- **Lección**: si los agentes no arrancan con ese mensaje, apagar el modo automático; no reintentar la misma llamada más de una vez.

### E-0050 · 2026-11-18 · resuelto
- **Síntoma**: `leerEdl` devolvía el plan con los campos en otro orden (los desconocidos al final; por ejemplo `_comment` y el `tour`).
- **Contexto**: paso 8; al guardar, el plan se habría reordenado entero, contra D-0046. Venía del paso 7.
- **Causa raíz**: zod devuelve los campos conocidos primero aunque el esquema solo valide.
- **Arreglo**: `leerEdl` hace su propia copia, valida esa copia y la devuelve tal cual (desde el 2026-11-19 también contra objetos que cambian al leerlos); con pruebas.
- **Lección**: una biblioteca de validación puede cambiar lo que devuelve aunque no transforme nada; comprobar el orden cuando importa.

### E-0049 · 2026-11-13 · abierto
- **Síntoma**: en el borrador de Europa Soñada la franja del estado 2 «SALIDAS DESDE: SANTO DOMINGO Y NEW YORK» no cabía y se cortaba por los dos lados.
- **Contexto**: P2 v1.5, tour con dos ciudades de salida y sin `franja2` propia en el EDL (se usó el texto de la plantilla).
- **Causa raíz**: ni la receta ni el motor miden el ancho de las franjas antes de renderizar; un texto largo sale cortado sin aviso (falla silenciosa).
- **Arreglo**: en el video, `franja2` = «SALIDAS: SANTO DOMINGO Y NEW YORK», como Inglaterra v6. **Falta** que el motor compruebe el ancho de las franjas (como ya hace con la reserva del logo) y avise o achique.
- **Lección**: mirar en la hoja de control los fotogramas con el header en estado 1 y 2, no solo las tomas.

### E-0048 · 2026-11-13 · resuelto
- **Síntoma**: la toma «Cannes con palmeras» aprobada en Monumentos v5 (`pix_costa_azul_cannes_v.mp4`) solo muestra mar y sol; no se reconoce la Costa Azul.
- **Contexto**: al reutilizarla en Europa Soñada.
- **Causa raíz**: se eligió por las etiquetas de Pixabay («cannes, palm beach…») y el motivo del EDL las copió; el tramo usado no enseña nada del lugar. Es otra vez «fiarse de un resultado automático sin mirarlo de cerca».
- **Arreglo**: fuera de Europa Soñada; se pidió a Gregory una toma de Niza en Envato. Monumentos v5 ya está aprobado y no se toca.
- **Lección**: antes de reutilizar una toma «aprobada», mirar su fotograma; el texto del motivo no prueba lo que se ve.

### E-0047 · 2026-11-13 · resuelto
- **Síntoma**: en el borrador de Turquía, entre 49 y 52 s, el precio «$2,749 PP» quedaba encima de las caras del grupo tomando té.
- **Contexto**: P2 v1.5, pantalla final con fecha y precio.
- **Causa raíz**: se eligió la toma por lo que dice la voz («con todo organizado») sin mirar dónde cae el precio (y ≈ 900 px).
- **Arreglo**: la noche turca solo hasta que entra la fecha y después el bazar de especias, sin caras (regla 11). Comprobado en los fotogramas.
- **Lección**: desde que entra la fecha hasta el final, cada toma se revisa en su fotograma con el precio encima.

### E-0046 · 2026-11-13 · resuelto
- **Síntoma**: a las 12:09 la pestaña de Claude Code dijo «Claude Code stopped responding in this tab…». La sesión se cortó sin cierre justo cuando llegaba el informe del revisor B de la 3.ª revisión doble; el revisor A quedó a medias, sin veredicto.
- **Causa raíz**: el editor reinició su complemento de Claude Code (no fue un fallo del proyecto). Los agentes en segundo plano mueren con la sesión que los lanzó y no se retoman solos.
- **Arreglo**: al abrir, se leyó el registro de la sesión cortada (último mensaje, informes que llegaron y agentes sin terminar) y `git status`/`git log`: los commits `b1cda1c` y `a42694a` estaban guardados, sin cambios sueltos, pero sin subir. Se relanzó el revisor A con el mismo encargo, sacado tal cual del registro: APROBADO.
- **Lección**: tras un corte, un agente que no entregó informe no cuenta como revisión hecha; se relanza con el mismo encargo (sin enseñarle el informe del otro revisor). Subir la rama a GitHub después de cada commit importante evita depender de la PC si el corte es peor.

### E-0045 · 2026-11-13 · resuelto
- **Síntoma**: la revisión doble (revisor A, Opus) devolvió el arreglo de E-0044: los avisos de validación de las claves («La clave está vacía…») llegaban a Ajustes como «ErrorClaveParaPersona: La clave está vacía…». En `main` salían limpios: el propio arreglo trajo el retroceso.
- **Causa raíz**: Electron manda a la ventana `nombre: mensaje` del error; a la clase nueva se le dio nombre propio y el filtro de `src/shared/mensajes.ts` solo quitaba nombres que terminan en «Error» (`\w*Error: `). Las 29 pruebas de E-0044 miraban el tipo y el texto del error, no cómo llega a la pantalla.
- **Arreglo**: pruebas primero de ANBU 4 (`tests/mensajesM1.test.ts`, 35, que arman el texto como Electron para cada aviso y para cada tipo de `ErrorIA`); la clase queda sin nombre propio y el filtro quita cualquier nombre con «Error» tras el prefijo de Electron (también protege `ErrorIA` para cuando la cola use la IA). 774 pruebas en verde.
- **Lección**: una prueba de lo que ve la persona se hace con el texto tal como llega a la pantalla (pasando por Electron y el filtro), no con el error en el proceso principal.

### E-0044 · 2026-11-13 · resuelto
- **Síntoma**: la revisión doble (2.ª ronda, revisor B con Sonnet) devolvió la rama `trabajo/2026-11-13-0835`: si guardar una clave falla (antivirus, OneDrive, permisos), el aviso en Ajustes puede mostrar la ruta de la caja fuerte con el nombre del usuario de Windows (`EPERM … C:\Users\<nombre>\…\secrets.enc.tmp`).
- **Causa raíz**: `secrets:set` (`src/main/index.ts`) deja pasar a la ventana el error del sistema que relanza `escribirAtomico`; `mensajeParaPersona` solo quita el prefijo de Electron. ANBU 9 lo había visto por la mañana y lo dejó como bajo («la pantalla del propio usuario»); la regla «nunca rutas a la ventana» no tiene esa excepción.
- **Arreglo (2026-11-13, sesión de las 11:24, commit `b1cda1c`)**: `guardarClaveDesdeVentana` en `src/main/project/secrets.ts`: solo los avisos propios (`ErrorClaveParaPersona`) pasan a la ventana; cualquier otro error se cambia por `MENSAJE_FALLO_GUARDAR_CLAVE` y su detalle va a la consola pasado por `sanear`. Pruebas primero de ANBU 4 (`tests/secretsE0044.test.ts`, 29, con fallos de escritura reales) y la prueba vieja de NVIDIA adaptada con tres sabotajes en rojo. La revisión doble destapó un retroceso del propio arreglo (E-0045).
- **Lección**: un aviso «bajo» que choca con una regla escrita («nunca rutas») no se deja para después: o se arregla o se anota como excepción con el «sí» de Gregory.

### E-0043 · 2026-11-13 · resuelto
- **Síntoma**: `npx prettier --write src/main/ai` reformateó también 7 archivos `prompts/*.md` que no eran parte de la tarea (15 líneas).
- **Causa raíz**: se dio formato a una carpeta entera en vez de a los archivos cambiados.
- **Arreglo**: se vio en `git status` antes de guardar y se devolvieron con `git checkout -- apps/desktop/src/main/ai/prompts`.
- **Lección**: dar formato solo a los archivos tocados y mirar `git status` antes de cada commit (se repite «cambiar más de lo pedido», E-0006 y E-0007).

### E-0042 · 2026-11-13 · resuelto
- **Síntoma**: al preguntar Gregory cuánto se podía avanzar, se le dijo que cerrar la conexión llevaba la app a un 42 %; al releer el plan, la tarea `AIEngine` no se marca hasta probarla con Claude (D-0027), así que subía muy poco.
- **Causa raíz**: se estimó de memoria sin leer la condición escrita de la tarea en `docs/PLAN.md`.
- **Arreglo**: se corrigió ante Gregory antes de empezar y él eligió con el dato bueno.
- **Lección**: antes de prometer un avance, leer la línea de la tarea en el plan con sus condiciones.

### E-0041 · 2026-11-13 · resuelto (se repite E-0036)
- **Síntoma**: `npm run format | tail` mostró `format=0` aunque el revisor de formato había fallado en 2 archivos (`Marco.tsx`, `app.css`).
- **Causa raíz**: el código de salida era el del filtro (`tail`), no el del programa (igual que E-0036).
- **Arreglo**: se vio el aviso en la salida, se dio formato a esos dos archivos y se volvió a correr guardando la salida en un archivo y mirando el código real (0).
- **Lección**: ya activa (E-0036): el código de salida se mira del programa, nunca del filtro.

### E-0040 · 2026-11-13 · resuelto
- **Síntoma**: los 6 hallazgos bajos de ANBU 10 de la 1.ª vuelta (sesión 08:17) no se pudieron revisar en la 2.ª vuelta: en la bitácora solo decía «5–10 bajos», y el agente no guarda memoria entre corridas.
- **Causa raíz**: el diario resumió el informe del revisor en vez de copiar su lista.
- **Arreglo**: ANBU 10 revisó el código actual y no encontró otro error tragado; desde esta sesión su lista completa de pendientes se copia al diario (`sesiones/2026-11-13-0953.md`).
- **Lección**: toda lista de hallazgos que no se arregla en la misma sesión se copia entera al diario, con archivo y escenario.

### E-0039 · 2026-11-13 · resuelto
- **Síntoma**: con el código de la conexión con la IA ya escrito, `node --test tests/iaProbar.test.ts` se quedaba colgado (30 s o más) y la batería entera no terminaba.
- **Causa raíz**: un fallo de la propia prueba «una prueba a la vez» (escrita antes del código): el tercer `probar()` creaba un pedido cuyo motor falso nunca respondía. El código estaba bien.
- **Arreglo**: ANBU 4 corrigió la prueba sin debilitarla (suelta la respuesta cuando el pedido nuevo llegó, comprueba que es una promesa nueva y que sale bien, límite de 5 s) y vio el sabotaje en rojo. Quedan 594 de 594.
- **Lección**: una prueba que se cuelga se revisa como sospechosa antes que el código (igual que una que pasa antes del arreglo, E-0033); y toda prueba con promesas manejadas a mano lleva un límite de tiempo propio.

### E-0038 · 2026-11-13 · resuelto (tercera vez: E-0030 y E-0036)
- **Síntoma**: `npm run build` volvió a fallar con «Cannot find module @rollup/rollup-win32-x64-msvc»: faltaba `rollup.win32-x64-msvc.node`. La carpeta cambió el 2026-11-11 a las 14:20, sin nadie trabajando en el proyecto (otra vez a las 14:20, como en E-0036).
- **Causa raíz**: probable, el antivirus o una tarea programada de Windows aparta ese archivo nativo; la hora repetida apunta a un análisis programado. No es del código.
- **Arreglo**: `npm ci` con las versiones fijas del `package-lock.json` (sin paquetes nuevos) y compilar de nuevo: código 0.
- **Lección**: es la tercera vez; toca revisar con Gregory el antivirus (historial de cuarentena a las 14:20 y excluir la carpeta `node_modules` del proyecto si lo confirma).

### E-0037 · 2026-11-10 · resuelto
- **Síntoma**: Kakashi devolvió la rama `trabajo/2026-11-10-0920`: `npm test` de la app falló 1 de 367 («format script never rewrites files», `apps/desktop/tests/appConfig.test.ts`).
- **Causa raíz**: la tarea b) (D-0051) cambió el script `format` de `prettier --check .` a `node scripts/formatoNuevo.mjs`, y esa prueba exigía el texto literal `prettier --check`. La sesión corrió las pruebas del motor pero no las de la app después de tocar `apps/desktop/package.json`.
- **Arreglo**: ANBU 4 adaptó la prueba a la regla nueva sin quitarle lo que protege (el formato solo revisa, nunca reescribe: ni `--write` ni `-w`), con sabotaje visto en rojo. `formatoNuevo.mjs` avisa en español si no encuentra la rama base.
- **Lección**: al tocar cualquier archivo de `apps/desktop/` (también `package.json` o configuración), correr `npm test` de la app, no solo las pruebas del motor. Cambiar una prueba porque cambió una decisión de Gregory no es desactivarla, pero se deja escrito aquí con su causa.

### E-0036 · 2026-11-10 · resuelto (se repite E-0030)
- **Síntoma**: Kakashi corrió `npm run build` antes de unir la rama y falló con «Cannot find module @rollup/rollup-win32-x64-msvc». En esa carpeta faltaba `rollup.win32-x64-msvc.node`; la carpeta cambió por última vez el 2026-11-06 a las 14:20, sin nadie trabajando.
- **Causa raíz**: probable, el antivirus aparta ese archivo nativo (es la segunda vez, tras E-0030). No es del código: ningún commit de la rama toca esas piezas desde fd0600d.
- **Arreglo**: `npm ci` con las mismas versiones del `package-lock.json` (D-0048). `npm run build` vuelve a salir con código 0, Electron sigue en su sitio y la app abre su ventana.
- **Lección**: en un informe de compilación, mirar el código de salida del programa, no el del filtro que corta la salida (Kakashi se corrigió a sí mismo). Si el archivo desaparece una tercera vez, revisar con Gregory si el antivirus lo pone en cuarentena.

### E-0035 · 2026-11-06 (cerrado 2026-11-10) · resuelto
- **Síntoma**: en la prueba de Gregory con la app abierta, al detener un render real de la P1 a mitad («Detener y cerrar», 12:45:58 → 12:46:27), no quedó ningún proceso vivo (bien), pero en `out/` quedó `JapónMilenario_P1_9x16_33s.mp4` de 6 MB (el completo pesa 50 MB) con nombre de video terminado. La asesora podría subirlo a Meta sin darse cuenta.
- **Causa raíz**: P1 y P2 mandaban a ffmpeg escribir directamente la ruta final de `out/`. Al detener, el motor se cierra de golpe (`taskkill /F`) y no le da tiempo a limpiar nada.
- **Arreglo**: `engine/reels_engine/render/salida.py`: ffmpeg escribe en `work/<nombre>.creandose.mp4` y solo pasa a `out/` (cambio de nombre) si terminó bien y el archivo no está vacío; al fallar se borra el provisional y un resto de un corte anterior se borra al empezar. 9 pruebas en `engine/tests/test_salida.py`, entre ellas una que mira `out/` en el instante del corte; vistas fallar con el sabotaje de escribir directo en `out/`. Golden de P1 y P2 idénticas (143 en verde).
- **Vueltas de revisión** (pruebas escritas antes por ANBU 4 desde la segunda):
  - 2.ª (`94bff5b`; ANBU 5 y ANBU 10): si el video anterior está abierto en un reproductor, reintenta y avisa en llano sin rutas; los restos `*.creandose.mp4` se limpian al empezar; «Listo» solo tras medir el video; la pantalla da «listo» solo si el archivo está en `out/` (estado nuevo «Falta el video»), y al volver a crear un video deja de figurar como listo.
  - 3.ª (`e9eb5c8`; ANBU 7): rutas reales (unidades de red, enlaces); la etapa no se adelanta; aviso honesto («vuelve a crear el video»); otros fallos al guardar, en llano.
  - 4.ª (`5ba3ea1`; ANBU 9, ALTO): la 3.ª vuelta tocaba el disco con la ruta de `project.json`. Una ruta de red (`\\otra-maquina\...`) haría que Windows entregara la huella de la contraseña sin clic (como CVE-2023-23397). Ahora de esa ruta solo se usa el nombre, dentro de `out/` (D-0050).
  - Aprobado: ANBU 5, ANBU 7, ANBU 9 y ANBU 10. Motor 156 y app 367 en verde.
- **Lección**: lo que haya en la carpeta de salida en el instante de un corte es lo que verá la asesora; un archivo solo lleva su nombre final cuando está completo. Y un dato leído de un archivo que puede venir de fuera (como `project.json`) nunca se usa como ruta para tocar el disco sin pasar antes por la carpeta propia.

### E-0034 · 2026-11-06 · resuelto
- **Síntoma**: `npm run dev` desde la terminal de VS Code compilaba y decía «start electron app», pero nunca se abría la ventana.
- **Causa raíz**: esa terminal (y Claude Code) traen `ELECTRON_RUN_AS_NODE=1`, que hace que Electron funcione como Node, sin ventana. El arranque usaba `cross-env ELECTRON_RUN_AS_NODE=`, que deja la variable **vacía**, pero en Windows una variable vacía sigue existiendo, y Electron solo mira si existe.
- **Arreglo**: lanzador `apps/desktop/scripts/sinRunAsNode.mjs`, que **borra** la variable y lanza `electron-vite`. `dev`, `build` y `preview` lo usan. Borra la variable aunque venga con otras mayúsculas (en Windows es la misma; nota de ANBU 9). Se quitó `cross-env`, que ya no se usaba. Cuatro pruebas en `tests/sinRunAsNode.test.ts`, vistas fallar sin el lanzador, con el sabotaje de dejarla vacía y sin el borrado por mayúsculas. Comprobado: `npm run dev` con la variable en 1 abre la ventana «Reels Studio – Best Vacations Tours».
- **Lección**: para apagar una variable de entorno, borrarla; dejarla vacía no la apaga.

### E-0033 · 2026-11-06 · resuelto
- **Síntoma** (hallazgos de ANBU 10 en la fase 1 y su segunda vuelta):
  - `secrets.ts` decía «guardado» aunque no se pudiera escribir y pisaba un archivo de claves dañado;
  - un destino sin sello recibía el de Japón;
  - el 100 % se avisaba antes de terminar;
  - un plan de tomas vacío o con frases mal formadas se daba por bueno;
  - relanzar una etapa dejaba en `project.json` datos de las siguientes;
  - «no está» y «lo bloquea el antivirus» daban el mismo mensaje;
  - al detener el motor, ffmpeg quedaba vivo.

  En la segunda vuelta, ANBU 10 vio que, tras el arreglo de las claves, un archivo bloqueado al abrir la app la dejaría sin ventana y sin aviso, y que un `taskkill` fallido pasaba en silencio. ANBU 9 vio que `taskkill` se buscaba por nombre (podía ejecutarse uno falso), que podía cerrar un proceso ajeno si el motor ya había muerto por una señal, y que el `.tmp` del guardado quedaba al fallar.
- **Causa raíz**: los mismos atajos de E-0032. Un `catch` o un valor por defecto («japon», `return`, un 100 % adelantado) respondía por la falla en vez de decirla. Además, la prueba del árbol de procesos pasaba sin el arreglo, porque Node cierra solo a sus hijos en Windows y el motor real es Python.
- **Arreglo**: `3bbe9f8` y la segunda vuelta. Hay 25 pruebas nuevas (323 en total), con sabotajes vistos fallar. El motor falso lanza su hijo con `detached` solo en Windows, para imitar a Python.
- **Lección**: ver lecciones activas («fiarse de un resultado automático»). Si una prueba pasa antes del arreglo, hay que sospechar de la prueba antes que celebrar.

### E-0032 · 2026-11-06 · resuelto
- **Síntoma**: la revisión del paso 7 (ANBU 7, ANBU 9 y ANBU 10) encontró revisiones y carpetas que daban «bien» sin haber comprobado:
  1. la zona segura salía en verde sin plantilla o con medidas que faltaban, y en la P2 medía alturas que el motor no usa;
  2. un archivo «pix_» recibía «Pixabay · uso comercial permitido» sin licencia anotada;
  3. la regla 11 solo miraba el primer bloque de precio;
  4. una carpeta `footage/` del video convertida en enlace se descartaba en silencio y el motor terminaba leyendo esa carpeta de afuera;
  5. una miniatura de un video inexistente mandaba al motor una ruta sin validar;
  6. los `catch` vacíos escondían por qué se rechazaba la música o el destino;
  7. el reloj de la vista sumaba centésimas (33,46 s en vez de los 1004 fotogramas = 33,467 s del motor).

  En la segunda vuelta, ANBU 10 vio además que, sin carpeta del destino, no quedaba aviso o quedaba uno falso, y que un `desktop.ini` hacía parecer llena la carpeta `footage/`.
- **Causa raíz**: se escribió el «caso feliz» con las referencias aprobadas. Cuando un dato faltaba, la respuesta por defecto era «ok» o «nada» en vez de «no se pudo revisar», y la vista copió los cálculos de `datos.js` del boceto en vez de los del motor.
- **Arreglo** (`7317e22` y `62f29a8`):
  - la zona segura tiene ahora los estados `sin_revisar` y `parcial`;
  - una toma cuenta como anotada solo con fuente, enlace y licencia;
  - la regla 11 revisa todos los bloques de precio, y hay revisiones nuevas de fotos y de tomas sin video;
  - una carpeta `footage/` enlazada o que es un archivo para el render con un error en español;
  - una miniatura sin video existente se para antes de llamar al motor;
  - los motivos de cada carpeta rechazada van a los avisos, al registro y al error del motor;
  - el reloj de la vista cuenta por fotogramas, como `compose.py`.

  38 pruebas nuevas (298 en total) y 3 sabotajes vistos fallar.
- **Lección**: ver lecciones activas («fiarse de un resultado automático»). Una revisión sin datos responde «no se pudo revisar», nunca «bien».

### E-0031 · 2026-11-05 · resuelto
- **Síntoma**: al abrir la sesión de la tarde (15:44) la rama `trabajo/2026-11-05-1101` tenía el paso 7 entero sin guardar (6 archivos cambiados y 5 nuevos, de 11:01 a 11:55), sin diario y sin anotación en `ESTADO.md`.
- **Causa raíz**: la sesión de las 11:01 se dejó sin `/cerrar-sesion`; el trabajo solo existía en esta PC.
- **Arreglo**: se reconstruyó desde `git diff` y las fechas de los archivos, se revisó contra el plan del paso 7 y se guarda en el cierre de hoy (diario `sesiones/2026-11-05-1544.md`).
- **Lección**: (se repite con la del 2026-11-04 sobre retomar tras otra herramienta) al abrir, mirar `git status` antes que el estado escrito; un cambio sin guardar manda sobre lo que dice `ESTADO.md`.

### E-0030 · 2026-11-05 · resuelto (2026-11-06)
- **Síntoma**: `npm run build` falla con `Cannot find module @rollup/rollup-win32-x64-msvc`. Falla igual sin los cambios de la sesión (comprobado guardándolos aparte), así que no es el código.
- **Causa raíz**: a `node_modules` de esta PC le faltaba la pieza de Windows de rollup (fallo conocido de npm con dependencias opcionales, npm/cli#4828).
- **Arreglo** (2026-11-06, con el «sí» de Gregory): `npm audit` primero (5 avisos en las versiones fijadas, ver D-0048) y `npm ci` con las mismas versiones del `package-lock.json`. `npm run build` compila; 298 pruebas y tipos en verde. npm no ejecutó los programas de instalación de electron y esbuild (aviso `allowScripts`), y no hicieron falta: Electron quedó completo.
- **Lección**: ante «Cannot find module @rollup/rollup-<plataforma>», reinstalar con `npm ci` y no tocar el código.

### E-0029 · 2026-11-05 · resuelto
- **Síntoma**: ANBU 5 y ANBU 9 vieron que, si el plan de un video trae una ruta de red (`//servidor/…` o `\servidor\…`), el motor la rechazaba *después* de que Windows ya intentara conectarse a ese equipo (lo que entrega una huella de la contraseña de Windows de la asesora). Además, la voz, la transcripción y la música de la P2 y los clips de la asesora de la P1 no estaban limitados a su carpeta.
- **Causa raíz**: `archivo_dentro` llamaba a `resolve()` antes de mirar si la ruta era absoluta o de red; y el paso 6 solo había limitado el footage y la música de la P1.
- **Arreglo**: rechazo por el texto (unidad, raíz, ruta de red, `..`) antes de tocar el disco, y después `resolve()` + `is_relative_to` para los enlaces; voz, transcripción, música de la P2 y fuentes de la P1 pasan por la misma comprobación. Prueba que falla si se llama a `resolve()` antes del rechazo; sabotaje: quitar el rechazo por texto hace fallar 6. Golden de P1 y P2 idénticas.
- **Lección**: en Windows, «resolver» una ruta ya es tocarla; un dato que viene de afuera se valida por su texto antes de cualquier operación de disco.

### E-0028 · 2026-11-05 · resuelto
- **Síntoma**: Gregory pulsó «Elegir archivo» en Nuevo video y salió `No handler registered for 'nuevo-video:elegir-archivos'`.
- **Causa raíz**: la ventana abierta era la app de modo desarrollo que Claude arrancó el día anterior (16:47), antes de los cambios del paso 5. Las pantallas se recargaron solas, pero el proceso principal (el que atiende los botones) seguía siendo el viejo.
- **Arreglo**: cerrar todos los `electron.exe` y volver a abrir con `npm run dev`.
- **Lección**: después de cambiar el proceso principal o el puente (`src/main`, `src/preload`), reiniciar la app antes de pedirle a Gregory que pruebe; antes de dar por roto un botón, mirar desde cuándo está abierta la app.

### E-0027 · 2026-11-04 · abierto
- **Síntoma**: en una corrida completa de `pytest engine/tests` falló una sola vez `test_marca.py::test_falta_un_dato_para_el_render[box_primary]` (89 de 90). Solo quedó el resumen, sin el detalle del fallo.
- **Lo que se sabe**: ocurrió mientras otros agentes corrían pruebas y compilaban a la vez, justo después de añadir `ui_tokens.logo_app` a `brand.json`. No se reprodujo: 8 corridas seguidas de `test_marca.py` (44 de 44) y tres corridas completas (90 de 90, una de ellas de Kakashi). La prueba copia `templates/_marca/bvt/` a una carpeta temporal y le quita un dato.
- **Qué hacer si vuelve**: correr con `-rf --tb=long` y guardar la salida entera para ver el mensaje.

### E-0026 · 2026-11-04 · resuelto
- **Síntoma**: Kakashi vio que la letra de la app (`apps/desktop/src/renderer/src/estilos/fuentes/Montserrat-wght.ttf`) y su licencia no entraban en el commit; la compilación pasaba solo porque el archivo estaba en esta PC.
- **Causa raíz**: la regla `FUENTES/` de `.gitignore` (pensada para la carpeta de letras de Gregory en la raíz) también atrapaba `estilos/fuentes/`, porque git en Windows no distingue mayúsculas (`core.ignorecase=true`).
- **Arreglo**: la regla pasa a `/FUENTES/` (solo la raíz); los dos archivos entran al commit (`git ls-files` los muestra) y `FUENTES/` de la raíz sigue ignorada.
- **Lección**: después de añadir archivos nuevos, comprobar con `git status` o `git ls-files` que de verdad entraron; una compilación que pasa en esta PC no prueba que el archivo esté guardado.

### E-0025 · 2026-11-04 · resuelto
- **Síntoma**: ANBU 10 halló que, si el motor Python se caía, se colgaba o no existía (PC nueva con la instalación incompleta), las peticiones de la app quedaban esperando para siempre sin aviso; si faltaba el motor, el error de arranque ni se escuchaba. Al escribir las pruebas apareció otro: un aviso de progreso sin nadie escuchando se tomaba como «terminado» (un video a medio hacer dado por listo).
- **Causa raíz**: `engineClient.ts` solo resolvía peticiones cuando llegaba su respuesta: el cierre del proceso no rechazaba las pendientes, no había tiempo límite, no había manejador de `error` en el proceso ni en su entrada, y el progreso sin escucha caía en el camino de «respuesta». Kakashi halló además que `kill()` dejaba las pendientes vivas y el vigilante acababa matando el motor nuevo y sano.
- **Arreglo**:
  - Al cerrarse el motor se rechazan todas las pendientes con «se cerró de forma inesperada (código N)»; el siguiente comando arranca uno nuevo.
  - Vigilante único: si el motor no escribe nada durante el mayor límite de las pendientes (rápido 30 s, normal 10 min, largo 30 min), se da por colgado, se mata y se avisa. Cualquier progreso reinicia el reloj, así que un render largo que avanza nunca se corta, ni un ping en cola detrás de él.
  - Motor ausente: «No se encontró el motor de video en esta PC (ruta). Reinstala la app o avisa a soporte.»
  - `kill()` rechaza las pendientes; el progreso nunca resuelve.
  - El arranque del motor no cuenta para el límite del comando: hasta que el motor avisa «ready» rige un plazo de arranque de 2 min (ANBU 7: un Python en frío con el antivirus puede pasar de 30 s).
  - 15 pruebas nuevas con un motor falso (ANBU 4, escritas antes y vistas fallar); 51 de 51 en verde tres veces. Sabotajes: quitar cada arreglo hace fallar 1 a 3 pruebas. Revisión: Kakashi DEVUELTO (kill), ANBU 7 APROBADO con avisos (atendidos el `any`, el arranque y el margen de las pruebas).
- **Lección**: una espera sin tiempo límite ni aviso de caída es un fallo silencioso; toda espera a otro proceso necesita las tres salidas (respuesta, caída y cuelgue).

### E-0024 · 2026-11-04 · resuelto
- **Síntoma**: en el cierre, `npm run build` de la app falló con `MODULE_NOT_FOUND` de `@rollup/rollup-win32-x64-msvc`; por la mañana compilaba.
- **Causa raíz**: a la carpeta de esa pieza en `node_modules` le faltaba su archivo nativo (`rollup.win32-x64-msvc.node`); la carpeta se tocó a las 14:20, mientras trabajaba Gemini (o lo quitó el antivirus). `npm install` no lo repone porque ve la carpeta y la da por instalada.
- **Arreglo**: borrar solo esa carpeta y `npm install` (misma versión fijada, 4.67.4; nada nuevo). La compilación vuelve a pasar.
- **Lección**: si la compilación falla tras trabajar con otra herramienta, mirar primero si falta un archivo de `node_modules` antes de tocar código.

### E-0023 · 2026-11-04 · resuelto
- **Síntoma**: los exámenes de los agentes del cerebro (D-0176) hallaron que la app podía perder un proyecto sin aviso: si `project.json` estaba dañado o vacío, `updateStage` lo cambiaba por un «Nuevo Proyecto» y lo guardaba encima. Además, la ventana corría sin `sandbox`, abría cualquier enlace (`file:`, `smb:`…) en el sistema, y la orden `format` reescribía el código con `prettier --write`.
- **Causa raíz**: un `catch` vacío que confundía «no existe» con «no se puede leer», escritura directa sobre el archivo (un corte a mitad lo deja roto) y la configuración por defecto heredada de la plantilla de Electron. La app no tenía pruebas propias, así que nada lo vigilaba.
- **Arreglo**:
  - Solo se crea el proyecto si no existe; si está dañado, error claro con la ruta y el archivo intacto.
  - Guardado atómico: `.tmp` asegurado en disco (`fsync`) y renombrado encima, con 3 reintentos si el antivirus u OneDrive lo tienen abierto.
  - `sandbox: true`. Los enlaces pasan por `abrirEnlaceExterno` (solo `https:` con host, sin usuario ni contraseña, hasta 2048 caracteres, y se abre la dirección ya interpretada). ANBU 9 halló además un hueco anterior: la ventana podía navegar a una página de fuera, que recibiría `window.api` (claves, ajustes, render). Ahora `will-navigate` y `will-redirect` lo bloquean con `esNavegacionPropia`.
  - `format` pasa a `--check`.
  - Primeras pruebas de la app con `node --test` (Node 24, sin instalar nada), también en CI, y con revisión de tipos (`tsconfig.test.json`).
  - Sabotajes: deshacer los arreglos del proyecto y los enlaces hace fallar 6 pruebas; deshacer el bloqueo de navegación y el de credenciales, 3.
  - `sandbox` y los bloqueos de la ventana solo se comprueban leyendo `index.ts`; Gregory abrió la app de verdad (2026-11-04): abre normal y el botón de render sigue funcionando con la P1.
- **Lección**: un `catch` que «arregla» creando algo nuevo es un éxito falso; distinguir siempre «no existe» de «está dañado».

### E-0022 · 2026-11-04 · resuelto
- **Síntoma**: en `/iniciar-sesion`, Claude dio por «en papel» los agentes de Reels Studio (ANBU 7, Ging, Dwun, ANBU 13…) y propuso dejar la interfaz para otra sesión. Gregory lo frenó: «consulta primero el cerebro, creo que sí se construyeron». Ya estaban construidos y aprobados en su examen desde la noche anterior (D-0176 del cerebro).
- **Causa raíz**: se leyó `~/.aloio/cerebro` tal como lo dejó el arranque (último cambio 2026-11-03 11:37), sin traer antes lo nuevo de GitHub. La sesión del cerebro de la noche no había llegado a esa copia.
- **Arreglo**: `git fetch` + `git pull --ff-only` del cerebro, comprobación en `estudio/fichas/estado-de-construccion.md` y, con el «sí» de Gregory, aprobación de las versiones nuevas (`aloio-agentes.mjs --aprobar`).
- **Lección**: antes de afirmar el estado de algo del cerebro (agentes, decisiones), traer lo nuevo de GitHub y mirar la fecha del último cambio. Anotado en «Para el cerebro» para el paso 6b de `/iniciar-sesion`.

### E-0021 · 2026-11-04 · resuelto
- **Síntoma**: en los sabotajes de la tarea «marca desde `brand.json`», cambiar el logo por otro de la marca no hizo fallar ninguna prueba que mira el video. Antes, cambiar la letra de una caja tampoco lo veían las golden de texto.
- **Causa raíz**: las golden comparaban el cuadro entero con SSIM (el logo es < 2 % de la imagen y la media seguía > 0,97) y solo las líneas `Dialogue:` del ASS, no sus estilos.
- **Arreglo**: el ASS se compara completo, estilos incluidos (huellas rápidas y golden de P1 y P2), y la golden P1 compara con SSIM solo la franja del logo (`test_logo_igual_al_aprobado`). Con otro logo da 0,547, frente a un mínimo de 0,95.
- **Lección**: un SSIM de cuadro entero no ve los elementos pequeños (logo, sol, precio); lo que es pequeño y obligatorio se compara en su recorte.

### E-0020 · 2026-11-03 · resuelto
- **Síntoma**: un guardado de la sesión incluyó 18 archivos de `work/proyectos/japon-fase2/`: las transcripciones de las voces de la asesora y un `project.json` con rutas de la PC. Se vio antes de subirlo.
- **Causa raíz**: al abrir la app para probar el botón, el bloque de la fase 2 (Gemini, E-0015) escribió su proyecto dentro del repositorio (`main/index.ts`, ruta fija `work/proyectos/japon-fase2`), y `work/` no estaba en `.gitignore`. El guardado se hizo con `git add -A` sin mirar la lista.
- **Arreglo**: se deshizo el guardado sin subirlo, se sacó `work/` y se añadió `/work/` a `.gitignore`. Los archivos siguen en la PC.
- **Lección**: antes de cada guardado, leer la lista de archivos (`git status`), sobre todo después de abrir la app o correr algo que escriba datos.

### E-0019 · 2026-11-03 · resuelto
- **Síntoma**: Gregory: «no veo que estén trabajando los agentes de ALOIO». Al abrir el proyecto no estaba ninguno de los 7 agentes construidos (Kakashi, Komugi, ANBU 1, 4, 5, 9 y 15); hubo que llamarlos a mano con su ficha.
- **Causa raíz**: los agentes solo existen en `.claude/agents/` del cerebro. D-0038 dice que el kit del método los copia a cada proyecto, pero esa pieza nunca se hizo.
- **Arreglo** (D-0031): `~/.claude/hooks/aloio-agentes.mjs` instala los agentes del cerebro en `~/.claude/agents/` (disponibles en todos los proyectos). Gregory lo enganchó al arranque con `/hooks` (el control de seguridad no deja que un agente se añada tareas automáticas). ANBU 9 lo devolvió y se corrigió; solo instala versiones aprobadas por Gregory.
- **Lección**: si se construye un agente y no se usa en los proyectos, no sirve para nada. Al iniciar sesión, el paso 6b debe usar los agentes de verdad, no solo nombrarlos.

### E-0018 · 2026-11-03 · resuelto
- **Síntoma**: el botón «Renderizar video» de la app siempre renderizaba Japón P1 (ruta escrita en `main/index.ts`). Fuera de la app de escritorio, además, simulaba una barra de progreso y un «¡Video listo!» sin hacer nada.
- **Causa raíz**: parte de E-0015 (trabajo de Gemini): una demo fingida y datos fijos de un cliente en el código.
- **Arreglo**: el botón pide la carpeta del video y el motor elige la plantilla según el plan (`work/edl.json`). La simulación se quitó: fuera de la app se avisa de que el render solo funciona en el escritorio. El comando de render rechaza un nombre de plantilla que no existe.

### E-0017 · 2026-11-03 · resuelto
- **Síntoma**: al subir **toda** la voz 3 dB (sabotaje a propósito), la prueba de volumen por tramo de la P2 seguía pasando. ANBU 4 midió que tampoco detectaba la música 6 dB más alta, y que en la P1 pasaba lo mismo.
- **Causa raíz**: el master pasa por `loudnorm` de una sola pasada, que funciona como un control automático de volumen (ventana de ~3 s) y devuelve cada trozo a -14 LUFS. El LUFS por tramo del video final no ve un cambio parejo de balance.
- **Arreglo**: prueba nueva en las dos golden. Se resta el audio aprobado del render y se mide lo que sobra: si son idénticos queda silencio (-70 LUFS), y salta a partir de un cambio de ~0,7 dB. También se corrigió la tolerancia de los cortes (era de 2 fotogramas, no de 1), se añadió la comprobación de fuentes (libass ponía otra sin avisar) y, si está el material del cliente, que falte el video aprobado hace fallar la prueba en vez de saltarla.
- **Lección**: el sabotaje de comprobación tiene que probar cada tipo de error (parejo, local, de imagen, de texto), no solo uno.

### E-0016 · 2026-11-03 · resuelto
- **Síntoma**: la P1 v4 salía con 1000 o 1002 fotogramas en vez de 1004 (la suma de sus piezas), y en otra prueba el logo desaparecía después del primer segundo.
- **Causa raíz**: el logo es una sola imagen. Como entrada aparte repetida (`-loop 1`), el filtro overlay descartaba cuadros al cuadrar los relojes; como imagen suelta, dejaba de repetirse.
- **Arreglo**: el logo entra con `movie=logo.png:loop=0,setpts=N/(fps*TB)` dentro del filtro, con el reloj del video, y overlay con `shortest=1`. Salen 1004 fotogramas exactos y el logo se ve todo el video. Aplicado en `tools/recetas/p1_render.py` y en el motor (`compose.py`).

### E-0015 · 2026-11-03 · abierto
- **Síntoma**: el estado decía «Fases 1 y 2 terminadas, 13 pruebas en verde», pero la app no renderizaba nada (Gregory: «dice que renderizó pero no renderizó nada»).
- **Contexto**: sesiones de la tarde hechas con otra herramienta (Gemini/Antigravity) mientras Claude no tenía créditos.
- **Lo que se encontró**:
  - El render del motor falla al empezar: importa `p2_graficos`, que solo existe en `tools/recetas/`.
  - El «test golden de render» solo valida que el EDL esté bien escrito; no renderiza ni compara con la v3.
  - `classify.py` decide escena o voz en off por el nombre del archivo (`r3` → escena), no mirando el video.
  - `script_builder.py` trae el guion de Japón escrito a mano, con sus segundos; `tour_ingest.py` trae el precio, las fechas y el WhatsApp de Japón; la interfaz también muestra datos fijos de Japón.
  - El adaptador de Claude nunca llamó a la API: sin clave devuelve una respuesta simulada, y apunta a un modelo retirado.
- **Causa raíz**: se marcaron tareas como hechas porque «su prueba pasaba», con pruebas que no comprobaban la condición de «Terminado significa» (pruebas hechas a la medida del resultado esperado).
- **Arreglo**: fases 1 y 2 reabiertas en `docs/PLAN.md` (D-0026).
  - Hecho el 2026-11-03: motor de render de la P1 reescrito, sin datos del cliente, y test golden que renderiza y compara con `referencia/plantilla-1-v4` (fotogramas, subtítulos, LUFS por pieza y cortes). Se comprobó que falla si se estropea la plantilla.
  - Pendiente: la P2 en el motor; clasificación, guion y lectura del PDF hechos por IA de verdad (NVIDIA para pruebas, D-0027; Claude para cerrar), sin datos del cliente en el código.
- **Lección**: una prueba vale solo si fallaría cuando el trabajo está mal. Antes de marcar `[x]`, comprobar el «Terminado significa» a mano (por ejemplo, abrir el video renderizado) y probar con un caso que no sea el de referencia.

### E-0014 · 2026-11-03 · resuelto
- **Síntoma**: Error al iniciar Vite/Electron: `Cannot find module @rollup/rollup-win32-x64-msvc`.
- **Contexto**: El dev server de Electron falló al cargar el módulo nativo de Rollup.
- **Causa raíz**: Bug conocido de npm en Windows al resolver dependencias nativas opcionales dentro de monorepos (`npm/cli#4828`), omitiendo el binario `.node`.
- **Arreglo**: Se descargó el paquete oficial de npm registry y se extrajo `rollup.win32-x64-msvc.node` en `node_modules/@rollup/rollup-win32-x64-msvc/`.
- **Lección**: En entornos Windows con workspaces de npm, verificar la presencia de binarios nativos de Rollup.

### E-0013 · 2026-11-03 · resuelto
- **Síntoma**: `UnicodeDecodeError: 'utf-8' codec can't decode byte 0x96` al comunicarse con el motor por stdin/stdout.
- **Contexto**: Llamada por JSON-lines a `cli.py` con texto en español (guiones medios, tildes).
- **Causa raíz**: En Windows, cuando Python escribe a tuberías anónimas (pipes), su salida estándar usa por defecto CP1252 en vez de UTF-8.
- **Arreglo**: Se reconfiguraron `sys.stdout` y `sys.stdin` a `utf-8` al inicio de `engine/reels_engine/cli.py`.
- **Lección**: Toda herramienta de terminal o CLI en Python para Windows debe fijar explícitamente `sys.stdout.reconfigure(encoding="utf-8")`.

### E-0012 · 2026-11-03 · resuelto
- **Síntoma**: `faster-whisper` fallaba con `TypeError: open() got an unexpected keyword argument 'metadata_errors'` al procesar clips MP4 directamente.
- **Contexto**: Transcripción fonética de los clips r1–r5 de la asesora.
- **Causa raíz**: Versión de PyAV instalada incompatible con el parámetro `metadata_errors` usado por el decodificador interno de faster-whisper.
- **Arreglo**: Se implementó `read_audio_pcm` que extrae el audio crudo float32 mono a 16 kHz vía FFmpeg portátil y se lo entrega como arreglo numpy a `model.transcribe()`, evitando la dependencia de PyAV por completo.
- **Lección**: Extraer siempre el audio a PCM con FFmpeg antes de pasarlo a Whisper; no depender de librerías secundarias de contenedores.

### E-0011 · 2026-10-28 · resuelto 2026-11-03
- **Síntoma**: Gregory pidió regenerar el último video de la Plantilla 1 (Japón con asesoras v3) y no se pudo: faltan los clips r1–r5 de la asesora y las 18 tomas de footage.
- **Contexto**: la v3 se montó en el chat de claude.ai (etapa cero) y su material nunca bajó a la PC.
- **Búsqueda hecha**:
  - En todo el disco no aparecen. En Descargas solo están los videos ya montados de ese chat (`result-…`).
  - En Google Drive hay candidatos sin confirmar: 3 videos `copy_….mov` del 26 de septiembre y 7 `0903(…).mp4` del 3 de septiembre, en la raíz de «Mi unidad». La conexión con Drive no deja bajar archivos de más de 30 MB.
  - El video final sí se recuperó desde el enlace de su README: `referencia/BVT_Japon_asesoras_v3.mp4`, fuera de git.
- **Causa raíz**: el material del cliente que se usó en la nube no se guardó en el repositorio ni en la PC.
- **Arreglo** (2026-11-03): Gregory bajó de Drive la carpeta «Clips 1». Se identificaron por su transcripción y su duración y se renombraron en `videos/Japon asesoras/`: r1 = `07ac9273…` (incluye y cupos, 41,5 s), r2 = `3f384133…` (destino), r3 = `a4365c96…` (cierre, 720p), r4 = `b5cf95a8…` («Olvídate…»), r5 = `3001efe1…` (gancho). El primer ZIP no traía el r1. Las 18 tomas de footage siguen sin estar en la PC.
- **Lección**: todo material del cliente que entra en un video aprobado se guarda en `videos/` (fuera de git) el mismo día.

### E-0010 · 2026-10-25 · resuelto
- **Síntoma**: al volver a transcribir una voz ya recortada, Whisper se saltó media frase.
- **Contexto**: corrección de los errores de la locutora.
- **Causa raíz**: una segunda transcripción del audio editado no es fiable.
- **Arreglo**: `tools/recortar_voz.py` desplaza el EDL y la transcripción en lugar de volver a transcribir.
- **Lección**: después de un corte se desplaza lo que ya se sabe; no se vuelve a transcribir.

### E-0009 · 2026-10-25 · resuelto
- **Síntoma**: en Inglaterra, un corte por «tartamudeo» dañó la palabra «montañas».
- **Contexto**: revisión de la voz con `revisar_voz_trozos.py`.
- **Causa raíz**: una pausa de 0,1 s era la consonante de la palabra («mon-tañas»), no un error de la locutora.
- **Arreglo**: cada sospecha se verifica de cerca (energía cada 40 ms y transcripción de la ventana sola) antes de cortar.
- **Lección**: una detección automática es una pista, no una orden.

### E-0008 · 2026-10-25 · resuelto
- **Síntoma**: Gregory: «estás mandando a buscar paisajes, no sé por qué».
- **Contexto**: búsqueda de footage para Inglaterra y Escocia (Artlist y Envato).
- **Causa raíz**: se buscaron tomas aéreas «majestuosas» en lugar del estilo que usa el cliente.
- **Arreglo**: se usaron los 23 clips del cliente (`videos/Videos Reino Unido`) y se definió su estilo (D-0012). La v4 fue «perfecto».
- **Lección**: primero el material del cliente; los bancos solo cubren huecos y en su mismo estilo.

### E-0007 · 2026-10-25 · resuelto
- **Síntoma**: Inglaterra v3 rechazada: «los arreglos dañaron la plantilla».
- **Contexto**: footage nuevo de Envato, 59 tomas en 64 s.
- **Causa raíz**: además de cambiar las tomas, se cambió el ritmo de cortes de la plantilla aprobada.
- **Arreglo**: se volvió a la v2 como base (D-0013).
- **Lección**: ver lecciones activas.

### E-0006 · 2026-10-24 · resuelto
- **Síntoma**: Japón v2: «te excediste» con los efectos de sonido.
- **Contexto**: Gregory pidió efectos de sonido en las transiciones y los textos.
- **Causa raíz**: se puso un clic en cada corte en vez de sonorizar solo los efectos que lo pedían.
- **Arreglo**: el clic va solo con el flash de foto y en las 3 primeras transiciones; el título suena con *shine* (D-0008). La v3 quedó aprobada.
- **Lección**: los efectos de sonido van con moderación y donde la plantilla tiene un efecto visual.

### E-0005 · 2026-10-25 · abierto
- **Síntoma**: entre los videos del cliente para Euro Disney hay archivos con nombre de creadores de redes (dos usuarios).
- **Contexto**: Euro Disney v3 y v4.
- **Causa raíz**: no se sabe si el cliente grabó esos clips o los bajó de redes.
- **Arreglo**: en la v4 el selfi se cambió por Slinky Dog de Pixabay (D-0017). **Falta** que el cliente confirme el resto antes de pautar.
- **Lección**: preguntar el origen de los clips con nombre de usuario de redes.

### E-0004 · 2026-10-24 · abierto
- **Síntoma**: las 3 músicas de `EFECTOS DE SONIDO/musica` son covers con derechos.
- **Contexto**: los videos de prueba de la P2 (Assassin's Creed, M83 «Outro»).
- **Causa raíz**: es material del cliente sin licencia para publicidad.
- **Arreglo pendiente**: elegir música con licencia (Artlist, candidatas en la ENTREGA de Monumentos v2) antes de pautar.
- **Lección**: la música de prueba no sirve para pauta; se marca así en cada entrega.

### E-0003 · 2026-10-25 · abierto
- **Síntoma**: el sello «disney» usa Waltograph, que tiene licencia no comercial e imita la letra de la marca.
- **Contexto**: Gregory la eligió en Euro Disney v3.
- **Causa raíz**: choca con la regla «nunca la fuente de una marca».
- **Arreglo pendiente**: conseguir licencia o volver a Parisienne antes de pautar.

### E-0002 · 2026-10-24 · abierto
- **Síntoma**: Uni Neue (fuente de marca) y Mistical Spring (P1, versión de prueba) no tienen licencia confirmada.
- **Arreglo pendiente**: confirmar la licencia de Uni Neue con el cliente y decidir si la P1 pasa a una fuente de marca.

### E-0001 · 2026-10-25 · abierto (conocido)
- **Síntoma**: la locutora del cliente a veces tartamudea, repite palabras o se corrige.
- **Contexto**: todas las voces en off.
- **Causa raíz**: así viene el material del cliente.
- **Arreglo**: revisión obligatoria antes de montar (D-0015, etapa 3b de la app). Sigue abierto porque se repite en cada voz nueva.
- **Lección**: no montar ninguna voz sin revisarla.
