# Arma a Kakashi (jefe de Construcción) sobre una copia del cuerpo de Daniel.
# Uso: blender -b --factory-startup --disable-autoexec kakashi_base.blend --python kakashi.py -- <salida.blend> <carpeta_fotos> <prefijo>
import bpy, bmesh, sys, os, math
from mathutils import Vector, Matrix

args = sys.argv[sys.argv.index("--") + 1:]
SALIDA, FOTOS, PREFIJO = args[0], args[1], args[2]

arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
head = bpy.data.objects["Man Base Rigg.004"]
HUESO_CARA = "face"

# ---------- colores (lineales) ----------
PLATA = (0.50, 0.53, 0.58, 1)
MARINO = (0.010, 0.016, 0.042, 1)
MARINO_PANTALON = (0.008, 0.011, 0.026, 1)
OLIVA = (0.040, 0.052, 0.016, 1)
OLIVA_OSCURO = (0.022, 0.028, 0.009, 1)
CUERO_OSCURO = (0.012, 0.012, 0.016, 1)
PIEL = tuple(head.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value)
CICATRIZ = (0.42, 0.13, 0.09, 1)


def material(nombre, color, rugosidad=0.6, metal=0.0):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Roughness"].default_value = rugosidad
    b.inputs["Metallic"].default_value = metal
    return m


def recolorear(m, color, rugosidad=None):
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = color
    if rugosidad is not None:
        b.inputs["Roughness"].default_value = rugosidad


def objeto(nombre, bm, mat, suave=True, subdiv=0):
    me = bpy.data.meshes.new(nombre)
    bm.to_mesh(me)
    bm.free()
    if suave:
        for p in me.polygons:
            p.use_smooth = True
    me.materials.append(mat)
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(ob)
    if subdiv:
        ob.modifiers.new("Subdiv", "SUBSURF").levels = subdiv
        ob.modifiers["Subdiv"].render_levels = subdiv
    return ob


def capa_de_cabeza(nombre, conservar, mat, alejar, suavizar):
    """Copia de la cabeza que solo conserva la zona pedida, alisada y separada de la piel.
    Sigue los mismos huesos que la cabeza, así que acompaña cualquier pose."""
    ob = head.copy()
    ob.data = head.data.copy()
    ob.name = nombre
    bpy.context.scene.collection.objects.link(ob)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not conservar(v.co)], context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.materials.clear()
    ob.data.materials.append(mat)
    pos = 1  # justo después del espejo, antes de los huesos
    for tipo, nom in (("SMOOTH", "Alisar"), ("DISPLACE", "Separar")):
        m = ob.modifiers.new(nom, tipo)
        ob.modifiers.move(len(ob.modifiers) - 1, pos)
        pos += 1
    ob.modifiers["Alisar"].factor = 0.9
    ob.modifiers["Alisar"].iterations = suavizar
    ob.modifiers["Separar"].strength = alejar
    ob.modifiers["Separar"].mid_level = 0.0
    return ob


def amarrar_a_cara(ob, mundo):
    """Lo deja en su lugar y lo amarra al hueso de la cara para que siga cualquier pose."""
    ob.parent = arm
    ob.parent_type = "BONE"
    ob.parent_bone = HUESO_CARA
    bpy.context.view_layer.update()
    ob.matrix_world = mundo


# ---------- 1. quitar la pizarra de la pose ----------
def del_personaje(o):
    while o.parent:
        o = o.parent
    return o == arm


biseles = {o.data.bevel_object for o in bpy.data.objects if o.type == "CURVE" and o.data.bevel_object}
for o in list(bpy.data.objects):
    if o.type in ("MESH", "CURVE", "EMPTY") and not del_personaje(o) and o not in biseles:
        bpy.data.objects.remove(o)

