# Arma a Shikamaru (jefe de Clientes y entrega) sobre una copia de Daniel presentando.
# Uso: blender -b --factory-startup --disable-autoexec shikamaru_base.blend --python shikamaru.py -- <salida.blend> <carpeta_fotos> <prefijo>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
from comun import Personaje, argumentos, material, recolorear, vestir, cono, apuntar, esfera, fotos

SALIDA, FOTOS, PREFIJO = argumentos()
p = Personaje("Man Base Rigg.004")

NEGRO_PELO = (0.018, 0.018, 0.02, 1)
CARBON = (0.03, 0.03, 0.034, 1)
CARBON_OSCURO = (0.016, 0.016, 0.018, 1)
OLIVA = (0.05, 0.068, 0.022, 1)
PANTALON = (0.012, 0.012, 0.015, 1)
CUERO_NEGRO = (0.012, 0.012, 0.014, 1)
PLATA = (0.75, 0.75, 0.77, 1)

p.quitar_utileria()

# ---------- ropa ----------
vestir("Cube.009", material("Shikamaru Saco Carbon", CARBON, 0.8), material("Shikamaru Saco Carbon Oscuro", CARBON_OSCURO, 0.8))
vestir("Cube.005", material("Shikamaru Camisa Oliva", OLIVA, 0.8))  # la corbata queda del mismo verde y no se nota
pantalon = bpy.data.objects["Cube.007"]
pantalon.data.materials[0] = pantalon.data.materials[3] = material("Shikamaru Pantalon", PANTALON, 0.8)
cuero = material("Shikamaru Zapato Negro", CUERO_NEGRO, 0.45)
for n in ("Cube.004", "Cube.014"):
    vestir(n, cuero)

# ---------- pelo negro recogido en coleta alta ----------
for n in ("Hair.001", "Hair.004"):
    recolorear(bpy.data.materials[n], NEGRO_PELO, 0.45)
mat_pelo = bpy.data.materials["Hair.001"]
p.ocultar_pelo_rizado()
p.reposo()
p.capa_de_cabeza("Shikamaru Pelo Peinado", lambda c: c.z > 3.86 or (c.x < 0.3 and c.z > 3.5) or (c.x < -0.2 and c.z > 2.95),
                 mat_pelo, alejar=0.07, suavizar=8)
nudo = Vector((-0.42, 0, 4.02))
p.en_cabeza(esfera("Shikamaru Liga", 0.2, material("Shikamaru Liga", (0.05, 0.03, 0.02, 1), 0.6)), Matrix.Translation(nudo))
for i, (lado, atras, largo) in enumerate([(0, 0, 1.15), (0.35, 0.2, 1.0), (-0.35, 0.2, 1.0), (0.2, -0.25, 0.95), (-0.2, -0.25, 0.95), (0, 0.45, 0.9)]):
    eje = Vector((-0.55 - atras, lado, 1.0))
    p.en_cabeza(cono(f"Shikamaru Coleta {i}", largo, 0.24, 0.03, mat_pelo, aplastar=0.9), Matrix.Translation(nudo) @ apuntar(eje))

# ---------- cara: mirada cansada y aretes ----------
p.parpados(("Sphere.001", "Sphere.002"), "Shikamaru", inclinacion=-4)
plata = material("Shikamaru Arete Plata", PLATA, 0.25, 1.0)
for lado in (1, -1):
    q = p.lobulo(lado)
    p.en_cabeza(esfera(f"Shikamaru Arete {lado}", 0.06, plata), Matrix.Translation(q + Vector((0, 0.05 * lado, -0.02))))

p.pose()
bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 0), ("tres_cuartos", "cuerpo", 35), ("espalda", "cuerpo", 150), ("cara", "cara", 15)])
