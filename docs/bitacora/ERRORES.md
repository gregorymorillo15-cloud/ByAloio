# Bitácora de errores

Cada error resuelto se anota en el momento, con su causa raíz. Leer las lecciones activas al iniciar cada sesión.

## Lecciones activas
_Causas que se han repetido 2 o más veces._

- **Un número de decisión se toma mirando lo que ya está en GitHub, y la decisión se sube en el momento** (E-0014, E-0016, E-0021 (WEB)). Antes de anotar una decisión, traer lo nuevo de GitHub (también `docs/bitacora/web/`); después de anotarla, subirla enseguida, para que la otra sesión la vea.
- **Lo aprobado en la web llega al repositorio el mismo día, y a la rama del cerebro** (E-0012, E-0018, E-0020 (WEB)). Cada decisión de claude.ai va como archivo a `docs/bitacora/web/`, en la rama que dice `RAMA-DEL-CEREBRO` de `estado-vivo`; si un documento cita una decisión que no está en el repositorio, el cerebro está incompleto y se corrige.
- **Antes de decir que algo falta o de proponer, revisar todas las fuentes del cerebro y de Gedo Mazo** (E-0009, E-0019 (WEB)). Buscar en `INDICE.md` y en `gedo-mazo/` antes de escribir FALTA o «el cerebro no dice».
- **Caracteres invisibles, barras invertidas y tabuladores nunca se cambian con `sed` ni con un `heredoc` de Bash** (E-0039, E-0040, E-0042). En el `sed` de GNU, `\u` pone en mayúscula la letra siguiente («Feff»), y un `heredoc` puede cambiar las barras dobles. **Las herramientas de escritura y edición del agente también convierten una forma «barra u XXXX» en el carácter real** (E-0042): un carácter invisible o de fin de línea queda escrito tal cual en el código. Para esos cambios se usa un programa que construya el carácter con números (`chr(…)` en Python, `String.fromCharCode(…)` en JavaScript) y, para dejar la forma visible en un archivo, el programa de `scratchpad` que reemplaza cada invisible por su forma escrita. Después se comprueba con `grep` o con las pruebas.
- **En SkillSpector manda la cobertura, no solo el riesgo** (E-0011, E-0044 y el `raise` largo con tilde del paso de Ego). Un encabezado con dos puntos sin comillas, un ejemplo de código con llaves y expresión regular o una línea larga con tilde dejan el texto sin leer y el riesgo sale en 0. Se mira siempre «revisó el … %»; si no es 100 %, se parte el archivo en copias para encontrar la línea y el ejemplo se escribe con palabras. Lo mismo con el filtro del examinador: los nombres de código con punto se escriben con palabras (E-0045).
- **Se afirma solo lo comprobado: una opción, una regla o lo que hace otra herramienta se explica desde su texto, su código o lo que Gregory muestra, nunca de memoria** (E-0046, E-0047). Si una opción remite a otra decisión, se abre esa decisión; si no se puede comprobar, se dice «no lo sé».
- **No reutilizar un campo para dos cosas distintas** (E-0005, E-0006). En la página del cerebro, `p` es la posición en 3D y `ruta` es la ruta del documento. Antes de usar un campo, comprobar qué guarda de verdad.

## Errores abiertos

- La clave de Pixabay se pegó en un chat compartido: regenerarla y no pegar claves en chats (lección heredada de Reels Studio).
- E-0050: el modo automático de Claude Code rechaza las llamadas a los agentes porque Context Mode las cambia después de su revisión (abierto; Gregory decide si apaga Context Mode o trabaja en Manual).

## Historial

### E-0053 · 2026-12-18 · resuelto
- **Síntoma**: en el paso 10 de Ego, la prueba `test_notes_never_reach_the_database` de ANBU 4 fallaba con el código ya hecho; el constructor la devolvió sin tocarla. Su dato de entrada («esperaWk3 sin forma ninguna») no llegaba a las notas, porque Ego solo copia la línea de espera cuando trae «· desde» con una fecha mala (D-0177): así la prueba no podía probar lo que decía.
- **Contexto**: sesión 2026-12-18 13:58, paso 10 de la fase 2.
- **Causa raíz**: la prueba se escribió antes del código, sin comprobar contra la regla ya vigente (D-0177) qué texto llega de verdad a las notas.
- **Arreglo**: ANBU 4 cambió el dato a «esperaWk3 sin forma · desde mañana» (`812063b`); las comprobaciones de la prueba siguen iguales. Kakashi comprobó que no rebaja lo que garantiza. Además, la IA citó por error «E-0039» para esta lección (era el número de Reels Studio, no el del cerebro); Kakashi lo encontró y se corrigió en la prueba y en `docs/planes/2026-12-18-revision-paso-10.md`.
- **Lección**: una prueba escrita antes del código puede estar mal; vuelve a ANBU 4, no se toca en la sesión principal (ya era lección activa). Nueva: los números de error de otro proyecto no se citan como si fueran del cerebro; antes de citar un E-, buscarlo en `docs/bitacora/ERRORES.md`.

### E-0052 · 2026-12-18 · resuelto
- **Síntoma**: en la tercera vuelta de los pasos 7 a 9 de Ego, la IA pidió solo ANBU 5 y ANBU 9 y llamó a Kakashi; Kakashi devolvió porque faltaba el segundo revisor de otro modelo, que el propio plan pedía (`docs/planes/2026-11-05-revision-pasos-7-9.md`: «revisión de ANBU 5, ANBU 9 y el segundo revisor»).
- **Contexto**: sesión 2026-12-18 13:58; el paso 9 lee la tabla de clientes pagados (dinero y datos de clientes).
- **Causa raíz**: la IA tomó la lista corta del final de la segunda ronda («vuelta corta de ANBU 5 y ANBU 9 y Kakashi») y no la regla general de D-0174 y `santa-method`: todo cambio que toca dinero, datos de clientes, llaves o herramientas de agentes lleva revisión doble con otro modelo, en cada vuelta y no solo en la primera.
- **Arreglo**: se lanzó el segundo revisor con Sonnet, sin ver las otras revisiones; Kakashi aprueba al recibir su resultado.
- **Lección**: al repartir una revisión, preguntarse primero si el cambio toca dinero, datos de clientes, llaves o herramientas de agentes; si sí, el segundo revisor de otro modelo va en cada vuelta, aunque la lista de la vuelta anterior no lo nombre.

