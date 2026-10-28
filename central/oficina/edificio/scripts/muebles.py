# Herramientas compartidas para armar la central: traer muebles del paquete de ilustraciones,
# hacer piezas propias redondeadas y colocarlas en el plano.
# Medidas en metros. Plano: X de izquierda a derecha, Y del frente (entrada, y=0) al fondo (y=18), Z arriba.
import bpy, math
from mathutils import Vector, Matrix

# ---------- colores ----------

def lineal(hexa):
    """Convierte un color #RRGGBB (como se ve en pantalla) al valor que usa Blender."""
    hexa = hexa.lstrip("#")
    c = [int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((v / 12.92) if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for v in c) + (1.0,)


_materiales = {}


def material(nombre, hexa, rugosidad=0.6, metal=0.0, brillo=0.0, vidrio=False):
    """Material liso al estilo de los personajes. Se reutiliza si ya existe."""
    if nombre in _materiales:
        return _materiales[nombre]
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = lineal(hexa)
    p.inputs["Roughness"].default_value = rugosidad
    p.inputs["Metallic"].default_value = metal
    if brillo:
        p.inputs["Emission Color"].default_value = lineal(hexa)
        p.inputs["Emission Strength"].default_value = brillo
    if vidrio:
        p.inputs["Transmission Weight"].default_value = 1.0
        p.inputs["Roughness"].default_value = 0.04
        p.inputs["IOR"].default_value = 1.2
        m.surface_render_method = "BLENDED" if hasattr(m, "surface_render_method") else None
    _materiales[nombre] = m
    return m


def baldosa(nombre, hexa, junta, tam, rugosidad=0.7, contraste=0.0):
    """Suelo de baldosas cuadradas de `tam` metros con juntas finas (se mide en metros reales del objeto).
    `contraste` aclara una de cada dos piezas, para que no se vea plano."""
    m = material(nombre, hexa, rugosidad)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    coord = nt.nodes.new("ShaderNodeTexCoord")
    ladrillo = nt.nodes.new("ShaderNodeTexBrick")
    ladrillo.offset = 0.0
    ladrillo.inputs["Scale"].default_value = 1.0 / tam
    ladrillo.inputs["Brick Width"].default_value = 1.0
    ladrillo.inputs["Row Height"].default_value = 1.0
    ladrillo.inputs["Mortar Size"].default_value = 0.012
    ladrillo.inputs["Mortar Smooth"].default_value = 0.2
    base = lineal(hexa)
    clara = tuple(min(1.0, c * (1 + contraste)) for c in base[:3]) + (1.0,)
    ladrillo.inputs["Color1"].default_value = base
    ladrillo.inputs["Color2"].default_value = clara
    ladrillo.inputs["Mortar"].default_value = lineal(junta)
    nt.links.new(coord.outputs["Object"], ladrillo.inputs["Vector"])
    nt.links.new(ladrillo.outputs["Color"], p.inputs["Base Color"])
    return m


def moqueta(nombre, hexa):
    """Moqueta: color liso con un grano muy suave."""
    m = material(nombre, hexa, 0.95)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    ruido = nt.nodes.new("ShaderNodeTexNoise")
    ruido.inputs["Scale"].default_value = 180.0
    mezcla = nt.nodes.new("ShaderNodeMix")
    mezcla.data_type = "RGBA"
    mezcla.inputs["Factor"].default_value = 0.12
    mezcla.inputs["A"].default_value = lineal(hexa)
    nt.links.new(ruido.outputs["Color"], mezcla.inputs["B"])
    nt.links.new(mezcla.outputs["Result"], p.inputs["Base Color"])
    return m


# ---------- muebles del paquete ----------

TIPOS = {"MESH", "CURVE", "SURFACE", "FONT", "META"}


def traer(ruta, coleccion, nombre, alto=None, ancho=None):
    """Copia un grupo del paquete y lo deja como una sola pieza, apoyada en el suelo y centrada.
    Se escala para que mida `alto` (o `ancho`) metros. La pieza queda guardada fuera de la escena como molde."""
    with bpy.data.libraries.load(ruta, link=False) as (origen, destino):
        destino.collections = [coleccion]
    col = destino.collections[0]
    escena = bpy.context.scene
    escena.collection.children.link(col)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()

    piezas = []
    for o in col.all_objects:
        if o.type not in TIPOS or o.hide_render:
            continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=False, depsgraph=dg)
        if not me.polygons:
            bpy.data.meshes.remove(me)
            continue
        me.transform(o.matrix_world)
        piezas.append(me)

    # unir todo en una malla
    final = bpy.data.objects.new(nombre, bpy.data.meshes.new(nombre))
    escena.collection.objects.link(final)
    temporales = []
    for me in piezas:
        t = bpy.data.objects.new("tmp", me)
        escena.collection.objects.link(t)
        temporales.append(t)
    with bpy.context.temp_override(active_object=final, selected_editable_objects=[final] + temporales,
                                   selected_objects=[final] + temporales):
        bpy.ops.object.join()

    # quitar lo copiado del paquete
    for o in list(col.all_objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(col)

    # enderezar: en su escena los muebles están girados; se busca el giro que deja la caja más ajustada
    me = final.data
    def area(a):
        c, s = math.cos(a), math.sin(a)
        xs = [v.co.x * c - v.co.y * s for v in me.vertices]
        ys = [v.co.x * s + v.co.y * c for v in me.vertices]
        return (max(xs) - min(xs)) * (max(ys) - min(ys))
    mejor = min((math.radians(g / 2) for g in range(180)), key=area)
    me.transform(Matrix.Rotation(mejor, 4, "Z"))

    # apoyar en el suelo, centrar y escalar
    xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; zs = [v.co.z for v in me.vertices]
    centro = Vector(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, min(zs)))
    for v in me.vertices:
        v.co -= centro
    medida = alto / (max(zs) - min(zs)) if alto else ancho / (max(xs) - min(xs))
    for v in me.vertices:
        v.co *= medida
    for p in me.polygons:
        p.use_smooth = True
    escena.collection.objects.unlink(final)
    return final


