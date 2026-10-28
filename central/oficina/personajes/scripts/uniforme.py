# Piezas del uniforme de los agentes: mezcla del de la Aldea de la Hoja (chaleco verde con bolsillos, ropa marino)
# y el de la Escuela de Hechicería (chaqueta oscura de cuello alto con botones dorados). Sin símbolos del anime (D-0056).
# Todo se arma con el personaje en reposo y queda amarrado a sus huesos, así que acompaña cualquier pose.
import bpy, bmesh, math
from mathutils import Vector, Matrix
from comun import material, objeto, esfera

BRAZOS = ("upper_arm", "forearm", "hand", "thumb", "f_")


def _grupo_principal(v, nombres):
    mejor = max(v.groups, key=lambda g: g.weight, default=None)
    return nombres[mejor.group] if mejor else ""


def chaleco(p, prenda, mat, grosor=0.04, nombre="Chaleco"):
    """Chaleco a partir de una prenda con mangas (la chaqueta del kit): copia sin mangas, algo más gruesa y separada."""
    org = bpy.data.objects[prenda]
    ob = org.copy()
    ob.data = org.data.copy()
    ob.name = nombre
    bpy.context.scene.collection.objects.link(ob)
    nombres = {g.index: g.name for g in ob.vertex_groups}
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    capa = bm.verts.layers.deform.verify()
    fuera = [v for v in bm.verts if (max(v[capa].items(), key=lambda kv: kv[1], default=(None, 0))[0] is not None
                                     and nombres[max(v[capa].items(), key=lambda kv: kv[1])[0]].startswith(BRAZOS))]
    bmesh.ops.delete(bm, geom=fuera, context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.materials.clear()
    ob.data.materials.append(mat)
    esc = ob.matrix_world.to_scale().x or 1.0
    d = ob.modifiers.new("Separar", "DISPLACE")
    d.strength = grosor / esc
    d.mid_level = 0.0
    s = ob.modifiers.new("Grosor", "SOLIDIFY")
    s.thickness = grosor * 0.6 / esc
    for m in (s, d):                       # antes de los huesos, para que se doble con la pose
        ob.modifiers.move(len(ob.modifiers) - 1, 0)
    return ob


def cuello_alto(p, mat, alto=2.1, separar=0.18):
    """Cuello alto cerrado (de la chaqueta de hechicero): una capa del cuello del propio personaje."""
    return p.capa_de_cabeza("Cuello Alto", lambda c: c.z < alto, mat, alejar=separar, suavizar=6)


class Pecho:
    """Medidas del torso en reposo para colocar botones y bolsillos sobre la ropa."""

    def __init__(self, p, prenda):
        arm = p.arm
        m = arm.matrix_world
        self.arm = arm
        self.frente = (m.to_3x3() @ Vector((0, -1, 0))).normalized()
        self.arriba = Vector((0, 0, 1))
        self.lado = self.frente.cross(self.arriba).normalized()
        b = arm.data.bones
        self.cadera = m @ b["spine"].head_local
        self.pecho = m @ b["spine.003"].head_local
        self.cuello = m @ b["spine.004"].head_local
        self.torso = (self.cuello - self.cadera).length
        dg = bpy.context.evaluated_depsgraph_get()
        ev = bpy.data.objects[prenda].evaluated_get(dg)
        me = ev.to_mesh()
        self.puntos = [ev.matrix_world @ v.co for v in me.vertices]
        ev.to_mesh_clear()

    def superficie(self, lado, altura):
        """Punto más al frente de la prenda a esa distancia del centro (en fracción del torso) y altura (0 cadera, 1 cuello)."""
        t = self.torso
        z = self.cadera.z + altura * (self.cuello.z - self.cadera.z)
        cerca = [q for q in self.puntos
                 if abs((q - self.pecho).dot(self.lado) - lado * t) < 0.05 * t and abs(q.z - z) < 0.05 * t]
        return max(cerca, key=lambda q: (q - self.pecho).dot(self.frente))

    def orientacion(self):
        return Matrix((self.lado, self.frente, self.arriba)).transposed().to_4x4()


def busto(p, prendas, cantidad=0.07, radio=0.17, altura=0.66, separacion=0.17):
    """Más volumen en el pecho: empuja hacia delante, con caída suave, la ropa de esa zona (todas las capas
    a la vez, para que sigan encajando). Medidas en fracción del torso. Se hace en reposo, antes del chaleco."""
    arm = p.arm
    m = arm.matrix_world
    frente = (m.to_3x3() @ Vector((0, -1, 0))).normalized()
    lado = frente.cross(Vector((0, 0, 1))).normalized()
    b = arm.data.bones
    cadera, cuello = m @ b["spine"].head_local, m @ b["spine.004"].head_local
    t = (cuello - cadera).length
    eje = cadera + (cuello - cadera) * altura
    centros = [eje + lado * separacion * t * s for s in (1, -1)]
    for nombre in prendas:
        ob = bpy.data.objects[nombre]
        mw, inv = ob.matrix_world, ob.matrix_world.to_3x3().inverted()
        for v in ob.data.vertices:
            w = mw @ v.co
            if (w - eje).dot(frente) < -0.05 * t:      # solo la parte de delante
                continue
            empuje = sum(math.exp(-(((w - c) - frente * (w - c).dot(frente)).length / (radio * t)) ** 2) for c in centros)
            if empuje > 0.01:
                v.co += inv @ (frente * cantidad * t * min(empuje, 1.0))


def _ejes(p):
    m = p.arm.matrix_world
    frente = (m.to_3x3() @ Vector((0, -1, 0))).normalized()
    lado = frente.cross(Vector((0, 0, 1))).normalized()
    b = p.arm.data.bones
    cadera, cuello = m @ b["spine"].head_local, m @ b["spine.004"].head_local
    return frente, lado, cadera, cuello, (cuello - cadera).length


def _partir(ob, quedarse):
    """Deja en `ob` solo los vértices para los que quedarse(mundo) es verdadero."""
    mw = ob.matrix_world
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not quedarse(mw @ v.co)], context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()