# ---------- 2. todo lo nuevo se construye en reposo ----------
arm.data.pose_position = "REST"
bpy.context.view_layer.update()
H = head.matrix_world.copy()  # coordenadas propias de la cabeza: X al frente, Y a su izquierda, Z arriba
verts = [v.co.copy() for v in head.data.vertices]

# ---------- 3. ropa ----------
bpy.data.objects["Cube.009"].data.materials[0] = material("Kakashi Saco Oliva", OLIVA, 0.75)
bpy.data.objects["Cube.009"].data.materials[1] = material("Kakashi Saco Oliva Oscuro", OLIVA_OSCURO, 0.75)
camisa_ob = bpy.data.objects["Cube.005"]
camisa_ob.data.materials[0] = material("Kakashi Cuello Alto Marino", MARINO, 0.8)
bm = bmesh.new()  # sin corbata: se borran las caras del material de la corbata
bm.from_mesh(camisa_ob.data)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index == 1], context="FACES")
bm.to_mesh(camisa_ob.data)
bm.free()
pantalon = bpy.data.objects["Cube.007"]
pantalon.data.materials[0] = material("Kakashi Pantalon Marino", MARINO_PANTALON, 0.8)
pantalon.data.materials[3] = material("Kakashi Pantalon Marino Ruedo", MARINO, 0.8)
cuero = material("Kakashi Botin Cuero Oscuro", CUERO_OSCURO, 0.45)
for n in ("Cube.004", "Cube.014"):
    zap = bpy.data.objects[n].data
    for i, m in enumerate(zap.materials):
        if m and m.name in ("Black Leather", "Black Shoe"):
            zap.materials[i] = cuero

# ---------- 4. pelo plateado y cejas ----------
for n in ("Hair.001", "Hair.004"):
    recolorear(bpy.data.materials[n], PLATA, 0.55)
mat_pelo = bpy.data.materials["Hair.001"]

# ---------- 5. máscara: la piel de la cara bajo los ojos pasa a tela marino ----------
piel_cara = head.data.materials[0]
nt = piel_cara.node_tree
bsdf = nt.nodes["Principled BSDF"]
coord = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
nt.links.new(coord.outputs["Object"], sep.inputs[0])
absy = nt.nodes.new("ShaderNodeMath"); absy.operation = "ABSOLUTE"
nt.links.new(sep.outputs["Y"], absy.inputs[0])
borde = nt.nodes.new("ShaderNodeMath"); borde.operation = "MULTIPLY_ADD"  # borde = 3.17 - 0.25*|y|
borde.inputs[1].default_value = -0.25
borde.inputs[2].default_value = 3.17
nt.links.new(absy.outputs[0], borde.inputs[0])
bajo = nt.nodes.new("ShaderNodeMath"); bajo.operation = "LESS_THAN"
nt.links.new(sep.outputs["Z"], bajo.inputs[0])
nt.links.new(borde.outputs[0], bajo.inputs[1])
mezcla = nt.nodes.new("ShaderNodeMix"); mezcla.data_type = "RGBA"
nt.links.new(bajo.outputs[0], mezcla.inputs["Factor"])
mezcla.inputs[6].default_value = PIEL
mezcla.inputs[7].default_value = MARINO
nt.links.new(mezcla.outputs[2], bsdf.inputs["Base Color"])
rug = nt.nodes.new("ShaderNodeMapRange")
nt.links.new(bajo.outputs[0], rug.inputs["Value"])
rug.inputs["To Min"].default_value = 0.45
rug.inputs["To Max"].default_value = 0.85
nt.links.new(rug.outputs[0], bsdf.inputs["Roughness"])
for n in ("Man Base Rigg.005", "Man Base Rigg.008"):  # boca y dientes quedan bajo la máscara
    bpy.data.objects[n].hide_render = True
    bpy.data.objects[n].hide_viewport = True
# la tela de la máscara: capa alisada que tapa la forma de la boca
capa_de_cabeza("Kakashi Mascara", lambda c: c.z < 3.19 - 0.25 * abs(c.y),
               material("Kakashi Mascara Marino", MARINO, 0.85), alejar=0.07, suavizar=40)
