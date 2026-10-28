# Herramientas compartidas para armar los personajes de la oficina sobre los cuerpos del kit.
# Coordenadas propias de la cabeza (iguales en Daniel y Anthony): X al frente, Y a su izquierda, Z arriba;
# ojos a z=3.29 (y=±0.25), boca a z=2.71, cejas a z=3.61, coronilla a z=4.12, centro del cráneo ≈ (0.02, 0, 3.25).
import bpy, bmesh, sys, os, math
from mathutils import Vector, Matrix

HUESO_CARA = "face"


def argumentos():
    """<salida.blend> <carpeta_fotos> <prefijo>"""
    return sys.argv[sys.argv.index("--") + 1:][:3]


class Personaje:
    def __init__(self, cabeza):
        self.arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
        self.head = bpy.data.objects[cabeza]
        self.biseles = {o.data.bevel_object for o in bpy.data.objects if o.type == "CURVE" and o.data.bevel_object}
        self.piel = tuple(self.head.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value)

    def es_suyo(self, o):
        while o.parent:
            o = o.parent
        return o == self.arm

    def quitar_utileria(self):
        """Borra lo que no pertenece al cuerpo (pizarras, mesas, etc.)."""
        for o in list(bpy.data.objects):
            if o.type in ("MESH", "CURVE", "EMPTY") and not self.es_suyo(o) and o not in self.biseles:
                bpy.data.objects.remove(o)

    def borrar(self, *nombres):
        for n in nombres:
            o = bpy.data.objects.get(n)
            if o:
                for h in list(o.children_recursive):
                    bpy.data.objects.remove(h)
                bpy.data.objects.remove(o)

    def ocultar(self, *nombres):
        for n in nombres:
            bpy.data.objects[n].hide_render = True
            bpy.data.objects[n].hide_viewport = True

    def reposo(self):
        self.arm.data.pose_position = "REST"
        bpy.context.view_layer.update()
        self.H = self.head.matrix_world.copy()
        self.verts = [v.co.copy() for v in self.head.data.vertices]

    def pose(self):
        self.arm.data.pose_position = "POSE"
        bpy.context.view_layer.update()

    def superficie_x(self, y, z, margen=0.12):
        """Qué tan al frente está la piel de la cara en ese punto (coordenadas de la cabeza)."""
        return max(v.x for v in self.verts if abs(v.y - abs(y)) < margen and abs(v.z - z) < margen)

    def amarrar_a_cara(self, ob, mundo):
        ob.parent = self.arm
        ob.parent_type = "BONE"
        ob.parent_bone = HUESO_CARA
        bpy.context.view_layer.update()
        ob.matrix_world = mundo

    def en_cabeza(self, ob, local):
        """Coloca un objeto con una matriz en coordenadas de la cabeza y lo amarra a la cara."""
        self.amarrar_a_cara(ob, self.H @ local)

    def ocultar_pelo_rizado(self):
        """Esconde los mechones (curvas) del peinado original del kit."""
        for o in bpy.data.objects:
            if o.type == "CURVE" and o.parent == self.arm:
                o.hide_render = o.hide_viewport = True

    def capa_de_cabeza(self, nombre, conservar, mat, alejar, suavizar):
        """Copia de la cabeza que solo conserva la zona pedida, alisada y separada de la piel.
        Sigue los mismos huesos que la cabeza, así que acompaña cualquier pose."""
        ob = self.head.copy()
        ob.data = self.head.data.copy()
        ob.name = nombre
        bpy.context.scene.collection.objects.link(ob)
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not conservar(v.co)], context="VERTS")
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.materials.clear()
        ob.data.materials.append(mat)
        for s in ob.material_slots:  # en algunos cuerpos la piel va guardada en el objeto: que mande la capa
            s.link = "DATA"
        for mod in [m for m in ob.modifiers if m.type == "NODES"]:  # el kit le vuelve a poner la piel con nodos
            ob.modifiers.remove(mod)
        pos = 1  # justo después del espejo, antes de los huesos
        for tipo, nom in (("SMOOTH", "Alisar"), ("DISPLACE", "Separar")):
            ob.modifiers.new(nom, tipo)
            ob.modifiers.move(len(ob.modifiers) - 1, pos)
            pos += 1
        ob.modifiers["Alisar"].factor = 0.9
        ob.modifiers["Alisar"].iterations = suavizar
        ob.modifiers["Separar"].strength = alejar
        ob.modifiers["Separar"].mid_level = 0.0
        return ob

    def parpados(self, ojos, prefijo, inclinacion=-8):
        """Párpados a medio cerrar (mirada cansada o aburrida)."""
        mat = material(f"{prefijo} Parpado", self.piel, 0.5)
        dg = bpy.context.evaluated_depsgraph_get()
        for n in ojos:
            ojo = bpy.data.objects[n].evaluated_get(dg)
            pts = [ojo.matrix_world @ Vector(c) for c in ojo.bound_box]
            centro = sum(pts, Vector()) / 8
            radio = max((max(q[i] for q in pts) - min(q[i] for q in pts)) for i in range(3)) / 2
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=radio * 1.12)
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -radio * 0.05], context="VERTS")
            lid = objeto(f"{prefijo} Parpado {n}", bm, mat, subdiv=1)
            self.amarrar_a_cara(lid, Matrix.Translation(centro) @ Matrix.Rotation(math.radians(inclinacion), 4, "Y"))

    def lobulo(self, lado):
        """Punto más bajo de la oreja (lado=1 su izquierda, -1 su derecha), en coordenadas de la cabeza."""
        oreja = [v for v in self.verts if v.y > 0.9]
        v = min(oreja, key=lambda v: v.z)
        return Vector((v.x, v.y * lado, v.z))

    def linea(self, nombre, puntos, grosor, mat, cerrada=False):
        """Alambre redondo que pasa por puntos en coordenadas de la cabeza (marcos de lentes, cadenas)."""
        cu = bpy.data.curves.new(nombre, "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = grosor
        cu.bevel_resolution = 3
        sp = cu.splines.new("POLY")
        sp.points.add(len(puntos) - 1)
        for pt, q in zip(sp.points, puntos):
            pt.co = (q.x, q.y, q.z, 1)
        sp.use_cyclic_u = cerrada
        cu.materials.append(mat)
        ob = bpy.data.objects.new(nombre, cu)
        bpy.context.scene.collection.objects.link(ob)
        self.en_cabeza(ob, Matrix.Identity(4))
        return ob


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
    for l in list(m.node_tree.links):
        if l.to_socket == b.inputs["Base Color"]:
            m.node_tree.links.remove(l)
    b.inputs["Base Color"].default_value = color
    if rugosidad is not None:
        b.inputs["Roughness"].default_value = rugosidad


def estampado(m, fondo, manchas):
    """Cambia los dos colores de una tela con estampado (la de lunares del kit)."""
    rampa = next(n for n in m.node_tree.nodes if n.type == "VALTORGB")
    rampa.color_ramp.elements[0].color = fondo
    rampa.color_ramp.elements[-1].color = manchas


def esfera(nombre, radio, mat, alargar=1.0):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=radio)
    for v in bm.verts:
        v.co.z *= alargar
    return objeto(nombre, bm, mat)