### E-0051 · 2026-11-13 · resuelto
- **Síntoma**: Gregory pidió avanzar Reels Studio y la IA, desde la sesión abierta en ByAloio, empezó a preparar el trabajo de la app desde aquí (leyó su estado y su plan y trajo sus novedades de GitHub) y a anotarlo en el diario del cerebro. Gregory lo frenó: «¿acaso estamos trabajando en la app de videos desde byaloio?».
- **Contexto**: sesión 2026-11-13 08:26, tema 2.
- **Causa raíz**: la IA tomó el pedido como una tarea más de la sesión y no como un cambio de proyecto; la regla de que cada proyecto se trabaja en su propia ventana (memoria, reglas, agentes y bitácora propios) no está escrita en `/iniciar-sesion` ni en el paso 8 de cierre ligero, que habla de «otro proyecto» sin decir que va en otra ventana.
- **Arreglo**: no se cambió nada en Reels Studio (solo se leyó); la IA explicó cómo abrirlo en su ventana. Gregory dejó ese trabajo para después.
- **Lección**: si el pedido es de otro proyecto, decirlo en la primera respuesta y proponer abrirlo en su propia ventana de VS Code con su `/iniciar-sesion`; desde el cerebro solo se lee su estado.

### E-0050 · 2026-11-13 · abierto
- **Síntoma**: con el modo automático activo, cada llamada a un agente (ANBU 4) se rechazó: «a hook changed this call's input after auto mode reviewed it». Con el modo Manual, ANBU 4 corrió bien; al volver el modo automático, se rechazó otra vez.
- **Contexto**: sesión 2026-11-13 08:26, pruebas de `comprobar-estado.js` y de `proteger.js`.
- **Causa raíz**: el complemento Context Mode tiene un gancho que agrega texto a la llamada de cada agente después de que el revisor del modo automático la aprobó; el revisor ve una llamada distinta y la rechaza por precaución. No es un tema de permisos: la autorización de Gregory (sección 7, 2026-11-13) no lo salta. Que antes no pasara se explica, probablemente, por una actualización de Context Mode o del modo automático (sin comprobar).
- **Arreglo**: pendiente de Gregory: apagar Context Mode con `/plugin` (recomendado para no aprobar nada a mano) o trabajar en Manual cuando haya agentes.
- **Lección**: si el modo automático rechaza un agente por un gancho, no reintentar más de una vez; explicarle a Gregory la causa y la salida más corta una sola vez, y seguir con lo que no necesita agentes.

### E-0049 · 2026-11-05 · resuelto
- **Síntoma**: al arreglar los pasos 7 a 9, la IA eligió que un plan con casillas fechadas y sin fecha, sin saber cuándo cambió el plan, usara la última fecha escrita marcada «aproximada». ANBU 5 y el segundo revisor mostraron que daba un rojo falso («30 días quieto»); ANBU 10 mostró que una casilla vieja sin fecha volvía verde un proyecto parado.
- **Contexto**: sesión 2026-11-05 15:18, arreglo `b7b8955`.
- **Causa raíz**: un hueco de la regla se llenó con un valor supuesto en vez de FALTA; se miró la letra de D-0184 punto 2 y no la regla de fondo («ante la duda, FALTA») ni la especificación §2.2 (verde = tarea comprobada).
- **Arreglo**: devuelto por la revisión; D-0186 decide FALTA en ese caso y que una fecha aproximada nunca dé verde. Se aplica en la próxima sesión.
- **Lección**: cuando una regla no cubre un caso de cálculo, la elección por omisión es FALTA, no el valor más parecido; y se le pide a ANBU 4 la prueba de ese caso antes de escribirlo.

### E-0048 · 2026-11-05 · resuelto
- **Síntoma**: la rama `trabajo/2026-11-05-pasos-7-9` no tenía el código de los pasos 7 a 9 por encima de `main`: se separó antes del commit que lo sacó de `main` (`38ef55d`). Unirla habría dejado el código borrado.
- **Contexto**: arranque de la sesión 2026-11-05 15:18.
- **Causa raíz**: el código se sacó de `main` con un commit de borrado, y la rama de respaldo se había creado antes; la rama no «guarda» el código frente a ese borrado.
- **Arreglo**: se trajo el código a la rama nueva desde el commit `effbdb6` con `git checkout effbdb6 -- <archivos>` y se comprobó que daba las mismas 714 pruebas.
- **Lección**: al apartar código de `main` en otra rama, comprobar con `git log main..rama` y `git diff main rama --stat` que la rama de verdad lo tiene por encima de `main`.

### E-0047 · 2026-11-05 · resuelto
- **Síntoma**: la IA le dijo a Gregory que en Gemini sus agentes «no funcionan» porque son una función propia de Claude Code. Gregory mostró capturas de Reels Studio con Gemini 4 Argon donde aparece «Message from Kakashi Jefe de Construcción (kakashi)».
- **Contexto**: sesión del cerebro en la PC, preguntas de Gregory sobre los modelos de los agentes (D-0179).
- **Causa raíz**: se respondió de memoria sobre otra herramienta, sin comprobar; la herramienta de Gemini en VS Code sí carga las fichas de `~/.claude/agents/`.
- **Arreglo**: se corrigió en el momento. Lo que sigue abierto: con qué modelo trabaja el agente en Gemini (probablemente el de Gemini, sin examen con ese modelo, D-0170 (WEB)).
- **Lección**: lo que hace otra herramienta se comprueba (documentación, una prueba o lo que muestra Gregory) antes de afirmarlo; si no se puede comprobar, se dice «no lo sé».

### E-0046 · 2026-11-05 · resuelto
- **Síntoma**: al iniciar la sesión, la IA le explicó a Gregory la pregunta pendiente del paso 6 (D-0175) como «A: copiar solo la fecha; B: copiar la línea completa». Gregory eligió B por el contexto, pero B era otra cosa: dejar el filtro de hasta 20 números, espacios y guiones. Ninguna opción copiaba la línea.
- **Contexto**: inicio de sesión en la PC; la IA resumió la pregunta desde `ESTADO.md` y D-0175 («sigue como D-0171 punto 2») sin abrir D-0171 ni el código.
- **Causa raíz**: una opción que se define con una referencia («como D-0171») se explicó de memoria y no desde su texto.
- **Arreglo**: antes de anotar la respuesta se leyó D-0171 y `central/ego/status_file.py`, se le avisó a Gregory del error y se le preguntó de nuevo con las tres opciones reales y un ejemplo; eligió copiar la línea completa (D-0177).
- **Lección**: una opción que se presenta a Gregory se explica desde su texto y desde el código que la aplica, nunca desde un resumen; si remite a otra decisión, se abre esa decisión antes de explicarla.

