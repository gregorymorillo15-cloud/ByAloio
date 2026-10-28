# Arma a Ego (el agente central, representa a Gregory) como Sukuna en el cuerpo de Megumi,
# sobre una copia de «Daniel sitting at the desk»: va sentado en su escritorio de Dirección.
# Uso: blender -b --factory-startup --disable-autoexec ego_base.blend --python ego.py -- <salida.blend> <carpeta_fotos> <prefijo>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
from comun import Personaje, argumentos, material, recolorear, vestir, estampado, cono, apuntar, esfera, fotos

SALIDA, FOTOS, PREFIJO = argumentos()
p = Personaje("Man Base Rigg.018")

NEGRO_PELO = (0.012, 0.012, 0.016, 1)
NEGRO_SACO = (0.010, 0.010, 0.012, 1)
NEGRO_SOLAPA = (0.020, 0.020, 0.024, 1)
CARBON = (0.035, 0.035, 0.04, 1)
ROJO_OJOS = (0.55, 0.0, 0.02, 1)
TINTA = (0.004, 0.004, 0.005, 1)   # marcas de la cara

# ---------- quitar el escritorio y el portátil del kit; la silla se queda (va sentado) ----------
for n in ("Cube.036", "Cube.037", "Cube.043", "Cube.044", "Cube.045", "Cylinder.004", "Cylinder.007",
          "Plane.008", "Plane.009", "Plane.010", "Plane.011", "Plane.014"):
    p.borrar(n)
silla = material("Ego Silla Cuero", (0.012, 0.012, 0.014, 1), 0.45)
for s in bpy.data.objects["Cube.201"].material_slots:  # la silla del kit es azul
    s.material = silla
recolorear(bpy.data.materials["Blue"], (0.012, 0.012, 0.014, 1), 0.45)  # el marco de la silla

# ---------- ropa: conjunto negro sobrio ----------
vestir("Cube.058", material("Ego Saco Negro", NEGRO_SACO, 0.6), material("Ego Solapa", NEGRO_SOLAPA, 0.45))
camisa = material("Ego Camisa Carbon", CARBON, 0.7)
vestir("Cube.056", camisa)
estampado(bpy.data.materials["Polka Dot"], CARBON, CARBON)
pantalon = bpy.data.objects["Cube.057"]
pantalon.data.materials[0] = pantalon.data.materials[3] = material("Ego Pantalon Negro", NEGRO_SACO, 0.6)
cuero = material("Ego Zapato Negro", (0.008, 0.008, 0.01, 1), 0.35)
for n in ("Cube.055", "Cube.059"):
    vestir(n, cuero)

# ---------- ojos rojos ----------
rojo = material("Ego Ojos Rojos", ROJO_OJOS, 0.15)
for n in ("Sphere.009", "Sphere.010"):
    vestir(n, rojo)

# ---------- pelo negro en puntas desordenadas (el de Megumi) ----------
for n in ("Hair.001", "Hair.004"):
    recolorear(bpy.data.materials[n], NEGRO_PELO, 0.9)  # mate: con brillo el negro se ve gris
mat_pelo = bpy.data.materials["Hair.001"]
p.ocultar_pelo_rizado()
p.ocultar("Cube.050")   # el peinado de bloque del kit
p.reposo()
p.capa_de_cabeza("Ego Pelo Base", lambda c: (c.z > 3.75) or (c.x < 0.2 and c.z > 2.9 and abs(c.y) < 0.9),
                 mat_pelo, alejar=0.14, suavizar=10)
centro = Vector((0.02, 0.0, 3.3))
# melena de puntas anchas que se disparan hacia arriba y hacia afuera (como un erizo)
puntas = []
for el, largo, radio, n in ((80, 1.05, 0.42, 5), (60, 1.15, 0.44, 9), (40, 1.05, 0.42, 11), (18, 0.9, 0.38, 11), (0, 0.7, 0.32, 7)):
    for k in range(n):
        az = 30 + 300 * k / max(n - 1, 1) if el < 70 else 360 * k / n   # las filas bajas rodean por detrás
        frente = (az + 180) % 360 - 180                                  # 0 = delante de la cara
        if el <= 18 and abs(frente) < 110:
            continue  # no tapar la cara ni las sienes
        puntas.append((az, el, largo, radio))
for i, (az, el, largo, radio) in enumerate(puntas):
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
    eje = d + Vector((0, 0, 0.35))
    p.en_cabeza(cono(f"Ego Punta {i:02d}", largo, radio, 0.03, mat_pelo, aplastar=0.7),
                Matrix.Translation(centro + d * 0.84) @ apuntar(eje))
# flequillo en puntas desordenadas que cae sobre la frente hasta las cejas
for i, (y, largo, inclina) in enumerate([(0.62, 0.42, -0.35), (0.40, 0.46, -0.2), (0.18, 0.5, 0.1), (-0.04, 0.48, -0.1),
                                         (-0.26, 0.48, 0.15), (-0.48, 0.45, 0.25), (-0.66, 0.4, 0.4)]):
    base = Vector((p.superficie_x(y, 3.95) + 0.14, y, 4.12))
    p.en_cabeza(cono(f"Ego Flequillo {i}", largo, 0.3, 0.025, mat_pelo, aplastar=0.35),
                Matrix.Translation(base) @ apuntar(Vector((0.18, inclina, -1))))

# ---------- segundo par de ojos, debajo de los suyos ----------
ojo_bajo = material("Ego Ojo Inferior", ROJO_OJOS, 0.15)
borde = material("Ego Ojo Inferior Borde", TINTA, 0.5)
for lado in (1, -1):
    y, z = 0.28 * lado, 3.11      # justo debajo de los ojos (que están a z=3.29)
    x = p.superficie_x(y, z, 0.06)
    p.en_cabeza(esfera(f"Ego Ojo Bajo {lado}", 0.09, borde, alargar=0.55), Matrix.Translation((x, y, z)))
    p.en_cabeza(esfera(f"Ego Ojo Bajo Iris {lado}", 0.065, ojo_bajo, alargar=0.6), Matrix.Translation((x + 0.04, y, z)))

# ---------- marcas negras de la cara ----------
tinta = material("Ego Marcas", TINTA, 0.6)

def trazo(nombre, puntos, grosor=0.02):
    """Marca pintada sobre la piel que pasa por (y, z); se pega a la cara."""
    pts = [Vector((p.superficie_x(y, z, 0.08) + 0.02, y, z)) for y, z in puntos]
    p.linea(nombre, pts, grosor, tinta)

for lado in (1, -1):
    s = lado
    # una marca que sale de debajo del ojo inferior y sube hacia el pómulo, por fuera
    trazo(f"Ego Mejilla {s}", [(0.24 * s, 2.99), (0.38 * s, 2.98), (0.52 * s, 3.03), (0.62 * s, 3.12)], 0.028)

p.pose()
bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
# en el kit está sentado girado unos 35°: esa es su vista de frente
fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 35), ("tres_cuartos", "cuerpo", 70), ("cara", "cara", 35), ("cara_lado", "cara", 75)])