def colocar(molde, x, y, z=0.0, giro=0.0, escala=(1, 1, 1), coleccion=None):
    """Pone una copia del molde (comparte la malla) en el plano. `giro` en grados alrededor de Z."""
    o = bpy.data.objects.new(molde.name, molde.data)
    o.location = (x, y, z)
    o.rotation_euler = (0, 0, math.radians(giro))
    o.scale = escala
    (coleccion or bpy.context.scene.collection).objects.link(o)
    return o


# ---------- piezas propias ----------

def caja(nombre, x0, y0, x1, y1, z0, z1, mat, redondeo=0.03, coleccion=None):
    """Caja entre dos esquinas, con bordes redondeados (estilo de los personajes)."""
    me = bpy.data.meshes.new(nombre)
    sx, sy, sz = (x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2
    v = [(-sx, -sy, -sz), (sx, -sy, -sz), (sx, sy, -sz), (-sx, sy, -sz),
         (-sx, -sy, sz), (sx, -sy, sz), (sx, sy, sz), (-sx, sy, sz)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me.from_pydata(v, [], f)
    me.materials.append(mat)
    o = bpy.data.objects.new(nombre, me)
    o.location = ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
    if redondeo:
        r = min(redondeo, sx * 0.9, sy * 0.9, sz * 0.9)
        b = o.modifiers.new("redondeo", "BEVEL")
        b.width = r
        b.segments = 3
        b.limit_method = "NONE"
        for p in me.polygons:
            p.use_smooth = True
        o.modifiers.new("normales", "WEIGHTED_NORMAL").keep_sharp = True
    (coleccion or bpy.context.scene.collection).objects.link(o)
    return o


def cilindro(nombre, x, y, z0, z1, radio, mat, lados=32, redondeo=0.02, coleccion=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=lados, radius=radio, depth=z1 - z0, location=(x, y, (z0 + z1) / 2))
    o = bpy.context.active_object
    o.name = nombre
    o.data.materials.append(mat)
    for c in o.users_collection:
        c.objects.unlink(o)
    (coleccion or bpy.context.scene.collection).objects.link(o)
    if redondeo:
        b = o.modifiers.new("redondeo", "BEVEL")
        b.width = redondeo
        b.segments = 3
        b.limit_method = "ANGLE"
        o.modifiers.new("normales", "WEIGHTED_NORMAL").keep_sharp = True
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def texto(nombre, cuerpo, x, y, z, alto, mat, giro_x=90, giro_z=0, grosor=0.02, coleccion=None):
    cu = bpy.data.curves.new(nombre, "FONT")
    cu.body = cuerpo
    cu.size = alto
    cu.extrude = grosor
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    o = bpy.data.objects.new(nombre, cu)
    o.data.materials.append(mat)
    o.location = (x, y, z)
    o.rotation_euler = (math.radians(giro_x), 0, math.radians(giro_z))
    (coleccion or bpy.context.scene.collection).objects.link(o)
    return o