### E-0045 · 2026-11-03 · resuelto en los exámenes; mejora del programa pendiente
- **Síntoma**: `scripts/examinador.js` se negó a mandar tres exámenes («tiene algo que parece una clave o una dirección de servidor») y, en otros intentos, los modelos no dejaron todas las líneas PUNTOS.
- **Contexto**: calificación de los exámenes de los agentes de Reels Studio, en la PC.
- **Causa raíz**: el filtro de direcciones toma por dominio cualquier palabra con punto cuya terminación existe como dominio de internet: `React.memo`, `con.backup`, `window.api` y `details.url`. Es una falsa alarma del filtro, no una clave. Lo de las líneas PUNTOS es variación del modelo gratuito: al reintentar, calificó bien.
- **Arreglo**: se encontró la línea con la función `textoSensible` del propio programa y esas palabras se escribieron con palabras («memo de React», «la función backup de la conexión»); los tres exámenes se calificaron. Los reintentos quedaron en un ciclo de hasta tres.
- **Lección**: en las claves y respuestas de examen, el código con punto se escribe con palabras. Pendiente (para ANBU 9 y Kakashi): que el filtro no tome por dominio un nombre de código entre comillas invertidas, sin aflojar la protección.

### E-0044 · 2026-11-03 · resuelto
- **Síntoma**: la versión adaptada de `construccion:react-testing` salió de SkillSpector con riesgo 0, pero revisada al 0 %: el escaneo no había leído nada. Las otras 32 skills de la tanda salieron al 100 %.
- **Contexto**: segundo escaneo de las skills adaptadas para los agentes de Reels Studio, en la PC.
- **Causa raíz**: una línea de ejemplo con llaves y una expresión regular entre comillas invertidas (`getByRole('button', { name: /renderizar/i })`) traba el lector fijo de SkillSpector, de la misma familia que E-0011 (encabezado con dos puntos sin comillas) y el `raise` largo con tilde del paso de Ego. Se encontró escaneando copias recortadas del archivo en la carpeta temporal (hasta la línea 24, 100 %; hasta la 25, 0 %).
- **Arreglo**: el ejemplo se escribió con palabras («`getByRole` con el papel «button» y el nombre visible «Renderizar»»); el escaneo volvió a salir al 100 %.
- **Lección**: el riesgo 0 no basta: se mira siempre la cobertura. Si sale por debajo del 100 %, se parte el archivo en copias para encontrar la línea, y los ejemplos de código raros se escriben con palabras.

### E-0043 · 2026-11-03 · resuelto
- **Síntoma**: al aplicar la regla nueva del paso 6 (el ejemplo de la plantilla nunca es un cobro real), fallaron dos casos del repositorio de prueba: `sin-plan` tenía como cobro «primer 50 % · 250 USD · 2026-11-10», el ejemplo exacto de la plantilla; y la primera versión de la regla de la espera («contiene "fotos de los productos"») atrapaba la espera real de `cliente-quieto` («las fotos de los productos de la ferretería»).
- **Contexto**: segunda ronda de ANBU 9 y del segundo revisor en el paso 6 de la fase 2, en la PC.
- **Causa raíz**: los casos de prueba del paso 4 se escribieron copiando los ejemplos de la plantilla del kit, y la regla de la espera comparaba por «contiene» en vez de por igualdad.
- **Arreglo**: el monto de `sin-plan` pasa a 280 USD (misma fecha, el cálculo de días no cambia) en `ESTADO.md`, `LEEME.md` y `tests/esperados.py`; la regla de la espera compara el «qué» exacto. Guardia nueva de ANBU 4 para la espera real. 621 pruebas pasan.
- **Lección**: los datos de prueba no copian los ejemplos de una plantilla; si una regla nueva los toca, se cambia el dato, nunca se apaga la prueba.

### E-0042 · 2026-11-03 · resuelto
- **Síntoma**: al escribir `scripts/examinador.js` y sus pruebas, varios caracteres invisibles quedaron escritos tal cual en el código (ANBU 9 lo señaló); un programa de ayuda escrito con «barra u 2028» se partió en dos líneas al ejecutarse; y un programa de Python pasado por `heredoc` perdió las barras dobles (`\\b` llegó como `\b`).
- **Contexto**: examinador de otro modelo (D-0173), en la PC.
- **Causa raíz**: la misma familia de E-0039 y E-0040: lo que el agente escribe pasa por capas que interpretan las barras invertidas. Además de `sed` y `heredoc`, las herramientas de escritura y edición convierten la forma escrita de un carácter en el carácter real.
- **Arreglo**: un programa que arma los caracteres con números y reemplaza cada invisible por su forma escrita; los cambios del código, con la herramienta de edición sobre texto sin barras raras. Las 74 pruebas pasan y `grep` ya no encuentra invisibles en los dos archivos.
- **Lección**: puesta al día la lección activa de los caracteres invisibles (tercera vez).

### E-0041 (WEB) · 2026-11-02 · resuelto
- **Síntoma**: el medidor de contexto (D-0153 (WEB)) marcó 94 % y 100 % en las sesiones de la PC, y Gregory sentía que subía «muy rápido».
- **Contexto**: sesiones en el panel de Claude Code dentro de VS Code.
- **Causa raíz**: dos fallos del cálculo de respaldo de `scripts/contexto.js`, más una suposición que no se comprobó:
  1. El panel de VS Code **no ejecuta la barra de estado** (`statusLine` solo funciona en la terminal de Claude Code; hay pedidos abiertos a Anthropic para que el panel la tenga). Sin barra, el aviso nunca recibe el porcentaje que calcula Claude Code y usa el cálculo de respaldo.
  2. Ese respaldo suponía una ventana de 200 mil tokens. Si el modelo de Gregory tiene la ventana grande, de 1 millón, el porcentaje salía hasta cinco veces más alto. Que marcara 100 % sin que Claude Code resumiera la sesión indica que pasó de 200 mil, cosa imposible en una ventana de 200 mil.
  3. El respaldo sumaba también los tokens de salida; Claude Code no los cuenta.
