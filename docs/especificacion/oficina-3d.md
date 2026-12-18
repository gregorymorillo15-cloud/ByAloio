# La central de ALOIO · oficina 3D en vivo · diseño

> Reparto de salas aprobado por Gregory el 2026-10-28 («está bien, iniciemos con él»); versión estática sobria aprobada el mismo día (D-0062). Resultado: `central/oficina/edificio/`.
> **Cambio de Gregory sobre la sección 4:** nada de alfombras ni acentos de color por departamento; ambiente sobrio como la foto de referencia (grises, negro, madera y vidrio).
> Lo marcado **[decisión del constructor]** no lo decidió Gregory: lo propuso Claude y Gregory puede cambiarlo.

## 1. Qué es y para qué
La central de ALOIO es una **maqueta 3D del edificio, vista desde arriba con paredes bajas**, donde Gregory ve la empresa entera: cada área, cada puesto y, más adelante, qué hace cada agente y cada persona con sesión abierta (`CLAUDE.md`, sección 2; `estudio/plan-sistema-aloio.md`, panel visual).

**Decidido por Gregory:**
- **Estructura:** la de la foto de referencia `oFICINA ESTRUCUTRA/PHOTO-2026-10-23-18-40-57.jpg` (carpeta local de Gregory, fuera del repositorio): recepción, zona abierta de escritorios, despachos, sala de pantallas, servidores, almacén, cocina, baños, sala de reuniones, entrada, caseta de seguridad y aparcamiento. Esa foto es el modelo de un amigo de Gregory: **se toma la distribución y el estilo, no su modelo**. El rótulo «ArinsonCompany» no aparece.
- **Estilo:** el mismo de los personajes (caricatura 3D suave, bordes redondeados, colores lisos), hecho con los dos paquetes de Envato de Gregory.
- **En vivo (2026-10-28):** 3D en tiempo real en una página (camino «a» del plan), **con los ajustes necesarios para que se vea muy profesional**.
- **Primera entrega:** el **edificio vacío con sus salas y muebles**. Sin personajes ni datos.

## 2. Metas, lo que no es, y lo que sería un fracaso
**Metas de la primera entrega**
1. El edificio completo, con todas las salas de la referencia y sus muebles.
2. Se abre en el navegador y se puede girar, acercar y alejar con el ratón, sin salirse del edificio.
3. Cada área lleva su nombre y se nota a qué departamento pertenece.
4. Se ve profesional: luz suave, sombras de contacto, materiales cuidados y nada de aspecto de «juego barato».
5. Hay sitio para los 35 puestos de agente, aunque todavía estén vacíos.

**Lo que no entra en esta entrega:** personajes (ni jefes ni Ego), animaciones, conexión con Ego o con los agentes, cuentas de usuario, la bandeja «Te necesitan» y el cerebro con la araña dentro de la oficina.

**Sería un fracaso aunque funcione si:**
- Parece una copia del modelo del amigo de Gregory o lleva su nombre.
- Los muebles no casan con el estilo de los personajes y, al meterlos después, desentonan.
- Va lento o a saltos en la PC de Gregory.
- Hay que rehacerla entera para añadir después los personajes y los datos en vivo.

## 3. Reparto de las salas

> **Actualizado el 2026-10-28 (D-0064):** el reparto de abajo fue la primera propuesta. El plano definitivo pone Dirección al centro del fondo, el centro de control y servidores en una sola sala arriba a la izquierda (sin almacén), la espera de clientes debajo, Clientes y entrega abajo a la izquierda, Comercial y marca al fondo (donde iba la cocina), la cocina al fondo a la derecha y Recepción en el vestíbulo. Detalle: `central/oficina/edificio/LEEME.md`.
Propuesta **[decisión del constructor]**, siguiendo la referencia y el organigrama v2 (D-0055, D-0056). La referencia tiene salas de sobra para los seis departamentos.

| Zona de la referencia | Uso en ALOIO | Puestos |
| --- | --- | --- |
| Despacho de arriba a la izquierda | **Dirección**: Ego, que representa a Gregory | 1 (no cuenta en los 35) |
| Sala de pantallas | **Sala de control**: el estado de la empresa en pantallas grandes; más adelante, la bandeja «Te necesitan» | 0 |
| Zona abierta central (grupos de escritorios) | **Construcción**: Kakashi y 15 agentes | 16 |
| Recepción y sala de espera junto a la entrada | **Comercial y marca**: Jiraiya, Ventas, Contenido e Investigador de mercado en un grupo de mesas; Recepción en el mostrador | 5 |
| Despacho grande de la izquierda | **Clientes y entrega**: Shikamaru y 4 agentes | 5 |
| Tres despachos de la derecha | **Finanzas** (Nanami y 2), **Legal y registro** (Kurapika y 2) y **Estudio y método** (Netero y 2) | 9 |
| Sala de reuniones | Reuniones (mesa larga) | 0 |
| Sala de servidores | Servidores; más adelante, sitio natural para el cerebro con la araña | 0 |
| Almacén, cocina, baños, salida de emergencia, caseta, aparcamiento | Decorado, para que el edificio se sienta real | 0 |

