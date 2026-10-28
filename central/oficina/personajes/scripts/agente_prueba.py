# Prueba del uniforme de los agentes sobre una copia de «Amelia sitting at the desk» (van sentados en la oficina).
# Tres variantes de la mezcla Aldea de la Hoja + Escuela de Hechicería:
#   1  chaqueta de hechicero (oscura, cuello alto, botones dorados) con el chaleco verde de la Hoja encima
#   2  ropa marino y chaleco verde de la Hoja con cuatro bolsillos, y el cuello alto y los botones del hechicero
#   3  una sola prenda: chaqueta de hechicero de cuello alto, en el verde oliva de la Hoja, con bolsillos en el pecho
# Uso: blender -b --factory-startup --disable-autoexec amelia_base.blend --python agente_prueba.py -- <salida.blend> <carpeta_fotos> <prefijo> <variante>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from comun import Personaje, material, recolorear, vestir, estampado, fotos
import uniforme as u

args = sys.argv[sys.argv.index("--") + 1:]
SALIDA, FOTOS, PREFIJO, VARIANTE = args[0], args[1], args[2], int(args[3])
p = Personaje("Man Base Rigg.034")

MARINO = (0.010, 0.013, 0.030, 1)          # azul marino de la Hoja
NEGRO_AZUL = (0.006, 0.007, 0.014, 1)      # negro azulado de la chaqueta de hechicero
OLIVA = (0.060, 0.075, 0.028, 1)           # verde del chaleco
OLIVA_OSCURO = (0.035, 0.045, 0.016, 1)
DORADO = (0.62, 0.43, 0.10, 1)

# fuera el escritorio, el portátil y la taza del kit; la silla se queda, en negro
for n in ("Cube.108", "Cube.109", "Cube.110", "Cube.111", "Cube.112", "Cylinder.009", "Cylinder.013",
          "Plane.037", "Plane.038", "Plane.039", "Plane.040", "Plane.041"):
    p.borrar(n)
negro = material("Agente Silla", (0.012, 0.012, 0.014, 1), 0.45)
for s in bpy.data.objects["Cube.113"].material_slots:
    s.material = negro
recolorear(bpy.data.materials["Blue"], (0.012, 0.012, 0.014, 1), 0.45)

oro = material("Agente Boton Dorado", DORADO, 0.25, 1.0)
if VARIANTE:   # variante 0 = ropa normal del kit (Gregory descartó el uniforme el 2026-10-28)
    vestir("Cube.099", material("Agente Pantalon Marino", MARINO, 0.7))
    zapato = material("Agente Zapato Negro", (0.008, 0.008, 0.01, 1), 0.35)
    for n in ("Cube.103", "Cube.105"):
        vestir(n, zapato)

if VARIANTE == 0:
    pass
elif VARIANTE == 1:
    chaqueta = material("Agente Chaqueta Hechicero", NEGRO_AZUL, 0.55)
    vestir("Cube.102", chaqueta)
    vestir("Cube.101", material("Agente Camisa", NEGRO_AZUL, 0.6))
    verde = material("Agente Chaleco Verde", OLIVA, 0.8)
elif VARIANTE == 2:
    vestir("Cube.102", material("Agente Manga Marino", MARINO, 0.7))
    vestir("Cube.101", material("Agente Camisa Marino", MARINO, 0.7))
    verde = material("Agente Chaleco Verde", OLIVA, 0.8)
else:
    vestir("Cube.102", material("Agente Chaqueta Oliva", OLIVA, 0.65), material("Agente Solapa Oliva", OLIVA_OSCURO, 0.6))
    vestir("Cube.101", material("Agente Camisa Oliva", OLIVA_OSCURO, 0.65))
    verde = material("Agente Bolsillo Oliva", OLIVA_OSCURO, 0.7)

MUJER = len(args) > 4 and args[4] == "mujer"
p.reposo()
if MUJER:
    # Personajes femeninos, siempre (Gregory, 2026-10-28): pecho grande (referencia Tsunade) y blusa con escote en V.
    u.busto(p, ("Cube.101", "Cube.102"), cantidad=0.16, radio=0.2)   # antes del chaleco, que se copia de la chaqueta
    u.escote(p, "Cube.101", material("Agente Piel", p.piel, 0.5))
elif VARIANTE:
    cuello = u.cuello_alto(p, material("Agente Cuello", NEGRO_AZUL if VARIANTE == 1 else (MARINO if VARIANTE == 2 else OLIVA), 0.6))
if VARIANTE == 0:
    p.pose()
    bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
    fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 31), ("tres_cuartos", "cuerpo", 66), ("perfil", "cuerpo", 121), ("cara", "cara", 31)])
    sys.exit(0)
if VARIANTE in (1, 2):
    u.chaleco(p, "Cube.102", verde, grosor=0.05 if VARIANTE == 2 else 0.045)
bpy.context.view_layer.update()
pecho = u.Pecho(p, "Cube.101")
u.botones(p, pecho, (0.52, 0.42) if MUJER else (0.88, 0.76, 0.64, 0.52), oro)   # botones dorados, como el hechicero
if VARIANTE == 2:
    pecho_chaleco = u.Pecho(p, "Chaleco")
    u.bolsillos(p, pecho_chaleco, ((0.24, 0.72), (-0.24, 0.72), (0.24, 0.42), (-0.24, 0.42)), verde)
elif VARIANTE == 1:
    pecho_chaleco = u.Pecho(p, "Chaleco")
    u.bolsillos(p, pecho_chaleco, ((0.24, 0.7), (-0.24, 0.7)), verde)
else:
    u.bolsillos(p, u.Pecho(p, "Cube.102"), ((0.24, 0.72), (-0.24, 0.72)), verde, ancho=0.18, alto=0.14)
p.pose()

bpy.ops.wm.save_as_mainfile(filepath=SALIDA, copy=True)
# en el kit está sentada girada unos 30°: esa es su vista de frente
fotos(p, FOTOS, PREFIJO, [("frente", "cuerpo", 31), ("tres_cuartos", "cuerpo", 66), ("perfil", "cuerpo", 121), ("cara", "cara", 31)])