- **Arreglo**: el respaldo cuenta como Claude Code (sin salida) y busca el tamaño de la ventana en este orden: lo que da Claude Code, la variable `ALOIO_VENTANA_CONTEXTO`, un modelo con «[1m]» y lo aprendido (un modelo que alguna vez pasó de 200 mil tokens queda guardado con la ventana de 1 millón). Tres pruebas nuevas: 10 de 10 en `scripts/contexto.test.js` (29 de 29 con las de Gedo Mazo). Copiado también al kit del método.
- **Falta**: confirmar en la PC el tamaño real de la ventana con `/context` (dice «de 200k» o «de 1M»). Si es 1 millón, fijar `ALOIO_VENTANA_CONTEXTO=1000000` para que acierte desde el primer mensaje, sin esperar a aprenderlo.
- **Lección**: antes de entregar una pieza que depende de una función de Claude Code, comprobar en qué superficies funciona (terminal, panel de VS Code, web) y probar el camino de respaldo con datos reales, no solo con los de la prueba.
- **Comprobado en la PC el 2026-11-03:** Gregory confirmó que la ventana es de 1 millón; queda fijada con `ALOIO_VENTANA_CONTEXTO=1000000`.

### E-0040 · 2026-11-02 · resuelto
- **Síntoma**: al atender la revisión de ANBU 5 del paso 6, la marca BOM de `central/ego/status_file.py` quedó escrita como «Feff» (otra vez con `sed`); después, un programa de Python escrito con un `heredoc` no encontró el texto que debía cambiar porque los `\t` llegaron como tabuladores reales.
- **Contexto**: paso 6 de la fase 2 de Ego, en la PC.
- **Causa raíz**: la misma que E-0039: `\u` en el reemplazo de `sed` pone la letra siguiente en mayúscula; y escribir texto con barras invertidas a través de la terminal cambia lo escrito sin avisar.
- **Arreglo**: la herramienta de edición para el código y un programa de Python con `chr(0xFEFF)` y `chr(92)` para el BOM; `grep` confirmó `removeprefix("\ufeff")`, y las pruebas pasaron (521).
- **Lección**: subida a «Lecciones activas» (se repitió dos veces).

### E-0039 · 2026-11-02 · resuelto
- **Síntoma**: al subir el kit v4 desde copias temporales de los proyectos, Git no guardó nada («Author identity unknown»); y al cambiar con `sed` la marca BOM invisible por `\ufeff` en `ego/plan.py`, quedó escrito «Feff».
- **Contexto**: subida del kit v4 y arreglos de ANBU 5 en el paso 5 de la fase 2, en la PC.
- **Causa raíz**: la PC no tiene nombre de Git en la configuración global (el cerebro lo saca de otro lado), así que una copia nueva no sabe con qué nombre firmar; y en el `sed` de GNU, `\u` dentro del reemplazo significa «la letra siguiente en mayúscula».
- **Arreglo**: firmar con el mismo nombre que usan los cambios del cerebro (`git -c user.name=… -c user.email=…`); cambiar caracteres invisibles con un programa de Python que usa `chr(0xFEFF)`, nunca con `sed`. Las pruebas lo confirman (`test_bom_at_start_keeps_the_first_phase`).
- **Lección**: en una copia nueva de un repositorio, comprobar la firma antes de guardar; para caracteres invisibles o barras invertidas, un programa pequeño en vez de `sed`.

### E-0038 · 2026-11-02 · resuelto en parte
- **Síntoma**: la exportación de Gemini (Google Takeout, dos .zip de 2,1 GB y 280 MB) no traía los chats normales con Gemini; casi todo el peso eran imágenes y videos de Flow.
- **Contexto**: copia del historial de Gemini con el criterio de D-0160, en la PC.
- **Causa raíz**: Takeout guarda aparte los chats de Gemini, en «Mi actividad» → «Actividad en las Apps de Gemini». La carpeta «Gemini» de Takeout solo trae los Gems (instrucciones y documentos subidos); además vienen Gemini en Workspace, NotebookLM y Flow. Las respuestas de Workspace llegan en trozos (`text` es una lista de `{data}`), no en un solo texto.
- **Arreglo**: `scripts/historial-cerebro.py --gemini` lee esas cuatro partes (solo texto; de los documentos, el nombre) y las escribe en `aloio-historial/byaloio/gemini/`. Faltan los chats: Gregory pide en Takeout «Mi actividad», solo «Apps de Gemini».
- **Lección**: antes de leer una exportación, listar qué trae por dentro sin abrirla; en Google, los chats de Gemini se piden en «Mi actividad», no en «Gemini».

### E-0037 · 2026-11-02 · resuelto
- **Síntoma**: los dos archivos «manifest» de la exportación de claude.ai pesaban 1 y 2 KB y no traían conversaciones; al intentar bajar sus enlaces desde la terminal, claude.ai respondió 403 (prohibido).
- **Contexto**: primera copia del historial del cerebro (D-0080, D-0160), en la PC.
- **Causa raíz**: la exportación nueva de claude.ai llega en dos tiempos: el «manifest» es solo el índice con un enlace por cada .zip, y esos enlaces solo abren desde el navegador con la cuenta iniciada (vencen en 24 horas y pueden servir una sola vez). Además, dos cuentas dan .zip con los mismos nombres.
- **Arreglo**: una página local con los enlaces en orden y una carpeta por cuenta; Gregory los bajó desde el navegador.
- **Lección**: con una exportación de claude.ai, bajar los .zip desde el navegador, cada cuenta en su carpeta, el mismo día; la exportación cruda se queda fuera de Git.

### E-0036 · 2026-11-02 · resuelto
- **Síntoma**: los casos de prueba del paso 4 de la fase 2 no aparecían en Git y la revisión de llaves (`test_no_secrets`) se los saltaba.
- **Contexto**: paso 4 de la fase 2 de Ego (ANBU 4), en la PC.
- **Causa raíz**: la regla `datos/` de `central/.gitignore`, pensada para la base de Ego, escondía cualquier carpeta llamada `datos` en cualquier parte.
- **Arreglo**: los casos se guardaron en `central/tests/casos/`, y la regla quedó en `/datos/` (solo `central/datos/`).
- **Lección**: una regla para esconder archivos de Git se ancla a su carpeta (`/datos/`), no a un nombre suelto.

