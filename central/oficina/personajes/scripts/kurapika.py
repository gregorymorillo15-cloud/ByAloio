# Arma a Kurapika (jefe de Legal y registro) sobre una copia de Daniel con maletín.
# Uso: blender -b --factory-startup --disable-autoexec kurapika_base.blend --python kurapika.py -- <salida.blend> <carpeta_fotos> <prefijo>
# Versión de su última etapa en el anime: traje negro, ojos escarlata y cadenas en la mano derecha.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix
from comun import Personaje, argumentos, material, recolorear, vestir, estampado, esfera, cono, apuntar, objeto, fotos

SALIDA, FOTOS, PREFIJO = argumentos()
p = Personaje("Man Base Rigg.010")

RUBIO = (0.75, 0.55, 0.18, 1)
DORADO = (0.60, 0.42, 0.08, 1)
NEGRO_TRAJE = (0.010, 0.010, 0.012, 1)
NEGRO_SOLAPA = (0.018, 0.018, 0.022, 1)
ROJO_PIEDRA = (0.55, 0.0, 0.01, 1)
ESCARLATA = (0.60, 0.0, 0.015, 1)
PLATA = (0.80, 0.80, 0.82, 1)

p.quitar_utileria()

# ---------- traje negro, camisa blanca y corbata negra ----------
vestir("Cube.022", material("Kurapika Saco Negro", NEGRO_TRAJE, 0.6), material("Kurapika Solapa Negra", NEGRO_SOLAPA, 0.45))
estampado(bpy.data.materials["Polka Dot"], NEGRO_TRAJE, NEGRO_TRAJE)
pantalon = bpy.data.objects["Cube.021"]
pantalon.data.materials[0] = pantalon.data.materials[3] = material("Kurapika Pantalon Negro", NEGRO_TRAJE, 0.6)
cuero = material("Kurapika Zapato Negro", (0.008, 0.008, 0.01, 1), 0.35)
for n in ("Cube.019", "Cube.023"):
    vestir(n, cuero)

# ---------- ojos escarlata ----------
ojos = material("Kurapika Ojos Escarlata", ESCARLATA, 0.15)
for n in ("Sphere.005", "Sphere.006"):
    vestir(n, ojos)

# ---------- gesto serio: sin la sonrisa con dientes ----------
p.ocultar("Man Base Rigg.011", "Man Base Rigg.012")

# ---------- pelo rubio lacio en mechones con punta ----------
for n in ("Hair.001", "Hair.004"):
    recolorear(bpy.data.materials[n], RUBIO, 0.5)
mat_pelo = bpy.data.materials["Hair.001"]
p.ocultar_pelo_rizado()
p.reposo()
p.capa_de_cabeza("Kurapika Pelo Base", lambda c: (c.z > 3.9) or (c.x < 0.1 and c.z > 2.8 and abs(c.y) < 0.86),
                 mat_pelo, alejar=0.16, suavizar=10)

# flequillo en puntas que cae de lado (hacia su derecha) sobre la frente
for i, (y, largo) in enumerate([(0.62, 0.5), (0.40, 0.58), (0.18, 0.62), (-0.04, 0.62), (-0.26, 0.58), (-0.48, 0.54), (-0.68, 0.48)]):
    base = Vector((p.superficie_x(y, 3.85) + 0.12, y, 4.0))
    p.en_cabeza(cono(f"Kurapika Flequillo {i}", largo, 0.34, 0.03, mat_pelo, aplastar=0.3),
                Matrix.Translation(base) @ apuntar(Vector((0.04, -0.35, -1))))

# mechones laterales que tapan las orejas y llegan a la quijada
for lado in (1, -1):
    for i, (x, largo) in enumerate([(0.48, 0.75), (0.32, 0.85), (0.16, 0.92), (0.0, 0.95), (-0.16, 0.95), (-0.32, 0.92), (-0.48, 0.88)]):
        base = Vector((x, 0.84 * lado, 3.8))
        p.en_cabeza(cono(f"Kurapika Lado {lado} {i}", largo, 0.17, 0.02, mat_pelo, aplastar=1.0),
                    Matrix.Translation(base) @ apuntar(Vector((0.05, 0.12 * lado, -1))))

