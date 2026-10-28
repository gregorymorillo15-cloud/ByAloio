# Arma a Netero (jefe de Estudio y método) sobre una copia de Anthony con laptop.
# Uso: blender -b --factory-startup --disable-autoexec netero_base.blend --python netero.py -- <salida.blend> <carpeta_fotos> <prefijo>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
from comun import Personaje, argumentos, material, recolorear, vestir, cono, apuntar, esfera, fotos

SALIDA, FOTOS, PREFIJO = argumentos()
p = Personaje("Man Base Rigg.043")

BLANCO = (0.80, 0.80, 0.78, 1)
LINO = (0.70, 0.68, 0.62, 1)
GRIS = (0.025, 0.025, 0.03, 1)
MARRON = (0.06, 0.025, 0.01, 1)

p.quitar_utileria()
p.borrar("Torus")  # lentes

# ---------- camisa blanca de lino y pantalón gris ----------
lino = material("Netero Camisa Lino", LINO, 0.85)
for n in ("Cube.132", "Cube.135", "Cube.131"):
    vestir(n, lino)
vestir("Cube.130", material("Netero Pantalon Gris", GRIS, 0.85))
cuero = material("Netero Zapato Marron", MARRON, 0.5)
for n in ("Plane.023", "Plane.024"):
    vestir(n, cuero)

# ---------- calvo, con moño, barba larga, bigote y cejas caídas ----------
for n in ("Hair.010", "Hair.011"):
    recolorear(bpy.data.materials[n], BLANCO, 0.6)
blanco = bpy.data.materials["Hair.010"]
p.ocultar_pelo_rizado()
p.reposo()

# calvo: a la pieza de pelo y barba de Anthony se le quita la coronilla
import bmesh
pelo_barba = bpy.data.objects["Cube.134"]
a_cabeza = p.H.inverted() @ pelo_barba.matrix_world
bm = bmesh.new()
bm.from_mesh(pelo_barba.data)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if (a_cabeza @ v.co).z > 3.3], context="VERTS")
bm.to_mesh(pelo_barba.data)
bm.free()

p.en_cabeza(esfera("Netero Mono", 0.24, blanco), Matrix.Translation((-0.25, 0, 4.22)))
p.en_cabeza(cono("Netero Mono Punta", 0.35, 0.14, 0.05, blanco), Matrix.Translation((-0.28, 0, 4.36)) @ apuntar(Vector((-0.4, 0, 1))))

p.en_cabeza(cono("Netero Barba", 2.0, 0.55, 0.06, blanco, aplastar=0.6), Matrix.Translation((0.45, 0, 2.6)) @ apuntar(Vector((0.22, 0, -1))))
for lado in (1, -1):
    y = 0.08 * lado
    base = Vector((p.superficie_x(0.1, 2.88) + 0.04, y, 2.88))
    p.en_cabeza(cono(f"Netero Bigote {lado}", 0.75, 0.12, 0.02, blanco, aplastar=0.7), Matrix.Translation(base) @ apuntar(Vector((0.05, lado, -0.7))))
    ceja = Vector((p.superficie_x(0.45, 3.6) + 0.03, 0.45 * lado, 3.6))
    p.en_cabeza(cono(f"Netero Ceja {lado}", 0.6, 0.09, 0.02, blanco, aplastar=0.6), Matrix.Translation(ceja) @ apuntar(Vector((0.15, 0.6 * lado, -1))))

# ---------- un poco más bajo que los demás ----------
p.pose()
p.arm.scale *= 0.93
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 0), ("tres_cuartos", "cuerpo", 35), ("cara", "cara", 15)])
