# Arma a Nanami (jefe de Finanzas) sobre una copia de Daniel con iPad.
# Uso: blender -b --factory-startup --disable-autoexec nanami_base.blend --python nanami.py -- <salida.blend> <carpeta_fotos> <prefijo>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
from comun import Personaje, argumentos, material, recolorear, vestir, estampado, fotos

SALIDA, FOTOS, PREFIJO = argumentos()
p = Personaje("Man Base Rigg.001")

RUBIO = (0.62, 0.42, 0.13, 1)
BEIGE = (0.36, 0.27, 0.15, 1)
BEIGE_OSCURO = (0.24, 0.17, 0.09, 1)
AZUL_CAMISA = (0.10, 0.18, 0.42, 1)
LEOPARDO_FONDO = (0.55, 0.36, 0.06, 1)
LEOPARDO_MANCHA = (0.03, 0.015, 0.005, 1)
MARRON = (0.06, 0.025, 0.01, 1)
MARCO = (0.015, 0.012, 0.01, 1)

p.quitar_utileria()

# ---------- traje beige, camisa azul y corbata tipo leopardo ----------
vestir("Cube.008", material("Nanami Saco Beige", BEIGE, 0.75), material("Nanami Saco Beige Oscuro", BEIGE_OSCURO, 0.75))
pantalon = bpy.data.objects["Cube.010"]
pantalon.data.materials[0] = material("Nanami Pantalon Beige", BEIGE, 0.75)
pantalon.data.materials[3] = material("Nanami Pantalon Beige Ruedo", BEIGE_OSCURO, 0.75)
bpy.data.objects["Cube.011"].data.materials[0] = material("Nanami Camisa Azul", AZUL_CAMISA, 0.7)
estampado(bpy.data.materials["Polka Dot"], LEOPARDO_FONDO, LEOPARDO_MANCHA)
cuero = material("Nanami Zapato Marron", MARRON, 0.4)
for n in ("Cube.006", "Cube.012"):
    vestir(n, cuero)

# ---------- pelo rubio peinado de lado ----------
for n in ("Hair.001", "Hair.004"):
    recolorear(bpy.data.materials[n], RUBIO, 0.5)

# ---------- lentes de marco grueso ----------
p.reposo()
marco = material("Nanami Marco Lentes", MARCO, 0.3)
fx = p.superficie_x(0.255, 3.29) + 0.13
for lado in (1, -1):
    cy, cz, a, b = 0.27 * lado, 3.30, 0.23, 0.16
    pts = []
    for k in range(32):
        t = 2 * math.pi * k / 32
        c, s = math.cos(t), math.sin(t)
        pts.append(Vector((fx, cy + a * math.copysign(abs(c) ** 0.45, c), cz + b * math.copysign(abs(s) ** 0.45, s))))
    p.linea(f"Nanami Aro {lado}", pts, 0.035, marco, cerrada=True)
    p.linea(f"Nanami Patilla {lado}", [Vector((fx - 0.02, 0.50 * lado, 3.36)), Vector((0.45, 0.95 * lado, 3.38)), Vector((0.05, 1.05 * lado, 3.36))], 0.025, marco)
p.linea("Nanami Puente", [Vector((fx, 0.05, 3.36)), Vector((fx + 0.03, 0, 3.38)), Vector((fx, -0.05, 3.36))], 0.03, marco)

p.pose()
bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 0), ("tres_cuartos", "cuerpo", 35), ("cara", "cara", 15)])
