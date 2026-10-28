# Arma a los agentes de Comercial y marca y de Clientes y entrega sobre los cuerpos sentados del kit.
# Nombres de anime (Naruto, Jujutsu Kaisen, Hunter x Hunter) elegidos por el puesto; ropa normal del kit en los
# colores de cada personaje, sin símbolos del anime (D-0056). Ninguno se parece a otro: cada cuerpo se usa dos
# veces con pelo, colores y rasgos distintos. Personajes femeninos: pecho grande y blusa en V (Gregory, 2026-10-28).
# Uso: blender -b --factory-startup --disable-autoexec "<kit>/<Cuerpo> sitting at the desk.blend" --python agentes.py -- <salida.blend> <carpeta_fotos> <agente>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
from comun import Personaje, material, recolorear, esfera, fotos
import peinados as pe
import uniforme as u

args = sys.argv[sys.argv.index("--") + 1:]
SALIDA, FOTOS, AGENTE = args[0], args[1], args[2]

# piezas de cada cuerpo sentado del kit
BASES = {
    "daniel": dict(cabeza="Man Base Rigg.018", ojos=("Sphere.009", "Sphere.010"), pelo=("Cube.050",), cejas="Plane.016",
                   ropa={"chaqueta": "Cube.058", "camisa": "Cube.056", "pantalon": "Cube.057"}, zapatos=("Cube.055", "Cube.059")),
    "amelia": dict(cabeza="Man Base Rigg.034", ojos=("Sphere.017", "Sphere.018"), pelo=("Cube.104",), cejas="Plane.026",
                   ropa={"chaqueta": "Cube.102", "camisa": "Cube.101", "pantalon": "Cube.099"}, zapatos=("Cube.103", "Cube.105")),
    "agnes": dict(cabeza="Man Base Rigg.076", ojos=("Sphere.044", "Sphere.045"), pelo=("Cube.196",), cejas="Plane.075",
                  ropa={"top": "Cube.193", "pantalon": "Cube.195"}, zapatos=("Cube.191", "Cube.197")),
    "anthony": dict(cabeza="Man Base Rigg.047", ojos=("Sphere.023", "Sphere.024"), pelo=("Cube.142",), cejas="Plane.045",
                    ropa={"camisa": "Cube.144", "cuello": "Cube.143", "camiseta": "Cube.145", "pantalon": "Cube.146"},
                    zapatos=("Plane.046", "Plane.048"), quitar=("Plane.047", "Torus.001")),   # barba y lentes
}

C = lambda r, g, b: (r, g, b, 1)
# agente: cuerpo, puesto, colores (lineales) y peinado
AGENTES = {
    "hinata": dict(base="amelia", mujer=True, pelo=C(0.025, 0.025, 0.07), ojos=C(0.72, 0.68, 0.82),
                   ropa={"chaqueta": C(0.55, 0.50, 0.62), "camisa": C(0.02, 0.02, 0.05), "pantalon": C(0.012, 0.014, 0.035)},
                   zapatos=C(0.02, 0.02, 0.03), peinado="hinata"),
    "nobara": dict(base="agnes", mujer=True, pelo=C(0.11, 0.025, 0.006), ojos=C(0.12, 0.05, 0.02),
                   ropa={"top": (C(0.85, 0.85, 0.86), C(0.85, 0.85, 0.86), C(0.012, 0.012, 0.018)), "pantalon": C(0.01, 0.01, 0.014)},
                   zapatos=C(0.06, 0.025, 0.01), peinado="nobara"),
    "sai": dict(base="daniel", pelo=C(0.006, 0.006, 0.008), ojos=None, piel=C(0.62, 0.47, 0.40),
                ropa={"chaqueta": (C(0.035, 0.035, 0.04), C(0.02, 0.02, 0.024)), "camisa": C(0.25, 0.012, 0.012), "pantalon": C(0.01, 0.01, 0.012)},
                zapatos=C(0.008, 0.008, 0.01), peinado="sai"),
    "neji": dict(base="anthony", pelo=C(0.035, 0.018, 0.01), ojos=C(0.72, 0.68, 0.82),
                 ropa={"camisa": C(0.62, 0.56, 0.45), "cuello": C(0.62, 0.56, 0.45), "camiseta": C(0.20, 0.17, 0.12), "pantalon": C(0.03, 0.025, 0.02)},
                 zapatos=C(0.02, 0.015, 0.01), peinado="neji"),
    "sakura": dict(base="amelia", mujer=True, pelo=C(0.85, 0.30, 0.40), ojos=C(0.05, 0.30, 0.10),
                   ropa={"chaqueta": (C(0.32, 0.01, 0.015), C(0.22, 0.008, 0.01)), "camisa": C(0.80, 0.78, 0.75), "pantalon": C(0.012, 0.012, 0.015)},
                   zapatos=C(0.02, 0.012, 0.012), peinado="sakura"),
    "killua": dict(base="daniel", pelo=C(0.82, 0.83, 0.86), ojos=C(0.05, 0.25, 0.65),
                   ropa={"chaqueta": (C(0.06, 0.035, 0.12), C(0.04, 0.025, 0.08)), "camisa": C(0.85, 0.85, 0.86), "pantalon": C(0.02, 0.025, 0.06)},
                   zapatos=C(0.25, 0.20, 0.22), peinado="killua"),
    "gon": dict(base="anthony", pelo=C(0.004, 0.012, 0.006), ojos=C(0.12, 0.06, 0.02),
                ropa={"camisa": C(0.04, 0.14, 0.04), "cuello": C(0.04, 0.14, 0.04), "camiseta": C(0.01, 0.04, 0.012), "pantalon": C(0.03, 0.09, 0.03)},
                zapatos=C(0.03, 0.08, 0.03), peinado="gon"),
    "shoko": dict(base="agnes", mujer=True, pelo=C(0.22, 0.12, 0.06), ojos=C(0.08, 0.05, 0.03),
                  ropa={"top": (C(0.05, 0.05, 0.055), C(0.80, 0.80, 0.80), C(0.80, 0.80, 0.80)), "pantalon": C(0.03, 0.03, 0.035)},
                  zapatos=C(0.01, 0.01, 0.012), peinado="shoko", cansada=True, lunar=True),
}

