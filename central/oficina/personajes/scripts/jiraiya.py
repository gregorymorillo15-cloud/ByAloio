# Arma a Jiraiya (jefe de Comercial y marca) sobre una copia del cuerpo de Anthony.
# Uso: blender -b --factory-startup --disable-autoexec jiraiya_base.blend --python jiraiya.py -- <salida.blend> <carpeta_fotos> <prefijo>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
from comun import Personaje, argumentos, material, recolorear, vestir, cono, apuntar, raya_en_cara, fotos

SALIDA, FOTOS, PREFIJO = argumentos()
p = Personaje("Man Base Rigg.051")

# ---------- colores (lineales) ----------
BLANCO_PELO = (0.78, 0.78, 0.76, 1)
ROJO = (0.26, 0.010, 0.008, 1)
ROJO_OSCURO = (0.16, 0.006, 0.005, 1)
OLIVA = (0.055, 0.075, 0.025, 1)
VERDE_PANTALON = (0.022, 0.030, 0.016, 1)
MARRON = (0.10, 0.04, 0.015, 1)
MARRON_OSCURO = (0.04, 0.016, 0.006, 1)
ROJO_MARCA = (0.55, 0.01, 0.01, 1)

# ---------- 1. limpiar: sin utilería, sin lentes y sin barba ----------
p.quitar_utileria()
p.borrar("Torus.002")      # lentes
p.ocultar("Cube.150")      # barba

# ---------- 2. ropa de calle ----------
vestir("Cube.152", material("Jiraiya Sobrecamisa Roja", ROJO, 0.75))
vestir("Cube.151", material("Jiraiya Cuello Rojo", ROJO_OSCURO, 0.75))
vestir("Cube.153", material("Jiraiya Camiseta Oliva", OLIVA, 0.8))
vestir("Cube.154", material("Jiraiya Pantalon Verde", VERDE_PANTALON, 0.8))
cuero = material("Jiraiya Zapato Cuero Marron", MARRON, 0.45)
cordon = material("Jiraiya Cordon", MARRON_OSCURO, 0.7)
for n in ("Plane.050", "Plane.052"):
    vestir(n, cuero, cordon)

# ---------- 3. pelo blanco ----------
for n in ("Hair.011", "Hair.012"):
    recolorear(bpy.data.materials[n], BLANCO_PELO, 0.55)
mat_pelo = bpy.data.materials["Hair.012"]

p.reposo()
centro = Vector((0.02, 0.0, 3.25))

# melena en punta que cae por la espalda, abierta hacia afuera
melena = [  # (azimut desde el frente, elevación, largo, radio)
    (180, 30, 3.8, 0.72), (150, 30, 3.5, 0.68), (210, 30, 3.5, 0.68),
    (125, 20, 3.0, 0.60), (235, 20, 3.0, 0.60), (100, 15, 2.4, 0.50), (260, 15, 2.4, 0.50),
    (165, 55, 3.2, 0.66), (195, 55, 3.2, 0.66), (140, 60, 2.8, 0.60), (220, 60, 2.8, 0.60), (180, 75, 2.6, 0.60),
    (165, 5, 3.6, 0.66), (195, 5, 3.6, 0.66), (180, 0, 3.9, 0.70),
]
for i, (az, el, largo, radio) in enumerate(melena):
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
    eje = d * 0.3 + Vector((-0.38, 0, -1.0))  # cae por la espalda
    eje.y += d.y * 0.2  # se abre un poco hacia los lados
    p.en_cabeza(cono(f"Jiraiya Melena {i:02d}", largo, radio, 0.04, mat_pelo), Matrix.Translation(centro + d * 0.80) @ apuntar(eje))

# picos que se levantan en la coronilla
for i, (az, el, largo, radio) in enumerate([(150, 70, 1.1, 0.40), (210, 70, 1.1, 0.40), (120, 55, 1.0, 0.38), (240, 55, 1.0, 0.38)]):
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
    eje = d + Vector((-0.6, 0, 0.6))
    p.en_cabeza(cono(f"Jiraiya Pico {i:02d}", largo, radio, 0.03, mat_pelo), Matrix.Translation(centro + d * 0.80) @ apuntar(eje))

# dos mechones largos que enmarcan la cara hasta la quijada
for lado in (1, -1):
    base = Vector((0.45, 0.82 * lado, 3.75))
    eje = Vector((0.15, 0.12 * lado, -1.0))
    p.en_cabeza(cono(f"Jiraiya Mechon {'izq' if lado > 0 else 'der'}", 1.7, 0.26, 0.03, mat_pelo, aplastar=0.6),
                Matrix.Translation(base) @ apuntar(eje))

# ---------- 4. líneas rojas bajo los ojos ----------
marca = material("Jiraiya Marca Roja", ROJO_MARCA, 0.6)
for lado in (1, -1):
    raya_en_cara(p, f"Jiraiya Marca {'izq' if lado > 0 else 'der'}", 0.30 * lado, 3.17, 2.82, 0.028, marca, separar=0.02)

# ---------- 5. un poco más alto que los demás ----------
p.pose()
p.arm.scale *= 1.07
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)

fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 0), ("tres_cuartos", "cuerpo", 35), ("espalda", "cuerpo", 150), ("cara", "cara", 15)])