def vestir(nombre_obj, *mats):
    """Cambia todos los materiales de una prenda; si se da uno solo, lo usa en todas sus partes."""
    me = bpy.data.objects[nombre_obj].data
    for i in range(len(me.materials)):
        me.materials[i] = mats[min(i, len(mats) - 1)]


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
        m = ob.modifiers.new("Subdiv", "SUBSURF")
        m.levels = m.render_levels = subdiv
    return ob


def cono(nombre, largo, radio, punta, mat, aplastar=0.8, segmentos=10, subdiv=2):
    """Cono con la base en el origen apuntando a +Z (para mechones de pelo)."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segmentos, radius1=radio, radius2=punta, depth=largo)
    for v in bm.verts:
        v.co.z += largo / 2
        v.co.x *= aplastar
    return objeto(nombre, bm, mat, subdiv=subdiv)


def apuntar(eje):
    return Vector((0, 0, 1)).rotation_difference(eje.normalized()).to_matrix().to_4x4()


def raya_en_cara(p, nombre, y, z_arriba, z_abajo, grosor, mat, separar=0.025):
    """Raya pegada a la piel de la cara entre dos alturas (cicatrices, marcas pintadas)."""
    a = Vector((p.superficie_x(y, z_arriba) + separar, y, z_arriba))
    b = Vector((p.superficie_x(y, z_abajo) + separar, y, z_abajo))
    largo = (a - b).length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=grosor, radius2=grosor, depth=largo)
    for v in bm.verts:
        v.co.x *= 0.5
    ob = objeto(nombre, bm, mat, subdiv=1)
    p.en_cabeza(ob, Matrix.Translation((a + b) / 2) @ apuntar(a - b))
    return ob


def fotos(p, carpeta, prefijo, vistas):
    """vistas: lista de (nombre, 'cuerpo'|'cara', giro_en_grados)."""
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.film_transparent = True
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
        mn = Vector([min(q[i] for q in pts) for i in range(3)])
        mx = Vector([max(q[i] for q in pts) for i in range(3)])
        return (mn + mx) / 2, mx - mn

    visibles = [o for o in sc.objects if o.type in ("MESH", "CURVE") and o.visible_get() and p.es_suyo(o)]
    cuerpo = caja(visibles)
    cara = caja([p.head])
    for nombre, cual, giro in vistas:
        centro, tam = cuerpo if cual == "cuerpo" else cara
        alto = tam.z if cual == "cuerpo" else max(tam) * 1.25
        d = alto * 1.9
        a = math.radians(giro)
        cam.location = centro + Vector((math.sin(a) * d, -math.cos(a) * d, alto * 0.12))
        cam.rotation_euler = (centro - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = 50
        sc.render.resolution_x, sc.render.resolution_y = (900, 1200) if cual == "cuerpo" else (900, 900)
        sc.render.filepath = os.path.join(carpeta, f"{prefijo}_{nombre}.png")
        bpy.ops.render.render(write_still=True)