### E-0035 · 2026-11-02 · resuelto
- **Síntoma**: al marcar los pasos 1 y 2 en el plan de la fase 2, la orden `python -` respondió «Python was not found» y el commit salió sin el plan marcado.
- **Contexto**: cierre del paso 2 de la fase 2 de Ego, en la PC.
- **Causa raíz**: en la PC de Gregory no hay Python suelto (solo el de `uv`, dentro de `central/`); `python` abre el aviso de la tienda de Windows. Además, la orden se encadenó con `;` y no con `&&`, así que el commit siguió aunque el paso anterior falló.
- **Arreglo**: el plan se marcó con el editor y se guardó en un commit aparte.
- **Lección**: en la PC, Python solo con `uv run python` desde `central/`; para editar documentos, el editor; encadenar con `&&` cuando el paso siguiente depende del anterior. (E-0024 es la otra cara: la terminal de Gregory es PowerShell.)

### E-0025 · 2026-11-02 · resuelto
- **Síntoma**: el segundo escaneo de `construccion:error-handling` dio riesgo 0 pero revisó el 0 % del texto (aviso `static_parse_limit`); sin el 100 % la skill no puede entrar a Gedo Mazo.
- **Contexto**: adaptación de las skills de los ANBU 1, 4, 5, 9 y 15 para la fase 2 de Ego.
- **Causa raíz**: el lector fijo de SkillSpector no alcanzó a leer una línea del ejemplo de Python: un `raise` con un mensaje largo con tilde («FALTA la fecha del próximo cobro»). Se encontró probando copias recortadas en la carpeta temporal.
- **Arreglo**: mensaje más corto («FALTA la fecha de cobro») y nuevo escaneo: 100 %.
- **Lección**: si un escaneo sale con cobertura menor al 100 %, leer «Ledger Exceptions» del informe y partir el archivo hasta encontrar la línea; en los ejemplos de código, mensajes cortos.

### E-0024 · 2026-11-02 · resuelto
- **Síntoma**: al poner la llave de Ego, la terminal de Gregory respondió «El token '&&' no es un separador de instrucciones válido».
- **Contexto**: la orden escrita en el plan de la fase 1 (`read -rs EGO_GITHUB_TOKEN && export EGO_GITHUB_TOKEN`) es de Git Bash; la terminal que VS Code abre a Gregory es PowerShell 5.
- **Causa raíz**: las instrucciones para la PC de Gregory se escribieron para una sola terminal sin comprobar cuál usa él.
- **Arreglo**: versión para PowerShell (`Read-Host -AsSecureString`, que no muestra la llave ni la guarda en el historial) anotada junto a la de Git Bash en el plan de la fase 1 y en `ESTADO.md`.
- **Lección**: toda orden para la terminal de Gregory se da en PowerShell, o en las dos versiones; si su terminal empieza por `PS`, es PowerShell.

### E-0023 (WEB) · 2026-10-31 · resuelto
- **Origen**: copiado de `docs/bitacora/web/` el 2026-11-02; se numeró E-0018 (WEB) en la web y pasó a E-0023 (WEB) porque E-0018 ya lo usaba un error de la PC.
- **Síntoma**: Gregory no veía en la ficha de cargo de Sakura las piezas nuevas que sí estaban.
- **Causa raíz**: quedaron como última viñeta de una lista de permisos, en vez de en la tabla de habilidades.
- **Arreglo**: sección propia «Nuevo, aprobado en la web» con una tabla.
- **Lección**: lo nuevo que se le quiere mostrar a Gregory va en un lugar propio y visible, no al final de otra lista.

### E-0022 (WEB) · 2026-10-31 · resuelto
- **Origen**: copiado de `docs/bitacora/web/` el 2026-11-02; se numeró E-0017 (WEB) en la web y pasó a E-0022 (WEB) porque E-0017 ya lo usaba un error de la PC.
- **Síntoma**: GitHub rechazó una subida de la rama `ampliar-agentes`.
- **Contexto**: la copia de la nube se había puesto al día con una referencia vieja de la rama y no tenía el último cambio propio (la fila de OpenMAIC en la reserva).
- **Causa raíz**: se reinició la copia local sobre una referencia sin traer antes lo último de GitHub.
- **Arreglo**: se trajo lo último, se reaplicó el cambio encima y se subió; no se perdió nada.
- **Lección**: traer de GitHub justo antes de reiniciar la copia sobre la rama.

### E-0021 (WEB) · 2026-10-30 · resuelto
- **Origen**: copiado de `docs/bitacora/web/` el 2026-11-02; se numeró E-0016 (WEB) en la web y pasó a E-0021 (WEB) porque E-0016 ya lo usaba un error de la PC.
- **Síntoma**: la web iba a numerar D-0097 a D-0099 (OpenBot), pero en VS Code ya existían D-0097 a D-0115.
- **Contexto**: sesión web y sesiones de la PC el mismo día.
- **Causa raíz**: la misma de E-0014: cada sesión tomaba el siguiente número de su copia, sin mirar lo que la otra ya había usado.
- **Arreglo**: renumeradas a D-0116 (WEB) a D-0118 (WEB). Regla nueva pedida por Gregory: las decisiones de la web llevan «(WEB)», se numeran después de revisar el repositorio y llegan como archivo nuevo a `docs/bitacora/web/`; VS Code revisa esa carpeta antes de numerar (sección 6 de `CLAUDE.md`).
- **Lección**: **segunda vez que se repite la causa de E-0014: sube a «Lecciones activas»**: «Antes de dar un número de decisión, revisar el último número en el repositorio, en `DECISIONES.md` y en `docs/bitacora/web/`».

### E-0020 (WEB) · 2026-11-02 · resuelto
- **Origen**: copiado de `docs/bitacora/web/` el 2026-11-02.
- **Síntoma**: VS Code no encontraba las decisiones de la web D-0149 (WEB) a D-0148 (WEB) (E-0018 de la PC): la nota del blog de Anthropic citaba D-0125, D-0135, D-0136 y D-0140 (WEB) y no estaban en `docs/bitacora/web/`.
- **Contexto**: sesiones web del 30 de octubre al 2 de noviembre.
- **Causa raíz**: la web sí subió sus archivos a GitHub, pero en la rama `ampliar-agentes`, no en la rama del cerebro (`personajes-oficina`, según `RAMA-DEL-CEREBRO` de `estado-vivo`), que es la que lee VS Code. Nadie comprobó que la rama de la web fuera la del cerebro.
- **Arreglo**: el 2026-11-02 la web unió `ampliar-agentes` a `personajes-oficina`: 66 archivos nuevos (decisiones, errores, ideas a futuro, mapa ISO, registro de construcción, `AGENTS.md` y `GEMINI.md`, diarios) y los cambios pequeños sin choque (pasos 3b y 6b de `/iniciar-sesion`, una línea de `CLAUDE.md` y la sección de Freqtrade en `proyectos/egos.md`). En los choques se dejó lo de la PC (páginas del cerebro en `central/oficina/cerebro/`) o se juntaron ambas partes (tabla de `docs/bitacora/web/LEEME.md`); el índice se rehízo.
- **Lección**: la web guarda siempre en la rama del cerebro que dice `RAMA-DEL-CEREBRO` (regla 2b de `docs/bitacora/web/LEEME.md`); al terminar, comprueba que el archivo se ve en esa rama.