# nuca: mechones en punta por detrás
for i, y in enumerate([-0.6, -0.3, 0.0, 0.3, 0.6]):
    base = Vector((-0.8, y, 3.4))
    p.en_cabeza(cono(f"Kurapika Nuca {i}", 0.85, 0.22, 0.02, mat_pelo), Matrix.Translation(base) @ apuntar(Vector((-0.3, y * 0.3, -1))))

# ---------- arete largo con piedra roja en su oreja izquierda ----------
oro = material("Kurapika Oro", DORADO, 0.25, 1.0)
q = p.lobulo(1) + Vector((0.0, 0.26, 0.0))
p.en_cabeza(esfera("Kurapika Arete Gancho", 0.05, oro), Matrix.Translation(q))
p.linea("Kurapika Arete Cadena", [q, q + Vector((0, 0.01, -0.32))], 0.012, oro)
p.en_cabeza(esfera("Kurapika Arete Piedra", 0.075, material("Kurapika Piedra Roja", ROJO_PIEDRA, 0.15), alargar=1.5),
            Matrix.Translation(q + Vector((0, 0.01, -0.42))))

p.pose()

# ---------- cadenas: un anillo en cada dedo de la mano derecha y una cadena que cuelga ----------
def eslabon(bm, centro, eje_anillo, radio, grosor, seg=10, segm=5):
    """Agrega un aro (toro) al bmesh, con su hueco mirando hacia eje_anillo."""
    rot = Vector((0, 0, 1)).rotation_difference(eje_anillo.normalized()).to_matrix()
    anillos = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        fila = []
        for j in range(segm):
            b = 2 * math.pi * j / segm
            r = radio + grosor * math.cos(b)
            fila.append(bm.verts.new(centro + rot @ Vector((r * math.cos(a), r * math.sin(a), grosor * math.sin(b)))))
        anillos.append(fila)
    for i in range(seg):
        for j in range(segm):
            bm.faces.new((anillos[i][j], anillos[(i + 1) % seg][j], anillos[(i + 1) % seg][(j + 1) % segm], anillos[i][(j + 1) % segm]))


plata = material("Kurapika Cadena Plata", PLATA, 0.2, 1.0)
arm = p.arm
for i, (dedo, largo) in enumerate((("thumb", 6), ("f_index", 10), ("f_middle", 13), ("f_ring", 9), ("f_pinky", 7))):
    hueso = arm.pose.bones[f"{dedo}.01.R"]
    cab, punta = arm.matrix_world @ hueso.head, arm.matrix_world @ hueso.tail
    bm = bmesh.new()
    anillo = (cab + punta) / 2
    eslabon(bm, anillo, punta - cab, 0.016, 0.005, seg=14)
    caida = Vector((0.03 * (i - 2), -0.8, -1.0)).normalized()  # cae por delante del maletín
    lateral = caida.cross(Vector((0, 0, 1))).normalized()
    paso = 0.022
    for k in range(largo):
        c = anillo + caida * (0.022 + paso * k)
        eslabon(bm, c, lateral if k % 2 == 0 else caida.cross(lateral), 0.012, 0.0035)
    fin = anillo + caida * (0.022 + paso * largo + 0.012)
    bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.011, radius2=0.0, depth=0.04,
                          matrix=Matrix.Translation(fin) @ apuntar(caida))
    ob = objeto(f"Kurapika Cadena {dedo}", bm, plata)
    ob.parent = arm
    ob.parent_type = "BONE"
    ob.parent_bone = f"{dedo}.01.R"
    bpy.context.view_layer.update()
    ob.matrix_world = Matrix.Identity(4)

bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 0), ("tres_cuartos", "cuerpo", 35), ("cara", "cara", 15), ("cara_lado", "cara", 60), ("mano", "cuerpo", -40)])
