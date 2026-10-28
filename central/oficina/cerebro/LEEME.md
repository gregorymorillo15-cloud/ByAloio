# El cerebro con la araña

Página animada donde los documentos de este repositorio forman un **cerebro de puntos** y la **araña** lo recorre leyendo, uniendo enlaces y marcando los FALTA. Aspecto **aprobado por Gregory el 2026-10-28** (D-0061). Referencia: `estudio/referencias/arana-cerebro.md`.

## Dos arañas (Gregory elige después cuál queda)
- `cerebro-arana.html` · **la araña del reel**: cuerpo cian que brilla con núcleo rosa, 16 patas punteadas que tocan los puntos. Cómo se ve: `vista-muestra.png`.
- `cerebro-arana-alambre.html` · **la araña de alambre 3D**, como la animación spider1_plex que compró Gregory: patas largas como tubos grises con anillos de puntos en las articulaciones, abdomen de malla y tórax de puntos; camina moviendo las 8 patas por turnos y, mientras lee, tantea con las delanteras. Cómo se ve: `vista-alambre.png`.

Gregory vio las dos el 2026-10-28 y le gustan ambas; la elección queda pendiente (D-0061).

## Cómo verla
Abrir cualquiera de los dos archivos con doble clic: corre en el navegador, sin servidor ni instalación. Solo necesita internet para las letras (si no hay, usa letras del sistema).

## Cómo ponerla al día
Desde la raíz de ByAloio: `node central/oficina/cerebro/construir.js`. Vuelve a leer todos los documentos y rehace las dos páginas con los números del momento. Por ahora se corre a mano; cuando exista Ego, lo hará él (D-0048).

## Qué muestra
- **Cada documento es una estrella** en la zona de su carpeta, con el color de la carpeta. Estudio va al frente, la bitácora arriba atrás, proyectos y voz abajo, y la central en el cerebelo. Los que tienen FALTA llevan un aro rosa.
- **La araña** (cuerpo cian con núcleo rosa, 16 patas punteadas, hilo de seda) entra por `CLAUDE.md` y sigue los enlaces reales entre documentos. En cada uno se detiene a leer (más tiempo si es largo), tira hilos a los documentos que cita y marca «FALTA × N».
- **Arriba:** documentos leídos, enlaces, FALTA encontrados y una pestaña por carpeta, con su pregunta (por ejemplo «¿cada dato sale de un documento?»).
- **Abajo:** registro de lo que lee, avance por carpeta, radar de cobertura (documentos, FALTA y última decisión) y el código de la araña que se va escribiendo.

## Archivos
- `plantilla.html` · el diseño y la animación, con las dos arañas (la línea `ESTILO` elige cuál se dibuja; aquí se cambian también los colores o la forma del cerebro).
- `construir.js` · mete los datos del repositorio en la plantilla y genera las dos páginas.
- `cerebro-arana.html` y `cerebro-arana-alambre.html` · las páginas listas, generadas por `construir.js`.
