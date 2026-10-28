# Peinados para los agentes, en coordenadas de la cabeza (iguales en los cuatro cuerpos del kit):
# X al frente, Y a su izquierda, Z arriba; ojos a z=3.29, cejas 3.61, coronilla 4.12, centro del cráneo ≈ (0.02, 0, 3.25).
import math
from mathutils import Vector, Matrix
from comun import cono, apuntar

CENTRO = Vector((0.02, 0.0, 3.25))


def direccion(az, el):
    a, e = math.radians(az), math.radians(el)
    return Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))


def gorro(p, nombre, mat, frente_libre=True, alejar=0.12):
    """Base de pelo pegada al cráneo, de la línea del pelo hacia atrás; con frente_libre la frente queda más despejada."""
    corte = 3.74 if frente_libre else 3.66
    return p.capa_de_cabeza(nombre + " Pelo Base", lambda c: c.z > corte or (c.x < 0.3 and c.z > 2.9 and abs(c.y) < 0.95),
                            mat, alejar=alejar, suavizar=4)


def puntas(p, nombre, mat, filas, subir=0.35, aplastar=0.7, punta=0.03, tapar_cara=110):
    """Pelo en puntas. filas = [(elevación, largo, radio, cuántas)]; las bajas no tapan la cara."""
    i = 0
    for el, largo, radio, n in filas:
        for k in range(n):
            az = 30 + 300 * k / max(n - 1, 1) if el < 70 else 360 * k / n
            if el <= 18 and abs((az + 180) % 360 - 180) < tapar_cara:
                continue
            d = direccion(az, el)
            p.en_cabeza(cono(f"{nombre} Punta {i:02d}", largo, radio, punta, mat, aplastar=aplastar),
                        Matrix.Translation(CENTRO + d * 0.84) @ apuntar(d + Vector((0, 0, subir))))
            i += 1


def flequillo(p, nombre, mat, mechones, z=4.08, radio=0.3, aplastar=0.35, punta=0.025, adelante=0.18):
    """mechones = [(y, largo, inclinación lateral)] que caen sobre la frente."""
    for i, (y, largo, incl) in enumerate(mechones):
        base = Vector((p.superficie_x(y, 3.95) + 0.14, y, z))
        p.en_cabeza(cono(f"{nombre} Flequillo {i}", largo, radio, punta, mat, aplastar=aplastar),
                    Matrix.Translation(base) @ apuntar(Vector((adelante, incl, -1))))


def lados(p, nombre, mat, largo, radio=0.2, xs=(0.5, 0.33, 0.16, 0.0, -0.16, -0.33, -0.5), abrir=0.12, punta=0.03):
    """Mechones a los lados de la cabeza, sobre las orejas, que caen hasta `largo`."""
    for lado in (1, -1):
        for i, x in enumerate(xs):
            base = Vector((x, 0.84 * lado, 3.8))
            p.en_cabeza(cono(f"{nombre} Lado {lado} {i}", largo, radio, punta, mat, aplastar=1.0),
                        Matrix.Translation(base) @ apuntar(Vector((0.05, abrir * lado, -1))))


def melena(p, nombre, mat, largo, radio=0.5, aplastar=0.55, atras=0.25, punta=0.06, desde=95):
    """Pelo largo y liso que cae por la espalda (desde las sienes hacia atrás)."""
    i = 0
    for el, f in ((55, 0.85), (35, 0.95), (15, 1.0), (-5, 1.0)):
        for az in range(desde, 361 - desde + 1, 20):
            d = direccion(az, el)
            eje = Vector((-atras, d.y * 0.25, -1))
            p.en_cabeza(cono(f"{nombre} Melena {i:02d}", largo * f, radio, punta, mat, aplastar=aplastar),
                        Matrix.Translation(CENTRO + d * 0.82) @ apuntar(eje))
            i += 1


def cortinas(p, nombre, mat, largo, radio=0.24, x=0.42, y=0.74, z=3.75, punta=0.04):
    """Dos mechones largos que enmarcan la cara por delante de los hombros."""
    for lado in (1, -1):
        base = Vector((x, y * lado, z))
        p.en_cabeza(cono(f"{nombre} Cortina {lado}", largo, radio, punta, mat, aplastar=0.5),
                    Matrix.Translation(base) @ apuntar(Vector((0.12, 0.1 * lado, -1))))