def _copia(ob, nombre, mat):
    c = ob.copy()
    c.data = ob.data.copy()
    c.name = nombre
    bpy.context.scene.collection.objects.link(c)
    c.data.materials.clear()
    c.data.materials.append(mat)
    return c


def escote(p, prenda, piel, abajo=0.6, ancho=0.2):
    """Blusa abierta en V por delante (de `ancho` arriba a cero en `abajo`, en fracción del torso). La V se dibuja en
    el material de la prenda con sus coordenadas sin deformar: borde limpio en cualquier malla y sigue la pose."""
    frente, lado, cadera, cuello, t = _ejes(p)
    ob = bpy.data.objects[prenda]
    me = ob.data
    inv = ob.matrix_world.inverted()
    esc = ob.matrix_world.to_scale().x or 1
    eje = lambda v: (inv.to_3x3() @ v).normalized()
    c = inv @ cuello
    lado_l, arriba_l, frente_l = eje(lado), eje(Vector((0, 0, 1))), eje(frente)
    alto = -0.02 * t / esc                                   # alturas relativas al cuello, en unidades de la malla
    bajo = (cadera.z + abajo * (cuello.z - cadera.z) - cuello.z) / esc
    loc, tam = Vector(me.texspace_location), Vector(me.texspace_size)
    for s in ob.material_slots:
        m = s.material
        nt = m.node_tree
        n, L = nt.nodes.new, nt.links.new
        bsdf = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED")
        tc = n("ShaderNodeTexCoord")

        def vm(op, a, b=None, c3=None):
            x = n("ShaderNodeVectorMath"); x.operation = op
            for i, v in enumerate((a, b, c3)):
                if v is None: continue
                if hasattr(v, "is_linked") or hasattr(v, "links"): L(v, x.inputs[i])
                else: x.inputs[i].default_value = v
            return x.outputs["Value"] if op == "DOT_PRODUCT" else x.outputs["Vector"]

        def ma(op, a, b=0.0, c3=0.0, clamp=False):
            x = n("ShaderNodeMath"); x.operation = op; x.use_clamp = clamp
            for i, v in enumerate((a, b, c3)):
                if hasattr(v, "links"): L(v, x.inputs[i])
                else: x.inputs[i].default_value = v
            return x.outputs[0]

        local = vm("MULTIPLY_ADD", tc.outputs["Generated"], tam * 2, loc - tam)
        d = vm("SUBTRACT", local, c)
        de_lado = ma("ABSOLUTE", vm("DOT_PRODUCT", d, lado_l))
        alt = vm("DOT_PRODUCT", d, arriba_l)
        delante = ma("GREATER_THAN", vm("DOT_PRODUCT", d, frente_l), -0.02 * t / esc)
        fr = ma("MULTIPLY_ADD", alt, 1 / (alto - bajo), -bajo / (alto - bajo), clamp=True)
        dentro = ma("LESS_THAN", de_lado, ma("MULTIPLY", fr, ancho * t / esc))
        mascara = ma("MULTIPLY", ma("MULTIPLY", delante, dentro), ma("MULTIPLY", ma("GREATER_THAN", alt, bajo),
                                                                       ma("LESS_THAN", alt, alto + 0.1 * t / esc)))
        mezcla = n("ShaderNodeMix"); mezcla.data_type = "RGBA"
        L(mascara, mezcla.inputs["Factor"])
        previo = bsdf.inputs["Base Color"].links[0].from_socket if bsdf.inputs["Base Color"].is_linked else None
        if previo:
            L(previo, mezcla.inputs["A"])
        else:
            mezcla.inputs["A"].default_value = bsdf.inputs["Base Color"].default_value
        mezcla.inputs["B"].default_value = piel.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value
        L(mezcla.outputs["Result"], bsdf.inputs["Base Color"])
    return ob


