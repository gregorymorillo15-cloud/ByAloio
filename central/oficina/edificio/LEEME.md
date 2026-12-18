# La central de ALOIO · el edificio

Maqueta 3D del edificio de la oficina, vista desde arriba con paredes bajas. Diseño y reparto de salas: `docs/especificacion/oficina-3d.md`. Aspecto **aprobado por Gregory el 2026-10-28** («ahora sí está perfecto», D-0062).

**Plano definitivo (D-0064):** centro de control y servidores (arriba izquierda), espera de clientes, Clientes y entrega (abajo izquierda, fachada de vidrio), Dirección al centro del fondo (Ego), Comercial y marca, baños, pasillo y cocina con la salida de emergencia (fondo derecha), Construcción en la zona abierta (Kakashi y cuatro islas), Recepción en el vestíbulo, sala de reuniones y los tres despachos de la derecha. Fotos actuales: `fotos/central_v3*.png` (edificio) y `fotos/central_jefes*.png` (con los siete sentados). `fotos_cerca.py` saca vistas de cerca de un edificio ya armado.

## Qué hay
- `fotos/central_v2.png` · **versión aprobada**: edificio vacío con salas y muebles, en ambiente sobrio (grises, negro, madera y vidrio), como la foto de referencia.
- `fotos/central_v1.png` · primera versión, con alfombras de color por departamento. Gregory la descartó por tener demasiado color; se guarda como historia.
- `fotos/central_jefes*.png` · prueba con los seis jefes aprobados (D-0059) de pie en sus áreas: vista general y tres de cerca (centro, derecha e izquierda).
- `modelos/central.blend` · el edificio aprobado en Blender (con Git LFS), con los moldes de los muebles dentro.
- `scripts/` · los programas que lo arman. Son herramientas de diseño y van en español, como los de los personajes (excepción de D-0060).
  - `muebles.py` · herramientas compartidas: traer muebles del paquete (enderezados, apoyados en el suelo y a medida real), piezas propias redondeadas y colores.
  - `construir.py` · arma el edificio completo y saca la foto.
  - `montar_jefes.py` · coloca a los seis jefes y saca las fotos con ellos.
  - `muestrario.py` · pone en fila los muebles del paquete para revisarlos.

## Cómo rehacerlo
Con Blender 5.2.2, siempre con `--disable-autoexec`:

```
blender -b --factory-startup --disable-autoexec --python scripts/construir.py -- <carpeta_business-illustration> <salida.blend> <foto.png> [muestras]
blender -b --disable-autoexec <salida.blend> --python scripts/montar_jefes.py -- ../personajes/modelos <con_jefes.blend> <foto.png> <foto_cerca.png> [muestras]
```

`muestras` es la calidad: 16 para un borrador rápido (menos de un minuto) y 128 para la foto final. En la PC de trabajo, sin tarjeta de video aparte, cada foto de cerca con los jefes tarda unos dos minutos y medio.

## Muebles
Del paquete **Business Illustration** de Envato Elements (misma suscripción de Gregory que los personajes; el paquete original se queda en su PC y no se sube): escritorio, silla de oficina, silla de visita, portátil, dos plantas, reloj, fotocopiadora y archivadores. Se descartaron la «planta grande» (lleva monedas de dólar) y la «lámpara» (es una bombilla de ideas). Todo lo demás se modela en los programas: paredes, vidrios, servidores, pantallas, mostrador, sofá, cocina, baños, coches, árboles y rótulo.

## Pendiente
- Más detalle (cocina, baños y almacén algo vacíos; armarios de los despachos aún en madera clara).
- Las cinco poses de oficina de cada jefe (sentado trabajando, informando, etc.) y mover a Kurapika un poco hacia dentro de su despacho.
- Ego, con diseño propio, en su escritorio de Dirección.
- Llevarlo a la página en vivo con Three.js (aligerar personajes, sección 5 del diseño): D-0190 (WEB).