# el pelo conserva el copete ondulado de Daniel (elegido por Gregory el 2026-10-28) con las puntas detrás

# ---------- 6. párpados a media asta y cicatriz ----------
mat_piel_lid = material("Kakashi Parpado", PIEL, 0.5)
dg = bpy.context.evaluated_depsgraph_get()
for n in ("Sphere.001", "Sphere.002"):
    ojo = bpy.data.objects[n].evaluated_get(dg)
    pts = [ojo.matrix_world @ Vector(c) for c in ojo.bound_box]
    centro = sum(pts, Vector()) / 8
    radio = max((max(p[i] for p in pts) - min(p[i] for p in pts)) for i in range(3)) / 2
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=radio * 1.12)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -radio * 0.05], context="VERTS")
    lid = objeto(f"Kakashi Parpado {n}", bm, mat_piel_lid, subdiv=1)
    amarrar_a_cara(lid, Matrix.Translation(centro) @ Matrix.Rotation(math.radians(-8), 4, "Y"))

# cicatriz vertical sobre el ojo izquierdo (Y positivo en la cabeza)
ojo_izq_local = H.inverted() @ (sum((bpy.data.objects["Sphere.002"].evaluated_get(dg).matrix_world @ Vector(c) for c in bpy.data.objects["Sphere.002"].evaluated_get(dg).bound_box), Vector()) / 8)
frente_x = max(v.x for v in verts if abs(v.y - ojo_izq_local.y) < 0.12 and abs(v.z - ojo_izq_local.z) < 0.4)
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.018, radius2=0.018, depth=0.55)
for v in bm.verts:
    v.co.x *= 0.5
cicatriz = objeto("Kakashi Cicatriz", bm, material("Kakashi Cicatriz", CICATRIZ, 0.7), subdiv=1)
amarrar_a_cara(cicatriz, H @ Matrix.Translation((frente_x + 0.01, ojo_izq_local.y + 0.06, ojo_izq_local.z + 0.05)) @ Matrix.Rotation(math.radians(6), 4, "X"))

# ---------- 7. banda de la frente con placa lisa ----------
Z0, Z1 = 3.70, 3.98
franja = [v for v in verts if Z0 <= v.z <= Z1]
xmax, xmin = max(v.x for v in franja), min(v.x for v in franja)
ry = max(abs(v.y) for v in franja)
cx, rx = (xmax + xmin) / 2, (xmax - xmin) / 2
bm = bmesh.new()
bmesh.ops.create_circle(bm, cap_ends=False, segments=48, radius=1.0)
aro = bm.edges[:]
ext = bmesh.ops.extrude_edge_only(bm, edges=aro)
for v in [e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)]:
    v.co.z += (Z1 - Z0)
for v in bm.verts:
    v.co.x = cx + v.co.x * rx * 1.10
    v.co.y = v.co.y * ry * 1.11
    v.co.z += Z0
banda = objeto("Kakashi Banda", bm, material("Kakashi Banda Marino", MARINO, 0.85), subdiv=1)
banda.modifiers.new("Grosor", "SOLIDIFY").thickness = 0.06
banda.modifiers.move(1, 0)
amarrar_a_cara(banda, H.copy())

bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1.0)
for v in bm.verts:
    v.co.x *= 0.06; v.co.y *= 0.62; v.co.z *= 0.24
placa = objeto("Kakashi Placa", bm, material("Kakashi Placa Acero", (0.62, 0.63, 0.65, 1), 0.3, 1.0), suave=False)
bv = placa.modifiers.new("Bisel", "BEVEL"); bv.width = 0.03; bv.segments = 3
amarrar_a_cara(placa, H @ Matrix.Translation((cx + rx * 1.10 + 0.08, 0, (Z0 + Z1) / 2)))