### E-0019 (WEB) · 2026-10-31 · resuelto
- **Origen**: copiado de `docs/bitacora/web/` el 2026-11-02.
- **Síntoma**: al explicar cómo bajar el gasto de IA, se le dijo a Gregory que el cerebro no decía qué modelo usa cada tarea (FALTA). Al revisarlo, Ego ya elige el modelo según lo difícil de la tarea (`ego:cost-aware-llm-pipeline`).
- **Contexto**: respuesta sobre ahorro de IA, antes de D-0129 (WEB).
- **Causa raíz**: se afirmó que algo faltaba sin buscarlo antes en el cerebro y en Gedo Mazo; se respondió con lo que ya estaba en la conversación.
- **Arreglo**: se revisó la skill y se corrigió en la siguiente respuesta y en D-0129 (WEB) («lo que falta es extender la regla de Ego a los demás agentes»).
- **Lección**: antes de escribir FALTA o «el cerebro no dice», buscarlo (`INDICE.md`, `gedo-mazo/`). Es de la misma familia que E-0009 (proponer sin revisar todas las fuentes): **segunda vez, propuesta para «Lecciones activas»**: «Antes de decir que algo falta o de proponer, revisar todas las fuentes del cerebro y de Gedo Mazo».

### E-0018 · 2026-11-02 · resuelto
- **Síntoma**: la nota de la vigilancia del blog de Anthropic (2026-11-02) cita D-0125 (WEB), D-0135 (WEB), D-0136 (WEB) y D-0140 (WEB), que no están en `DECISIONES.md` ni en `docs/bitacora/web/`.
- **Contexto**: cierre de la sesión de la fase 1 de Ego, en la PC.
- **Causa raíz**: las decisiones se tomaron en claude.ai y no se dejaron como archivo en `docs/bitacora/web/` (la regla de esa carpeta lo pide).
- **Arreglo**: resuelto el 2026-11-02 (E-0020 (WEB)): la web sí había subido sus archivos, pero a la rama `ampliar-agentes`; los unió a `personajes-oficina` y la PC los pasó ese día a `DECISIONES.md` (D-0121 (WEB) a D-0150 (WEB); D-0119 (WEB) y D-0120 (WEB) pasaron a D-0149 (WEB) y D-0150 (WEB)). Antes: Gregory le pide a la sesión de la web que suba sus archivos de decisiones a `docs/bitacora/web/`; al traerlos, se pasan a `DECISIONES.md`. Gregory (2026-11-02): mientras tanto, la marca «(WEB)» distingue las que repiten número; al pasarlas, la que choque con una de la PC recibe el siguiente número libre y se anota su número viejo.
- **Lección**: ver la lección activa «Lo aprobado en la web llega al repositorio el mismo día».

### E-0017 · 2026-10-30 · resuelto
- **Síntoma**: tras subir `REGULARIZAR-METODO-ALOIO.md` a los cuatro proyectos, `scripts/verificar-cerebro.sh` avisa que los cuatro tienen en GitHub cambios que el cerebro no tiene.
- **Contexto**: tarea 9 de la fase 1 de Ego (método v2, D-0120), desde copias temporales en la PC.
- **Causa raíz**: el aviso al cerebro lo hace el gancho de cada proyecto al subir; las copias temporales no lo tienen.
- **Arreglo**: ninguno hace falta: el aviso se pone al día solo en la próxima subida de cada proyecto, que es justamente cuando su agente aplica la v2. Hasta entonces el aviso es esperado.
- **Lección**: al subir algo a un proyecto desde fuera de su carpeta de trabajo, decir de antemano que el cerebro avisará de ese cambio.

### E-0016 · 2026-10-30 · resuelto
- **Síntoma**: la decisión de la PC «plan de la fase 1 aprobado» y una de la web («OpenBot») salieron las dos como D-0116.
- **Contexto**: sesión de la fase 1 de Ego en la PC mientras Gregory trabajaba en claude.ai.
- **Causa raíz**: la de la PC se anotó pero no se subió; la web revisó el repositorio, no la vio y tomó el mismo número. Es la segunda vez (E-0014).
- **Arreglo**: la de la PC pasó a D-0119 (las de la web se citan entre sí); se anotó en las dos. La web ya marca sus decisiones con «(WEB)» y las deja en `docs/bitacora/web/`.
- **Lección**: lección activa «Un número de decisión se toma mirando lo que ya está en GitHub, y la decisión se sube en el momento».


### E-0015 · 2026-10-30 · resuelto
- **Síntoma**: al cerrar la fase 0, la verificación del cerebro decía «el índice no está al día» justo después de rehacerlo, y el índice incluía un archivo de mypy de `central/.venv` y el registro temporal de la construcción.
- **Contexto**: fase 0 de Ego, en la PC.
- **Causa raíz**: `scripts/indice-cerebro.js` solo saltaba `.git` y `node_modules`; con `central/` aparecieron carpetas de herramientas y registros temporales que no son parte del cerebro.
- **Arreglo**: el índice y los dos programas de las páginas del cerebro (`construir.js` y `construir-operable.js`) saltan también `.venv`, `.superpowers` y las cachés de Python (2026-10-30).
- **Lección**: cuando un repositorio suma código con su propio entorno, revisar que los programas que recorren carpetas sepan qué saltar.

