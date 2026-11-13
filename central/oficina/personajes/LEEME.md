# Personajes de la oficina · los seis jefes

Aspecto gráfico de los agentes jefe de la oficina 3D de ALOIO, **aprobado por Gregory el 2026-10-28** (D-0059). Los apodos son de anime (D-0056); cada personaje es un diseño propio inspirado en el original, con **ropa de calle** y **sin símbolos del anime**.

Láminas del equipo: `fotos/equipo_jefes_cuerpo.png` y `fotos/equipo_jefes_caras.png`.

| Jefe | Departamento | Cuerpo y pose del kit | Cómo se ve | Versión aprobada |
| --- | --- | --- | --- | --- |
| **Kakashi** | Construcción | Daniel presentando | Pelo plateado (copete ondulado con puntas detrás, elegido por Gregory), máscara marino de la nariz al cuello, párpados de aburrido, cicatriz en el ojo izquierdo, banda con placa lisa; saco verde oliva, camisa y pantalón marino | v4 |
| **Jiraiya** | Comercial y marca | Anthony presentando | Melena blanca larga en punta por la espalda, líneas rojas bajo los ojos, sin lentes ni barba, algo más alto; sobrecamisa roja, camiseta verde oliva, pantalón verde | v2 |
| **Shikamaru** | Clientes y entrega | Daniel presentando | Coleta alta en punta, mirada cansada, aretes de plata; saco gris carbón, camisa verde oliva | v2 |
| **Nanami** | Finanzas | Daniel con iPad | Pelo rubio peinado, lentes de marco grueso; traje beige, camisa azul, corbata dorada con manchas, reloj | v2 |
| **Kurapika** | Legal y registro | Daniel con maletín | Su etapa final del anime: traje negro, camisa blanca, corbata negra, ojos escarlata, flequillo rubio en puntas, arete con piedra roja, cadenas en los dedos de la mano derecha | v8 |
| **Netero** | Estudio y método | Anthony con laptop | Calvo con moño, barba blanca larga, bigote y cejas largas, algo más bajo; camisa blanca de lino, pantalón gris | v3 |
| **Ego** | Agente central; representa a Gregory (Dirección) | Daniel sentado en el escritorio | Sukuna en el cuerpo de Megumi: pelo negro en puntas, ojos rojos con un segundo par debajo, marca negra bajo cada ojo hacia el pómulo, sonrisa de superioridad, dos brazos; conjunto negro (saco, camisa carbón, pantalón y zapatos). Va sentado en su silla | v3, aprobada «por ahora» (D-0063) |

## Agentes (D-0065, D-0066)
Van sentados (cuerpos «sitting at the desk» del kit), con ropa normal en los colores de su personaje. Ninguno se parece a otro: cada cuerpo se usa dos veces con pelo, colores y rasgos distintos. Personajes femeninos: pecho grande y blusa en V. Programa: `scripts/agentes.py` (con `peinados.py` y `uniforme.py`); modelos en `modelos/agentes/`, fotos en `fotos/agentes/` (láminas `agentes_caras.png` y `agentes_cuerpo.png`).

| Agente | Puesto | Por qué ese nombre | Cuerpo | Cómo se ve |
| --- | --- | --- | --- | --- |
| **Hinata** (Naruto) | Recepción (Comercial y marca) | Amable y paciente, recibe a todos | Amelia | Pelo largo índigo con flequillo recto, ojos lavanda, chaqueta lila |
| **Nobara** (JJK) | Ventas | Directa y segura | Agnes | Melena corta castaño cobrizo, blusa blanca, pantalón negro |
| **Sai** (Naruto) | Contenido | Es artista: dibuja y crea | Daniel | Pelo negro corto, piel pálida, chaqueta gris, camisa roja |
| **Neji** (Naruto) | Investigador de mercado | Su mirada lo ve todo | Anthony | Pelo largo castaño con raya al medio, ojos lavanda, camisa crema |
| **Sakura** (Naruto) | Diagnóstico (Clientes y entrega) | Médica: encuentra el problema | Amelia | Pelo rosa a los hombros, ojos verdes, chaqueta roja |
| **Killua** (HxH) | Propuestas | Estratega rápido | Daniel | Pelo blanco esponjoso, ojos azules, chaqueta morada |
| **Gon** (HxH) | Seguimiento de entrega | No suelta algo hasta terminarlo | Anthony | Pelo negro verdoso en puntas altas, ropa verde |
| **Shoko** (JJK) | Soporte | La que cura lo que se rompe | Agnes | Melena castaño claro con flequillo de lado, ojos cansados, lunar, ropa gris |

Rehacer uno: copiar el cuerpo sentado del kit y correr `blender -b --factory-startup --disable-autoexec <copia.blend> --python scripts/agentes.py -- <salida.blend> <carpeta_fotos> <agente>`.

## Qué hay en esta carpeta
- `modelos/` · el archivo de Blender final de cada jefe (se guardan con Git LFS; para bajarlos hace falta `git lfs pull`). Se pueden abrir y girar en Blender, cambiar de pose o retocar a mano.
- `fotos/` · frente, tres cuartos y cara de cada jefe (fondo transparente, listas para ponerlas sobre la oficina).
- `scripts/` · los programas que arman a cada jefe a partir del kit. Son herramientas de diseño, en español (excepción anotada en D-0060).

## Cómo rehacer o cambiar un personaje
1. El kit base es el **Business Character Kit** de Envato Elements (licencia de la suscripción de Gregory, registrada para este proyecto). Está en la PC de Gregory; no se sube a GitHub.
2. Se copia el archivo del kit que dice la tabla (por ejemplo `Daniel presenting.blend`) y se corre el programa del jefe con Blender 5.2.2:
   `blender -b --factory-startup --disable-autoexec <copia_del_kit.blend> --python scripts/<jefe>.py -- <salida.blend> <carpeta_fotos> <prefijo>`
3. `--disable-autoexec` siempre: un archivo de Blender puede traer instrucciones escondidas. Los 20 del kit se revisaron el 2026-10-28 y no traen ninguna.

## Datos técnicos que conviene saber
- Los cuatro cuerpos del kit comparten el mismo esqueleto (72 huesos) y la misma cabeza; por eso una pose de un muñeco sirve para otro.
- Todo lo agregado (pelo, máscara, lentes, aretes, cadenas) va amarrado a los huesos, así que acompaña cualquier pose.
- Los modelos del kit pesan cerca de un millón de triángulos cada uno: sirven para fotos (camino «imágenes renderizadas» del panel visual); para 3D en vivo en la página habría que aligerarlos.

## Pendiente
- Ego: más pelo sobre las orejas y el marco de la silla del kit, que sigue azul.
- Las cinco poses de la oficina para cada jefe (trabajando, informando, esperando aprobación, aviso y libre).
- Nombres y aspecto de los agentes de cada equipo.
- Aligerarlos antes de ir a la página en vivo (Three.js), con programa, medida antes y después y el original intacto: D-0190 (WEB) y `docs/especificacion/oficina-3d.md`, sección 5.