# ---------- 8. pelo en punta, inclinado hacia su izquierda ----------
centro_craneo = Vector((0.02, 0.0, 3.25))
inclinacion = Vector((-0.15, 0.85, 1.5))
puntas = [  # (azimut desde el frente, elevación, largo, radio): corona detrás del copete
    (70, 50, 1.25, 0.36), (110, 45, 1.35, 0.38), (150, 45, 1.4, 0.40), (180, 42, 1.4, 0.40),
    (210, 45, 1.35, 0.40), (250, 45, 1.25, 0.38), (290, 50, 1.15, 0.36),
    (30, 70, 1.15, 0.34), (330, 70, 1.15, 0.34), (120, 72, 1.5, 0.40), (240, 72, 1.45, 0.40), (0, 85, 1.5, 0.42),
]
for i, (az, el, largo, radio) in enumerate(puntas):
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
    base = centro_craneo + d * 0.78
    eje = (d * 0.7 + inclinacion.normalized()).normalized()
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=radio, radius2=0.03, depth=largo)
    for v in bm.verts:
        v.co.z += largo / 2
        v.co.x *= 0.8
    rot = Vector((0, 0, 1)).rotation_difference(eje).to_matrix().to_4x4()
    punta = objeto(f"Kakashi Punta {i:02d}", bm, mat_pelo, subdiv=2)
    amarrar_a_cara(punta, H @ Matrix.Translation(base) @ rot)

# ---------- 9. volver a la pose y guardar ----------
arm.data.pose_position = "POSE"
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)

# ---------- 10. fotos ----------
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.film_transparent = True  # fondo transparente: la foto se puede poner sobre la oficina
mundo = bpy.data.worlds.new("Fondo liso")
sc.world = mundo
mundo.use_nodes = True
mundo.node_tree.nodes["Background"].inputs[0].default_value = (0.92, 0.92, 0.93, 1)
mundo.node_tree.nodes["Background"].inputs[1].default_value = 0.8
sol = bpy.data.objects.new("Sol", bpy.data.lights.new("Sol", "SUN"))
sol.data.energy = 3.0
sol.rotation_euler = (math.radians(50), 0, math.radians(-30))
sc.collection.objects.link(sol)
cam = bpy.data.objects.new("Camara Fotos", bpy.data.cameras.new("Camara Fotos"))
sc.collection.objects.link(cam)
sc.camera = cam
dg = bpy.context.evaluated_depsgraph_get()


def caja(objs):
    pts = []
    for o in objs:
        ev = o.evaluated_get(dg)
        pts += [ev.matrix_world @ Vector(c) for c in ev.bound_box]
    mn = Vector([min(p[i] for p in pts) for i in range(3)])
    mx = Vector([max(p[i] for p in pts) for i in range(3)])
    return (mn + mx) / 2, mx - mn


def foto(nombre, objetivo, alto, giro, res):
    centro, _ = objetivo
    d = alto * 1.9
    a = math.radians(giro)
    cam.location = centro + Vector((math.sin(a) * d, -math.cos(a) * d, alto * 0.12))
    cam.rotation_euler = (centro - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = 50
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.filepath = os.path.join(FOTOS, f"{PREFIJO}_{nombre}.png")
    bpy.ops.render.render(write_still=True)


personaje =[o for o in sc.objects if o.type in ("MESH", "CURVE") and o.visible_get() and del_personaje(o)]
print("FUERA DEL MARCO:", [o.name for o in sc.objects if o.type in ("MESH", "CURVE") and o.visible_get() and not del_personaje(o)])
cuerpo = caja(personaje)
cabeza = caja([head] + [o for o in personaje if o.name.startswith("Kakashi Punta")])
foto("frente", cuerpo, cuerpo[1].z, 0, (900, 1200))
foto("tres_cuartos", cuerpo, cuerpo[1].z, 35, (900, 1200))
foto("cara", cabeza, max(cabeza[1]) * 0.75, 15, (900, 900))