A = AGENTES[AGENTE]
B = BASES[A["base"]]
p = Personaje(B["cabeza"])
N = AGENTE.capitalize()

# ---------- quitar el escritorio, el portátil y la taza del kit; la silla se queda, en negro ----------
for o in list(bpy.data.objects):
    if o.type == "MESH" and not p.es_suyo(o) and not o.name.startswith("Circle"):
        mats = [s.material.name for s in o.material_slots if s.material]
        if not any(m.startswith(("Blue", "Metal.008", "White.008", "Black.002")) for m in mats):
            bpy.data.objects.remove(o)
negro = (0.012, 0.012, 0.014, 1)
recolorear(bpy.data.materials["Blue"], negro, 0.45)
for n in B.get("quitar", ()):
    p.borrar(n)


def pintar(nombre, colores, rugosidad=0.7):
    """Viste una prenda; con varios colores, uno por cada material de la prenda (en orden)."""
    ob = bpy.data.objects[nombre]
    colores = colores if isinstance(colores, tuple) and isinstance(colores[0], tuple) else (colores,)
    for i, s in enumerate(ob.material_slots):
        s.material = material(f"{N} {nombre} {i}", colores[min(i, len(colores) - 1)], rugosidad)


for pieza, color in A["ropa"].items():
    pintar(B["ropa"][pieza], color)
for z in B["zapatos"]:
    pintar(z, A["zapatos"], 0.4)
if A.get("ojos"):
    for o in B["ojos"]:
        pintar(o, A["ojos"], 0.15)
if A.get("piel"):   # Sai: piel muy pálida
    for m in bpy.data.materials:
        if m.name.startswith("Skin") and m.users:
            recolorear(m, A["piel"])
    p.piel = A["piel"]

# ---------- pelo ----------
pelo = material(f"{N} Pelo", A["pelo"], 0.8)
pintar(B["cejas"], A["pelo"], 0.8)
p.reposo()
estilo = A["peinado"]
if estilo == "sai":
    for o in B["pelo"]:
        pintar(o, A["pelo"], 0.6)      # el peinado corto y pulcro del kit, en negro
else:
    p.ocultar_pelo_rizado()
    p.ocultar(*B["pelo"])
if estilo == "hinata":        # larga y lisa, flequillo recto y dos mechones que enmarcan la cara
    pe.gorro(p, N, pelo, frente_libre=False)
    pe.melena(p, N, pelo, largo=2.6)
    pe.cortinas(p, N, pelo, largo=1.9)
    pe.flequillo(p, N, pelo, [(y, 0.5, 0.0) for y in (0.6, 0.4, 0.2, 0.0, -0.2, -0.4, -0.6)], radio=0.24, punta=0.12)