Total de puestos de agente: 16 + 5 + 5 + 9 = **35**.

**Las personas no llevan puesto aparte (Gregory, 2026-10-28):** cada persona que se contrate queda representada por el **agente jefe** de su área, y Gregory por **Ego**. No se reservan escritorios extra. Ego Adjudicado y Ego Pixel Fund (D-0035) no llevan puesto en esta entrega **[decisión del constructor]**.

Cada puesto queda **marcado en el modelo** con un punto con nombre (por ejemplo `puesto_construccion_07`), para sentar ahí a cada agente más adelante sin mover muebles.

## 4. Cómo se ve
- **Muebles y objetos:** salen del segundo paquete (`business-illustration`): sillas, mesas, portátiles, fotocopiadora, plantas, reloj, ventana con persiana, carpetas y bolígrafos. Lo que no traiga (mesa de reuniones, servidores, pantallas grandes, sofá, mostrador, coches) se modela en Blender con el mismo estilo: formas redondeadas y colores lisos.
- **Paredes:** bajas, como en la referencia, y de cristal donde la referencia lo usa.
- **Colores:** la identidad visual de ALOIO todavía **FALTA** (`CLAUDE.md`, sección 2). Mientras tanto se usa una paleta neutra: suelos claros, madera, gris y azul marino del logo. Cada departamento lleva un **color de acento** (alfombra o franja en el suelo) **[decisión del constructor]**. Todos los colores viven en un solo sitio, para cambiarlos cuando haya marca.
- **Rótulo:** «ALOIO STUDIOS» en la fachada y «ByAloio» como firma, según la regla de uso de la marca.
- **Luz y acabado profesional:** la luz y las sombras suaves se **calculan una vez en Blender y se pegan a los muebles** («horneado»), así se ven ricas sin gastar la PC. En la página se añade un poco de sombra en las esquinas y un brillo suave en las pantallas **[decisión del constructor]**.
- **Cámara:** vista de maqueta desde arriba en diagonal. Se gira alrededor del edificio, se acerca y se aleja con límites, para no meterse bajo el suelo ni perder el edificio. Al hacer clic en un área, la cámara vuela hasta ella **[decisión del constructor]**.
- **Nombres de las áreas:** etiquetas limpias encima de cada área (por ejemplo «Construcción · Kakashi»).

