# Bitácora de errores

Cada error resuelto se anota en el momento, con su causa raíz. Leer las lecciones activas al iniciar cada sesión.

## Lecciones activas
_Causas que se han repetido 2 o más veces._

- **No reutilizar un campo para dos cosas distintas** (E-0005, E-0006). En la página del cerebro, `p` es la posición en 3D y `ruta` es la ruta del documento. Antes de usar un campo, comprobar qué guarda de verdad.

## Errores abiertos

- La clave de Pixabay se pegó en un chat compartido: regenerarla y no pegar claves en chats (lección heredada de Reels Studio).

## Historial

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
