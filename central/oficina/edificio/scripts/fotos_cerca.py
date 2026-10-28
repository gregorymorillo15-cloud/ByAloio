# Fotos de cerca de una central ya armada, para revisar el detalle.
# Uso: blender -b --disable-autoexec <central.blend> --python fotos_cerca.py -- <carpeta> <prefijo> [muestras]
import bpy, sys, os

args = sys.argv[sys.argv.index("--") + 1:]
carpeta, prefijo = args[:2]
esc = bpy.context.scene
esc.cycles.samples = int(args[2]) if len(args) > 2 else 64
cam, obj = esc.camera, bpy.data.objects["objetivo"]
VISTAS = {  # nombre: (x, y, ancho de la vista en metros)
    "direccion": (13.5, 15.3, 10),
    "servidores_control": (3.5, 12.5, 12),
    "fondo": (17.0, 15.0, 14),
    "entrada": (12.0, 0.5, 16),
}
for nombre, (x, y, ancho) in VISTAS.items():
    obj.location = (x, y, 0.8)
    cam.location = (x - 3, y - 14, 15)
    cam.data.ortho_scale = ancho
    esc.render.filepath = os.path.join(carpeta, f"{prefijo}_{nombre}.png")
    bpy.ops.render.render(write_still=True)