## 5. Restricciones
- **Herramientas:** Blender 5.2.2 portátil, siempre con `-b --factory-startup --disable-autoexec` (D-0060). El edificio se arma con **programas de Python**, como los jefes, para poder rehacerlo sin trabajo a mano.
- **Página:** la oficina se dibuja en el navegador con **Three.js** (D-0190 (WEB)): Blender fabrica y hornea la luz; Three.js la muestra en vivo (cámara, clics en los agentes y, con Ego v1, los agentes moviéndose); el puente son archivos glTF (`.glb`). Descartadas por ahora Babylon.js (más pesada, pensada para videojuegos) y PlayCanvas (depende de su editor en línea). **Regla de oro:** antes de usarla se revisan sus fallos conocidos, se protege lo que aplique, no se deja a la vista qué tecnología ni qué versión es, y **se le explica a Gregory y se espera su sí**. Se usa una copia fija guardada en el repositorio, no cargada de internet.
- **Se abre con doble clic**, como el cerebro con la araña, sin servidor ni instalación **[decisión del constructor]**. Si el peso no lo permite, se avisa a Gregory antes de cambiarlo.
- **Rendimiento:** la PC donde se trabaja tiene **gráfica integrada** (Intel UHD 770), 16 GB de memoria y pantalla de 1920 × 1080. La oficina tiene que ir fluida ahí, porque es el caso más difícil. El edificio no debe pasar de unos **300 000 triángulos**, para dejar sitio a los 42 personajes de las entregas 2 y 3. Los muebles del paquete se aligeran sin que se note **[decisión del constructor; cifra a ajustar con pruebas]**.
- **Estilo frente a la foto:** de la foto se copia **solo la distribución de las salas**. Su aspecto realista y oscuro (servidores negros, coches de verdad) se pasa al estilo caricatura de los personajes.
- **Por piezas:** el edificio se arma y se guarda **por áreas**, cada una como pieza aparte. Hoy se abre todo junto con doble clic, pero así, cuando cada persona contratada vea solo su área (entrega 5), no hay que rehacerlo **[decisión del constructor]**.
- **Luz que cambia:** la luz horneada queda fija. Cuando la oficina cobre vida, los avisos se harán con brillos encima (pantallas que se encienden, el área que se resalta), sin cambiar la luz del edificio ni poner día y noche **[decisión del constructor]**.
- **Licencia:** los paquetes son de Envato Elements, con la suscripción de pago de Gregory. Los archivos originales no se suben a GitHub (D-0060). La oficina es privada (la central), no una página pública.
- **Dónde se guarda:** `central/oficina/edificio/`, con los modelos en Git LFS como los personajes, en la rama principal `main` (D-0154).
- **Personajes después:** los jefes pesan cerca de un millón de triángulos cada uno y habrá que aligerarlos para la oficina en vivo. Eso es de la entrega siguiente, pero el edificio se diseña desde ya pensando en ello.
- **Aligerar es requisito, no detalle (D-0190 (WEB)):** ningún modelo entra a la página sin pasar por el aligerado y su comprobación. Se hace en Blender, con programa, y deja: (1) menos triángulos sin que se note a la distancia de la cámara (la cifra por personaje y por escena se fija midiendo en la PC de Gregory y en un teléfono; hoy FALTA); (2) texturas más pequeñas y luz horneada; (3) el esqueleto y las poses conservados para animar después; (4) una medida antes y después (triángulos, peso del archivo y fluidez de la página) guardada junto al modelo; (5) el original intacto para fotos, y el aligerado como copia aparte. La skill propia de Blender para exportar a la web (D-0187 (WEB)) lo lleva como paso obligatorio.
- Los documentos del cerebro no se editan directamente: los cambios se le proponen a Gregory (`central/CLAUDE.md`).

## 6. Lo que queda a criterio del constructor
Medidas exactas, número de grupos de escritorios, forma de cada mueble modelado a mano, ajuste fino de la luz y de la cámara, nombres internos de los archivos y orden de trabajo. Cada elección visible se le enseña a Gregory con fotos antes de darla por buena, igual que se hizo con los jefes.

## 7. El proyecto completo, por entregas
Gregory quiere ver el proyecto entero antes de programar, no solo la primera entrega (`CLAUDE.md`, «Cómo me adapto», 2026-10-27). Las entregas que siguen se diseñan cada una con su propio documento, pero el edificio se hace pensando en todas:
1. **Edificio vacío con salas y muebles** (este documento).
2. **Los seis jefes y Ego** sentados en sus áreas, aligerados para ir en vivo, con sus poses de oficina (pendiente de D-0059).
3. **Los 35 agentes** en sus puestos, a medida que tengan personaje.
4. **La oficina cobra vida:** los agentes se encienden y se mueven según lo que hacen. Primero con lo que Ego lee de la bitácora (camino 1 de D-0054); después, en vivo desde la PC de Gregory (camino 2). Esto espera a Ego v1 y a la regla D-0048.
5. **Personas con sesión abierta** y la bandeja «Te necesitan» en la sala de control, con permisos por área (D-0057).
6. **El cerebro con la araña** en la sala de servidores (D-0061).

**Clientes en el edificio (idea de Gregory, 2026-10-28; anotada, sin hacer todavía):** cada proyecto de cliente abierto se ve como ese cliente **esperando dentro del edificio**. Sitio propuesto: el **vestíbulo acristalado** de la entrada (abajo a la izquierda, 7 × 2,5 m), convertido en **sala de espera de clientes** con unos 8 puestos de espera numerados (dos sofás enfrentados, dos sillones, mesa de centro, agua y rótulo «Clientes»). Está pegado a Clientes y entrega, con puerta directa: cuando el proyecto se entrega, Shikamaru sale a recibir al cliente. El sofá junto al mostrador de recepción queda para los **prospectos** (aún no contratan; los atiende Comercial). Entra en la entrega 4, con el sistema de estados.

## 8. Cómo se entrega la primera
1. Una lámina con la planta vista desde arriba y el reparto de salas, para que Gregory la apruebe antes de modelar los detalles.
2. Fotos del edificio desde varios ángulos.
3. La página en vivo, para abrir con doble clic.
4. Al aprobarla: decisión nueva en la bitácora (siguiente número libre) y nota en `estudio/plan-sistema-aloio.md`, propuestas a Gregory.
