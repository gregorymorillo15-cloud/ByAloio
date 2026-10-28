# Muestrario: pone en fila los muebles del paquete para revisar tamaño y hacia dónde miran.
# Uso: blender -b --factory-startup --disable-autoexec --python muestrario.py -- <carpeta_paquete> <foto.png>
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import muebles as mu

paquete, foto = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
P = lambda n: os.path.join(paquete, n, n + ".blend")

lista = [
    ("Office", "DESK", "mesa", 0.75, None), ("Office", "Chair", "silla", 1.05, None),
    ("Contact", "Chair", "silla2", 0.95, None), ("Office", "Laptop", "portatil", None, 0.34),
    ("Office", "Flower", "planta", 0.8, None), ("Growth", "Plant", "planta_grande", 1.4, None),
    ("Contact", "Flower", "planta2", 0.6, None), ("Office", "Clock", "reloj", 0.35, None),
    ("Office", "Photo Cpy Machine", "fotocopiadora", 1.25, None), ("Office", "Binder", "archivador", 0.3, None),
    ("Idea", "Lamp", "lampara", 0.45, None), ("Office", "Pen Container", "lapicero", 0.12, None),
]
x = 0
for archivo, col, nombre, alto, ancho in lista:
    m = mu.traer(P(archivo), col, nombre, alto, ancho)
    mu.colocar(m, x, 0)
    print("MOLDE", nombre, len(m.data.polygons), "caras", tuple(round(d, 2) for d in m.dimensions))
    x += 1.6

esc = bpy.context.scene
mu.caja("suelo", -2, -3, x + 1, 3, -0.02, 0, mu.material("suelo", "#E4E8EE"), 0)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
esc.collection.objects.link(cam)
cam.data.type = "ORTHO"
cam.data.ortho_scale = x + 1
cam.location = (x / 2 - 0.8, -12, 6)
cam.rotation_euler = (math.radians(68), 0, 0)
esc.camera = cam
sol = bpy.data.objects.new("sol", bpy.data.lights.new("sol", "SUN"))
sol.data.energy = 3
sol.rotation_euler = (math.radians(40), math.radians(15), math.radians(-30))
esc.collection.objects.link(sol)
esc.world = bpy.data.worlds.new("cielo")
esc.world.use_nodes = True
esc.world.node_tree.nodes["Background"].inputs[0].default_value = mu.lineal("#F2F4F7")
esc.render.engine = "BLENDER_EEVEE"
esc.render.resolution_x, esc.render.resolution_y = 2000, 500
esc.render.filepath = foto
bpy.ops.render.render(write_still=True)