### E-0014 · 2026-10-30 · resuelto
- **Síntoma**: la sesión de la PC y la de la nube usaron a la vez el número D-0111 para decisiones distintas; al unir el trabajo hubo choque en `DECISIONES.md`.
- **Contexto**: trabajo en paralelo en la PC (fase 0 de Ego) y en la nube (skills de RD).
- **Causa raíz**: cada sesión toma el siguiente número libre de su copia, sin saber que la otra también está anotando.
- **Arreglo**: se respetó el número de la que subió primero (D-0111, skills de RD) y se renumeraron las de la PC a D-0112 y D-0113 en todos sus archivos.
- **Lección**: cuando hay dos sesiones abiertas, traer lo nuevo de GitHub justo antes de anotar una decisión; si chocan, gana la que subió primero y la otra renumera.

### E-0013 · 2026-10-30 · resuelto
- **Síntoma**: al revisar las 680 skills para Finanzas y Legal se dejaron fuera `tax`, `payroll-operations`, `employment-compliance`, `excel-author` y `3-statement-model` por estar «pensadas para Estados Unidos»; Gregory señaló que lo que traen es el oficio, que sirve en cualquier país.
- **Contexto**: definición de las skills de República Dominicana, en la nube.
- **Causa raíz**: se juzgó cada skill por su país y no por el oficio que enseña.
- **Arreglo**: D-0111: el oficio sale de esas skills y la capa de RD, de las investigaciones.
- **Lección**: al revisar una skill de otro país, separar el oficio (se usa) de las reglas locales (se reemplazan con las de RD).

### E-0012 · 2026-10-30 · resuelto
- **Síntoma**: al llenar Gedo Mazo no se pudo saber qué 127 skills se aprobaron el 2026-10-30 para los jefes, los ANBU y los otros 18 agentes (D-0102), ni las fichas completas de los agentes.
- **Contexto**: pieza 0, en la PC de Gregory.
- **Causa raíz**: esas listas y las fichas se escribieron solo en documentos de Claude hechos desde la nube; al repositorio llegaron únicamente los enlaces, y desde la PC esos documentos no se pueden abrir.
- **Arreglo**: el 2026-10-30, desde la nube, se copiaron tal cual a `gedo-mazo/agentes/empresa/aprobado-2026-10-30/` las tres listas de skills (42 + 34 + 51 = 127), las cinco fichas por departamento, la ficha de Ego y el guion de Recepción. Desde entonces la fuente de verdad es el repositorio; los documentos de Claude quedan para leer y comentar. Falta repartir cada ficha en `gedo-mazo/agentes/empresa/<departamento>/` durante la pieza 0.
- **Lección**: lo aprobado se guarda en el repositorio, no solo como enlace a un documento externo.

### E-0011 · 2026-10-30 · resuelto
- **Síntoma**: las nueve skills de Ego ya adaptadas salieron de SkillSpector con riesgo 0, pero revisadas al 0 %: el escaneo no había leído nada.
- **Contexto**: pieza 0, segundo escaneo de las skills traducidas para Gedo Mazo.
- **Causa raíz**: el encabezado de cada `SKILL.md` tenía frases con dos puntos sin comillas, y eso lo rompe; SkillSpector no pudo leerlo y no lo dijo como fallo, solo como «parcial».
- **Arreglo**: cada valor del encabezado va entre comillas; el segundo escaneo salió revisado al 100 % y sin avisos. La aduana de `gedo-mazo/CATALOGO.md` exige ahora el segundo escaneo con cobertura del 100 %.
- **Lección**: un puntaje bajo no basta: mirar también cuánto revisó el escaneo («cobertura») antes de creerle.

### E-0010 · 2026-10-30 · resuelto
- **Síntoma**: en la PC de Gregory, cada arranque avisaba que el índice del cerebro no estaba al día; al rehacerlo salía idéntico.
- **Contexto**: inicio de sesión en Windows (Git guarda los archivos con saltos de línea CRLF).
- **Causa raíz**: `scripts/indice-cerebro.js --revisar` comparaba el texto exacto: el índice nuevo tenía saltos LF y el guardado, CRLF.
- **Arreglo**: la revisión ignora esa diferencia de saltos de línea; el aviso desapareció.
- **Lección**: lo que compara archivos debe probarse también en la PC de Gregory (Windows), no solo en la nube.

### E-0009 · 2026-10-30 · resuelto
- **Síntoma**: la ficha de Ego llevó solo skills de ECC y de una parte de headcount. Gregory preguntó si de verdad se habían analizado todas.
- **Contexto**: especialidades propias de Ego, en la nube.
- **Causa raíz**: se reusó la asignación de D-0049 y se revisó solo el departamento de oficina del director de headcount, sin mirar los otros quince ni las skills de Hermes Agent, que es el modelo de Ego (D-0081).
- **Arreglo**: se revisaron las 680 skills de las tres fuentes y entraron 21, cada una atada a una especialidad (D-0101).
- **Lección**: antes de asignarle skills a un agente, revisar todas las fuentes de Gedo Mazo (ECC, headcount, Hermes y las que se sumen) contra cada función del puesto, y decir cuáles se miraron y quedaron fuera.

### E-0008 · 2026-10-29 · resuelto
- **Síntoma**: se propuso «Mei Mei» para el Guardia de operación y, minutos después, para el Contador; Gregory preguntó si no se había usado ya.
- **Contexto**: nombres de los agentes de Seguridad y de Finanzas en la misma sesión.
- **Causa raíz**: se eligió el nombre para el primer puesto sin mirar qué otros puestos faltaban por nombrar, y luego se descubrió que encajaba mejor en otro.
- **Arreglo**: se explicó el cambio, Gregory aprobó Mei Mei como Contador y Tengen como Guardia (D-0085, D-0089).
- **Lección**: antes de proponer nombres, listar todos los puestos que faltan y los nombres ya usados, y repartirlos de una vez.

### E-0004 · 2026-10-29 · resuelto
- **Síntoma**: se le dijo a Gregory que ADJUDICADO tenía la rama `portal-proveedor` sin unir y que J-ROD tenía `fix/rebotes-y-tarjetas-claras` sin unir. Las dos ya estaban unidas a `main`.
- **Contexto**: primeras pruebas del estado en vivo (D-0079), desde copias de los repositorios bajadas a medias (sin historia completa).
- **Causa raíz**: con la historia recortada, Git no puede saber si una rama ya se unió; la de J-ROD se miró directo en GitHub en vez de en el cerebro, que decía bien «ninguna».
- **Arreglo**: `cerebro.sh` trae todas las ramas antes de contarlas; se comprobó con historia completa que las dos están unidas.
- **Lección**: responder desde el cerebro; antes de afirmar que una rama está sin unir, comprobarlo con la historia completa.

