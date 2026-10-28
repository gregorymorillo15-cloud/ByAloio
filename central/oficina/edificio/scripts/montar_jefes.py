# Sienta a Ego y a los seis jefes (D-0059, D-0063) en los escritorios de sus áreas y saca la foto general y las de cerca.
# La postura sentada es la de Ego («Daniel sitting at the desk»): todos los cuerpos del kit comparten el esqueleto,
# así que se copia hueso a hueso. Como cada archivo tiene a su personaje con otro giro y tamaño, después se mide
# dónde quedan la cadera y las rodillas para girarlo, apoyarlo en el suelo y dejarlo sobre su silla.
# Uso: blender -b --disable-autoexec <central.blend> --python montar_jefes.py -- <carpeta_modelos> <salida.blend> <foto_general.png> <foto_cerca.png> [muestras]
import bpy, sys, os, math
from mathutils import Vector, Matrix

args = sys.argv[sys.argv.index("--") + 1:]
modelos, salida, foto, foto_cerca = args[:4]
muestras = int(args[4]) if len(args) > 4 else 128
esc = bpy.context.scene

ESCALA = 0.5     # el kit mide unas 3,5 unidades de alto: así quedan cerca de 1,75 m
# jefe: (x, y de la silla, hacia dónde mira: 0 = al frente del edificio, 180 = al fondo). Sale de construir.py.
SENTADOS = {
    "ego": (13.5, 16.95, 0),         # Dirección, mirando a la puerta
    "kakashi": (16.75, 6.0, 180),    # Construcción, de cara a su equipo
    "jiraiya": (19.75, 17.3, 0),     # Comercial y marca, al fondo de su sala
    "shikamaru": (1.8, 5.9, 0),      # Clientes y entrega
    "nanami": (27.9, 12.4, 180),     # Finanzas
    "kurapika": (27.9, 7.9, 180),    # Legal y registro
    "netero": (27.9, 3.4, 180),      # Estudio y método
}

grupo = bpy.data.collections.new("jefes")
esc.collection.children.link(grupo)
sillas = [o for o in esc.objects if o.type == "MESH" and o.data.name == "silla"]


def cargar(nombre):
    with bpy.data.libraries.load(os.path.join(modelos, nombre + ".blend"), link=False) as (origen, destino):
        destino.objects = list(origen.objects)
    objs = [o for o in destino.objects if o is not None and o.type not in {"CAMERA", "LIGHT"}]
    for o in objs:
        grupo.objects.link(o)
    for o in destino.objects:
        if o is not None and o.type in {"CAMERA", "LIGHT"}:
            bpy.data.objects.remove(o)
    return objs, next(o for o in objs if o.type == "ARMATURE")


def sentar(arm, fuente):
    """Copia la postura sentada hueso a hueso (los desplazamientos, corregidos por el tamaño de cada esqueleto)."""
    k = fuente.matrix_world.to_scale().x / arm.matrix_world.to_scale().x
    for pb in arm.pose.bones:
        s = fuente.pose.bones.get(pb.name)
        if s is None:
            continue
        pb.rotation_mode = s.rotation_mode
        pb.rotation_quaternion = s.rotation_quaternion.copy()
        pb.rotation_euler = s.rotation_euler.copy()
        pb.location = s.location * k
        pb.scale = s.scale.copy()


def medir(arm, objs):
    """Cadera, hacia dónde apuntan las rodillas y la altura del suelo bajo los zapatos (en coordenadas del mundo)."""
    bpy.context.view_layer.update()
    m = arm.matrix_world
    pb = arm.pose.bones
    cadera = m @ pb["spine"].head
    frente = Vector()
    for lado in ("L", "R"):
        frente += (m @ pb[f"thigh.{lado}"].tail) - (m @ pb[f"thigh.{lado}"].head)
    dg = bpy.context.evaluated_depsgraph_get()
    alturas = [((o.evaluated_get(dg).matrix_world @ Vector(c)).z, o.name)
               for o in objs if o.type == "MESH" and o.visible_get() and not o.hide_render
               and not o.name.startswith("Circle")   # discos auxiliares del kit, bajo el suelo
               for c in o.evaluated_get(dg).bound_box]
    suelo, _ = min(alturas)
    return cadera, Vector((frente.x, frente.y, 0)).normalized(), suelo


fuente = None
for nombre in ["ego"] + [n for n in SENTADOS if n != "ego"]:
    x, y, mirada = SENTADOS[nombre]
    objs, arm = cargar(nombre)
    if nombre == "ego":
        fuente = arm   # Ego ya viene sentado (y trae su silla del kit)
    else:
        sentar(arm, fuente)
    ancla = bpy.data.objects.new("jefe_" + nombre, None)
    grupo.objects.link(ancla)
    for o in objs:
        if o.parent is None:
            o.parent = ancla
    cadera, frente, suelo = medir(arm, objs)
    deseado = Vector((math.sin(math.radians(mirada)), -math.cos(math.radians(mirada)), 0))  # 0 → mira a -y
    giro = math.atan2(deseado.y, deseado.x) - math.atan2(frente.y, frente.x)
    R = Matrix.Rotation(giro, 4, "Z")
    c = R @ (cadera * ESCALA)
    ancla.matrix_world = Matrix.Translation((x - c.x, y - c.y, -suelo * ESCALA)) @ R @ Matrix.Scale(ESCALA, 4)
    # la silla de la oficina en ese puesto: Ego trae la suya del kit; los demás usan la de la oficina, bajo la cadera
    cerca = min(sillas, key=lambda s: (s.location.x - x) ** 2 + (s.location.y - y) ** 2)
    if (cerca.location.xy - Vector((x, y))).length < 0.8:
        if nombre == "ego":
            bpy.data.objects.remove(cerca)
            sillas.remove(cerca)
        else:
            cerca.location.x, cerca.location.y = x, y
    print("SENTADO", nombre, "cadera_z", round((ancla.matrix_world @ (cadera - Vector((0, 0, 0)))).z, 2))

esc.cycles.samples = muestras
esc.render.filepath = foto
bpy.ops.wm.save_as_mainfile(filepath=salida)
bpy.ops.render.render(write_still=True)

# de cerca
cam, obj = esc.camera, bpy.data.objects["objetivo"]
base, ext = os.path.splitext(foto_cerca)
for sufijo, (x, y, ancho) in {"fondo": (16.0, 13.5, 15), "derecha": (30.0, 8.0, 15), "izquierda": (4.0, 6.0, 14)}.items():
    obj.location = (x, y, 0.8)
    cam.location = (x - 3, y - 14, 15)
    cam.data.ortho_scale = ancho
    esc.render.filepath = f"{base}_{sufijo}{ext}"
    bpy.ops.render.render(write_still=True)