def escote_recortado(p, prenda, piel, abajo=0.6, ancho=0.2):
    """(Primera versión, descartada: los bordes salían rotos.) Abre la blusa en V y pone piel debajo."""
    frente, lado, cadera, cuello, t = _ejes(p)
    alto_z = cuello.z - 0.02 * t
    bajo_z = cadera.z + abajo * (cuello.z - cadera.z)

    def en_v(w):
        if (w - cuello).dot(frente) < -0.02 * t or not (bajo_z < w.z < alto_z + 0.1 * t):
            return False
        mitad = ancho * t * min(1.0, (w.z - bajo_z) / (alto_z - bajo_z))
        return abs((w - cuello).dot(lado)) < mitad

    ob = bpy.data.objects[prenda]
    piel_ob = _copia(ob, "Escote Piel", piel)
    _partir(piel_ob, en_v)
    d = piel_ob.modifiers.new("Hundir", "DISPLACE")
    d.strength = -0.012 / (piel_ob.matrix_world.to_scale().x or 1)
    d.mid_level = 0.0
    piel_ob.modifiers.move(len(piel_ob.modifiers) - 1, 0)
    _partir(ob, lambda w: not en_v(w))
    return piel_ob


def medias(p, pantalon, mat, ajustar=0.05):
    """Convierte el pantalón en medias: mismo dibujo, pegado a la pierna y en tono oscuro."""
    ob = bpy.data.objects[pantalon]
    t = _ejes(p)[4]
    d = ob.modifiers.new("Ajustar", "DISPLACE")
    d.strength = -ajustar * t / (ob.matrix_world.to_scale().x or 1)
    d.mid_level = 0.0
    ob.modifiers.move(len(ob.modifiers) - 1, 0)
    ob.data.materials.clear()
    ob.data.materials.append(mat)


def botas(p, pantalon, mat, sobre_rodilla=0.06, grosor=0.012):
    """Botas altas hasta la rodilla (como en la referencia de Nobara): la parte baja de la pierna, algo separada."""
    frente, lado, cadera, cuello, t = _ejes(p)
    m = p.arm.matrix_world
    rodilla = (m @ p.arm.data.bones["shin.L"].head_local).z - sobre_rodilla * t
    b = _copia(bpy.data.objects[pantalon], "Botas", mat)
    _partir(b, lambda w: w.z < rodilla)
    d = b.modifiers.new("Separar", "DISPLACE")
    d.strength = grosor * t / (b.matrix_world.to_scale().x or 1)
    d.mid_level = 0.0
    b.modifiers.move(len(b.modifiers) - 1, 0)
    return b