### E-0003 · 2026-10-29 · resuelto
- **Síntoma**: se le dijo a Gregory que faltaba aplicar el método en J-ROD, Reels Studio y ADJUDICADO, cuando él ya lo había hecho el 2026-10-28.
- **Contexto**: revisión de «todo está conectado».
- **Causa raíz**: la revisión se hizo con `ESTADO.md` y las fichas de `proyectos/` del cerebro, que no se actualizaron cuando los proyectos aplicaron el método; no se abrieron los repositorios de los proyectos.
- **Arreglo**: se revisaron los cinco repositorios y `aloio-historial`; se actualizaron las fichas de proyectos, el plan maestro y `ESTADO.md`.
- **Lección** (corregida por Gregory): el error no fue leer el cerebro, sino que el cerebro no se enterara. El cerebro debe estar siempre al día para que baste con consultarlo. Arreglo de fondo: conexión en vivo (D-0079).

<!-- Añadir entradas nuevas arriba. Siguiente id: E-0008 -->

### E-0007 · 2026-10-29 · resuelto
- **Síntoma**: el aviso de cierre decía que había un cambio sin subir, aunque ya estaba en GitHub.
- **Contexto**: copia del repositorio en la nube, clonada con la dirección vieja (`byaloio` en minúsculas) y solo con la rama principal.
- **Causa raíz**: GitHub movió el repositorio a `ByAloio`; la copia solo seguía la rama principal, así que no veía la rama `personajes-oficina` de GitHub.
- **Arreglo**: dirección nueva del repositorio y seguimiento de todas las ramas (`git remote set-url` y `remote.origin.fetch`).
- **Lección**: si un aviso dice que falta subir algo, comprobar primero en GitHub (`git ls-remote`) antes de volver a subir.

### E-0006 · 2026-10-29 · resuelto
- **Síntoma**: en el piloto del cerebro operable, al buscar un documento por su ruta no aparecía ninguno, y el panel no podía mostrar la ruta.
- **Contexto**: piloto `cerebro-operable.html`, nuevo, hecho a partir de la plantilla del cerebro.
- **Causa raíz**: la plantilla reemplaza el campo `p` (la ruta del documento) por su posición en 3D. Es la **misma causa de E-0005**.
- **Arreglo**: la ruta se guarda en un campo propio, `ruta`, y se usa ese en la búsqueda, el panel y los enlaces. Se detectó en la prueba del navegador, antes de entregarlo.
- **Lección**: la causa se repitió dos veces; queda en «Lecciones activas».

### E-0005 · 2026-10-28 · resuelto
- **Síntoma**: en la primera prueba de la página del cerebro, la araña no encontraba `CLAUDE.md` para empezar y el programa se detenía.
- **Contexto**: al dar a cada documento su lugar en el cerebro.
- **Causa raíz**: el campo con la ruta del documento se reemplazó por sus coordenadas, y la búsqueda seguía usando ese campo.
- **Arreglo**: se busca por el nombre del documento (`plantilla.html`, función `recorrido`). Se detectó antes de publicar porque se corrió la lógica de la página por separado.
- **Lección**: no reutilizar un mismo nombre de campo para dos cosas distintas; probar la lógica sin la parte gráfica antes de mirarla.

### E-0004 · 2026-10-28 · resuelto
- **Síntoma**: Gregory vio a Kurapika y lo tomó por una mujer; también dijo que no se parecía al personaje.
- **Contexto**: personajes de los jefes en Blender; Kurapika con melena hasta la quijada, arete largo, pose caminando y saco azul genérico.
- **Causa raíz**: se buscó parecido solo con rasgos sueltos (pelo y arete) sin revisar cómo se leía el conjunto; los rasgos finos del personaje, sumados al estilo del kit, lo feminizaban.
- **Arreglo**: versión de su etapa final (traje negro, corbata), ojos escarlata, cadenas en la mano derecha, flequillo en puntas y lados más cortos (D-0059).
- **Lección**: en cada personaje, mirar la lámina completa y preguntarse si se reconoce a primera vista y si se lee como el personaje (incluido si es hombre o mujer); priorizar sus rasgos más icónicos.

### E-0003 · 2026-10-28 · resuelto
- **Síntoma**: la primera foto de Kakashi salió con la pizarra de la pose, un cuarto gris de fondo y el muñeco descentrado.
- **Contexto**: programa que limpia la pose del kit antes de vestir al personaje.
- **Causa raíz**: se borraron solo las piezas sin «padre», pero la pizarra colgaba de otra pieza; y el fondo venía del ambiente propio del archivo del kit.
- **Arreglo**: se borra todo lo que no pertenezca al esqueleto del personaje y se pone un fondo propio (`scripts/comun.py`, `quitar_utileria` y `fotos`).
- **Lección**: al limpiar un archivo del kit, decidir por pertenencia al esqueleto, no por si la pieza tiene padre; revisar siempre la primera foto antes de seguir.

### E-0002 · 2026-10-28 · resuelto
- **Síntoma**: en la sesión se dieron dos datos sin comprobar: que Reels Studio era solo Python (su app de escritorio es Electron con React y TypeScript) y que la regla de explicar por qué se rechaza un cliente era D-0012 (D-0012 es «Dos líneas de negocio»).
- **Contexto**: etapa cero, armando el organigrama y la lista de lo delicado con los repositorios recién conectados.
- **Causa raíz**: se respondió desde un vistazo (conteo de archivos) o de memoria, sin leer la fuente (el `CLAUDE.md` del proyecto, `DECISIONES.md`).
- **Arreglo**: se corrigió en la conversación y en D-0052 y D-0057.
- **Lección**: antes de afirmar el número de una decisión o el stack de un proyecto, leer la fuente; si no se leyó, decirlo.

### E-0001 · 2026-10-27 · resuelto
- **Síntoma**: al analizar la investigación de Gemini se presentó como urgente la fecha de la facturación electrónica.
- **Contexto**: primera lectura de la guía operativa.
- **Causa raíz**: no se aclaró que esa fecha aplica a quien ya tiene RNC; ALOIO aún no está registrada.
- **Arreglo**: se corrigió en la conversación y en `estudio/formalizacion.md` quedan las dos fechas por confirmar.
- **Lección**: antes de marcar algo como urgente, comprobar si aplica a la situación real de ALOIO.