elif estilo == "nobara":      # melena corta a la altura de la mandíbula, raya al lado
    pe.gorro(p, N, pelo)
    pe.lados(p, N, pelo, largo=1.05, radio=0.24)
    pe.melena(p, N, pelo, largo=1.15, radio=0.45, aplastar=0.7, atras=0.1, desde=100)
    pe.flequillo(p, N, pelo, [(0.62, 0.45, -0.6), (0.4, 0.5, -0.7), (0.18, 0.5, -0.8), (-0.04, 0.42, -0.9)], radio=0.28)
elif estilo == "neji":        # largo, castaño, raya al medio y dos mechones largos delante
    pe.gorro(p, N, pelo)
    pe.melena(p, N, pelo, largo=2.8, radio=0.48, aplastar=0.5)
    pe.cortinas(p, N, pelo, largo=1.6, radio=0.2)
    pe.flequillo(p, N, pelo, [(0.25, 0.55, 0.5), (-0.25, 0.55, -0.5)], radio=0.22)
elif estilo == "sakura":      # rosa, a los hombros, frente despejada con raya al lado
    pe.gorro(p, N, pelo)
    pe.lados(p, N, pelo, largo=1.45, radio=0.22)
    pe.melena(p, N, pelo, largo=1.6, radio=0.45, aplastar=0.65, atras=0.12, desde=100)
    pe.flequillo(p, N, pelo, [(0.62, 0.55, 0.2), (0.45, 0.6, 0.25), (-0.55, 0.55, -0.2)], radio=0.24)
elif estilo == "killua":      # blanco, esponjoso y en puntas hacia todos lados
    pe.gorro(p, N, pelo, frente_libre=False)
    pe.puntas(p, N, pelo, [(80, 0.75, 0.42, 6), (55, 0.85, 0.44, 10), (30, 0.8, 0.42, 12), (8, 0.65, 0.38, 12)],
              subir=0.1, aplastar=0.85, punta=0.08)
    pe.flequillo(p, N, pelo, [(y, 0.55, -y * 0.6) for y in (0.55, 0.3, 0.05, -0.2, -0.45)], radio=0.28, punta=0.06, adelante=0.4)
elif estilo == "gon":         # negro verdoso, en puntas altas que se disparan hacia arriba
    pe.gorro(p, N, pelo)
    pe.puntas(p, N, pelo, [(85, 1.4, 0.42, 6), (65, 1.3, 0.42, 9), (45, 1.1, 0.4, 10), (25, 0.8, 0.36, 8)],
              subir=1.4, aplastar=0.8, punta=0.03)
elif estilo == "shoko":       # castaño claro, a los hombros, con flequillo largo de lado que tapa media frente
    pe.gorro(p, N, pelo)
    pe.lados(p, N, pelo, largo=1.5, radio=0.24, abrir=0.2)
    pe.melena(p, N, pelo, largo=1.55, radio=0.5, aplastar=0.6, atras=0.15, desde=100)
    pe.flequillo(p, N, pelo, [(0.6, 0.7, -0.9), (0.38, 0.75, -1.0), (0.16, 0.7, -1.1), (-0.06, 0.6, -1.2)], radio=0.3)

# ---------- rasgos ----------
if A.get("cansada"):
    p.parpados(B["ojos"], N, inclinacion=-4)
if A.get("lunar"):            # Shoko: lunar bajo el ojo izquierdo
    y, z = 0.34, 3.05
    p.en_cabeza(esfera(f"{N} Lunar", 0.035, material(f"{N} Lunar", (0.02, 0.012, 0.01, 1), 0.6)),
                Matrix.Translation((p.superficie_x(y, z, 0.06) + 0.01, y, z)))
if A.get("mujer"):
    top = B["ropa"].get("camisa", B["ropa"].get("top"))
    prendas = [B["ropa"][k] for k in ("camisa", "chaqueta", "top") if k in B["ropa"]]
    u.busto(p, prendas, cantidad=0.16, radio=0.2)
    u.escote(p, top, material(f"{N} Piel", p.piel, 0.5))
p.pose()

bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
frente = math.degrees(p.arm.matrix_world.to_euler().z) - 19   # sentados en el kit van girados: esa es su vista de frente
fotos(p, FOTOS, AGENTE, [("frente", "cuerpo", frente), ("tres_cuartos", "cuerpo", frente + 35), ("cara", "cara", frente)])