def falda(p, pantalon, mat, largo=0.85, holgura=1.12, vuelo=1.35):
    """Falda acampanada de una sola pieza (como la de Nobara), de la cintura a casi la rodilla.
    Se mide sobre el pantalón en reposo y copia de él cómo se dobla con los huesos, así acompaña la pose sentada."""
    pan = bpy.data.objects[pantalon]
    frente, lado, cadera, cuello, t = _ejes(p)
    m = p.arm.matrix_world
    b = p.arm.data.bones
    rodilla = (m @ b["shin.L"].head_local).z
    centro = (m @ b["thigh.L"].head_local + m @ b["thigh.R"].head_local) / 2
    z_arriba = cadera.z + 0.12 * t
    z_abajo = centro.z - largo * (centro.z - rodilla)
    puntos = [pan.matrix_world @ v.co for v in pan.data.vertices]

    def radios(z):
        """Medio ancho y medio fondo del pantalón a esa altura."""
        cerca = [q for q in puntos if abs(q.z - z) < 0.04 * t] or puntos
        return (max(abs((q - centro).dot(lado)) for q in cerca), max(abs((q - centro).dot(frente)) for q in cerca))

    anillos, segs = 10, 40
    rx0, ry0 = radios(z_arriba)
    bm = bmesh.new()
    filas = []
    for i in range(anillos + 1):
        f = i / anillos
        z = z_arriba + (z_abajo - z_arriba) * f
        rx, ry = radios(min(z, z_arriba))
        rx, ry = max(rx, rx0) * holgura * (1 + (vuelo - 1) * f), max(ry, ry0) * holgura * (1 + (vuelo - 1) * f)
        fila = []
        for k in range(segs):
            a = 2 * math.pi * k / segs
            q = Vector((centro.x, centro.y, z)) + lado * math.cos(a) * rx + frente * math.sin(a) * ry
            fila.append(bm.verts.new(pan.matrix_world.inverted() @ q))
        filas.append(fila)
    for i in range(anillos):
        for k in range(segs):
            bm.faces.new((filas[i][k], filas[i][(k + 1) % segs], filas[i + 1][(k + 1) % segs], filas[i + 1][k]))
    ob = objeto("Falda", bm, mat)
    ob.parent = pan.parent
    ob.matrix_world = pan.matrix_world
    # mismos pesos de huesos que el pantalón (el más cercano), y el mismo esqueleto
    for g in pan.vertex_groups:
        ob.vertex_groups.new(name=g.name)
    dt = ob.modifiers.new("Pesos", "DATA_TRANSFER")
    dt.object = pan
    dt.use_vert_data = True
    dt.data_types_verts = {"VGROUP_WEIGHTS"}
    dt.vert_mapping = "POLYINTERP_NEAREST"
    with bpy.context.temp_override(object=ob, active_object=ob):
        bpy.ops.object.datalayout_transfer(modifier="Pesos")
        bpy.ops.object.modifier_apply(modifier="Pesos")
    ob.modifiers.new("Grosor", "SOLIDIFY").thickness = 0.015 * t / (ob.matrix_world.to_scale().x or 1)
    a = ob.modifiers.new("Huesos", "ARMATURE")
    a.object = p.arm
    sub = ob.modifiers.new("Suavizar", "SUBSURF")
    sub.levels = sub.render_levels = 1
    return ob


def amarrar(p, ob, hueso, mundo):
    ob.parent = p.arm
    ob.parent_type = "BONE"
    ob.parent_bone = hueso
    bpy.context.view_layer.update()
    ob.matrix_world = mundo


def botones(p, pecho, alturas, mat, radio=0.035, lado=0.0):
    t = pecho.torso
    for i, h in enumerate(alturas):
        q = pecho.superficie(lado, h) + pecho.frente * radio * 0.5
        amarrar(p, esfera(f"Boton {i}", radio * t / 1.6, mat, alargar=0.6), "spine.002" if h < 0.6 else "spine.003",
                Matrix.Translation(q) @ pecho.orientacion() @ Matrix.Rotation(math.radians(90), 4, "X"))


def bolsillos(p, pecho, posiciones, mat, ancho=0.2, alto=0.17):
    """Bolsillos de chaleco: caja con tapa, pegados al frente de la prenda."""
    t = pecho.torso
    for i, (lado, h) in enumerate(posiciones):
        q = pecho.superficie(lado, h)
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts:
            v.co = Vector((v.co.x * ancho * t, v.co.y * 0.05 * t, v.co.z * alto * t))
        ob = objeto(f"Bolsillo {i}", bm, mat, subdiv=0)
        bev = ob.modifiers.new("Redondeo", "BEVEL")
        bev.width = 0.012 * t
        bev.segments = 3
        amarrar(p, ob, "spine.003" if h > 0.55 else "spine.002",
                Matrix.Translation(q + pecho.frente * 0.02 * t) @ pecho.orientacion())
