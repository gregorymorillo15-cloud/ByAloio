# Coloca a los seis jefes aprobados (D-0059) en sus áreas de la central y saca la foto general y una de cerca.
# Uso: blender -b --disable-autoexec <central.blend> --python montar_jefes.py -- <carpeta_modelos> <salida.blend> <foto_general.png> <foto_cerca.png> [muestras]
import bpy, sys, os

args = sys.argv[sys.argv.index("--") + 1:]
modelos, salida, foto, foto_cerca = args[:4]
muestras = int(args[4]) if len(args) > 4 else 128
esc = bpy.context.scene

ESCALA = 0.6     # el kit mide unas 3,5 unidades de alto: algo más grandes que a tamaño real, para que se lean en la vista general
PIES = 2.42      # en el kit los pies están a z = -2,42
# jefe: (x, y, giro en grados). De pie junto a los puestos de su área, mirando al frente.
JEFES = {
    "kakashi": (12.25, 9.25, 0),   # Construcción, en el pasillo entre las dos primeras islas
    "jiraiya": (18.3, 3.8, 0),     # Comercial y marca, junto a su isla
    "shikamaru": (1.7, 4.2, 0),    # Clientes y entrega
    "nanami": (29.25, 11.5, 0),    # Finanzas
    "kurapika": (29.25, 7.0, 0),   # Legal y registro
    "netero": (29.25, 2.5, 0),     # Estudio y método
}

grupo = bpy.data.collections.new("jefes")
esc.collection.children.link(grupo)
for nombre, (x, y, giro) in JEFES.items():
    ruta = os.path.join(modelos, nombre + ".blend")
    with bpy.data.libraries.load(ruta, link=False) as (origen, destino):
        destino.objects = list(origen.objects)
    ancla = bpy.data.objects.new("jefe_" + nombre, None)
    grupo.objects.link(ancla)
    for o in destino.objects:
        if o is None or o.type in {"CAMERA", "LIGHT"}:
            continue
        grupo.objects.link(o)
        if o.parent is None:
            o.parent = ancla
    ancla.location = (x, y, PIES * ESCALA)
    ancla.rotation_euler = (0, 0, giro * 3.14159265 / 180)
    ancla.scale = (ESCALA, ESCALA, ESCALA)
for o in list(bpy.data.objects):  # cámaras y luces que vinieron con los modelos
    if o.type in {"CAMERA", "LIGHT"} and o.name not in esc.objects:
        bpy.data.objects.remove(o)

esc.cycles.samples = muestras
esc.render.filepath = foto
bpy.ops.wm.save_as_mainfile(filepath=salida)
bpy.ops.render.render(write_still=True)

# de cerca: centro (Kakashi y Jiraiya), derecha (Nanami, Kurapika, Netero) e izquierda (Shikamaru)
cam, obj = esc.camera, bpy.data.objects["objetivo"]
base, ext = os.path.splitext(foto_cerca)
for sufijo, (x, y, ancho) in {"centro": (14.0, 6.0, 14), "derecha": (30.0, 8.0, 15), "izquierda": (3.5, 6.5, 12)}.items():
    obj.location = (x, y, 0.8)
    cam.location = (x - 3, y - 14, 15)
    cam.data.ortho_scale = ancho
    esc.render.filepath = f"{base}_{sufijo}{ext}"
    bpy.ops.render.render(write_still=True)
