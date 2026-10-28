# Arma la central de ALOIO completa (edificio vacío con salas y muebles) y saca la foto fija.
# Reparto de salas: docs/especificacion/oficina-3d.md (sección 3). 1 unidad = 1 metro.
# Uso: blender -b --factory-startup --disable-autoexec --python construir.py -- <carpeta_paquete> <salida.blend> <foto.png> [muestras]
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import muebles as mu

args = sys.argv[sys.argv.index("--") + 1:]
paquete, salida, foto = args[:3]
muestras = int(args[3]) if len(args) > 3 else 96
bpy.ops.wm.read_factory_settings(use_empty=True)
esc = bpy.context.scene

def grupo(nombre):
    c = bpy.data.collections.new(nombre)
    esc.collection.children.link(c)
    return c

# ---------- paleta (provisional hasta que exista la marca, D-pendiente) ----------
M = mu.material
# Ambiente sobrio como la foto de referencia (Gregory, 2026-10-28): grises, negro, madera y vidrio.
SUELO = M("suelo", "#E6E3DE", 0.8)
SUELO_SALA = M("suelo_sala", "#A9ADB3", 0.8)
PARED = M("pared", "#F7F8FA", 0.7)
CORTE = M("corte", "#2B3242", 0.5)
VIDRIO = M("vidrio", "#CFE3F2", vidrio=True)
MARCO = M("marco", "#3A4253", 0.4, 0.6)
MADERA = M("madera", "#B98A5E", 0.55)
OSCURO = M("oscuro", "#2E3442", 0.45)
TELA = M("tela", "#2C3036", 0.9)
GRIS = M("gris", "#5C6169", 0.6)
CUERO = M("cuero_negro", "#24272C", 0.5)
PANTALLA = M("pantalla", "#2F8FE0", 0.3, brillo=2.2)
LED = M("led", "#53B6FF", 0.3, brillo=6)
SALIDA_VERDE = M("salida", "#2BBF6A", 0.4, brillo=3)
BLANCO = M("blanco", "#FFFFFF", 0.4)
ASFALTO = M("asfalto", "#5A6070", 0.9)
ACERA = M("acera", "#C9CED6", 0.85)
RAYA = M("raya", "#F4F5F7", 0.6)
AZUL_PMR = M("azul_pmr", "#2F5E9E", 0.7)
CESPED = M("cesped", "#5F8A52", 0.95)
SETO = M("seto", "#3E6440", 0.9)
MARINO = M("marino", "#1D2B44", 0.5)
COCHE_OSCURO = M("coche_oscuro", "#2A2F3A", 0.3, 0.3)
COCHE_BLANCO = M("coche_blanco", "#F2F3F5", 0.3)
LLANTA = M("llanta", "#1B1E24", 0.8)
CAJA_CARTON = M("carton", "#C99A62", 0.8)
LOZA = M("loza", "#F4F6F8", 0.3)

# ---------- muebles del paquete ----------
P = lambda n: os.path.join(paquete, n, n + ".blend")
mesa = mu.traer(P("Office"), "DESK", "mesa", alto=0.75)
for s in mesa.material_slots:  # escritorios de madera con patas oscuras, como en la referencia
    n = s.material.name.lower() if s.material else ""
    s.material = MADERA if "white" in n else OSCURO
silla = mu.traer(P("Office"), "Chair", "silla", alto=1.05)
silla_visita = mu.traer(P("Contact"), "Chair", "silla_visita", alto=0.95)

def sobrio(molde, color, metal_tambien=False):
    """Pasa a gris o negro todo lo que no sea metal (o también el metal)."""
    for s in molde.material_slots:
        n = s.material.name.lower() if s.material else ""
        if metal_tambien or "metal" not in n:
            s.material = color
sobrio(silla, CUERO)
sobrio(silla_visita, CUERO)
portatil = mu.traer(P("Office"), "Laptop", "portatil", ancho=0.34)
planta = mu.traer(P("Office"), "Flower", "planta", alto=0.85)
planta2 = mu.traer(P("Contact"), "Flower", "planta2", alto=0.7)
reloj = mu.traer(P("Office"), "Clock", "reloj", alto=0.35)
fotocopiadora = mu.traer(P("Office"), "Photo Cpy Machine", "fotocopiadora", alto=1.25)
archivador = mu.traer(P("Office"), "Binder", "archivador", alto=0.3)
sobrio(fotocopiadora, M("fotocopiadora", "#3A3E45", 0.5))
sobrio(archivador, GRIS, metal_tambien=True)
sobrio(reloj, M("reloj", "#2E3238", 0.5))

# ---------- suelo y exterior ----------
EXT = grupo("exterior")
mu.caja("terreno", -30, -30, 64, 45, -0.12, -0.06, M("terreno", "#D9DDE3", 0.95), 0, EXT)
TRONCO = M("tronco", "#7A5A3E", 0.9)
COPA = M("copa", "#46704A", 0.9)
for x, y in ((-2.5, -3.0), (-2.5, -8.0), (36.5, -3.5), (36.5, -8.5), (36.5, 6.0), (-2.5, 9.0), (-2.5, 15.0), (36.5, 14.0)):
    mu.cilindro("tronco", x, y, 0, 1.4, 0.12, TRONCO, 12, 0.02, EXT)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(x, y, 2.0), segments=24, ring_count=12)
    copa = bpy.context.active_object
    copa.data.materials.append(COPA)
    copa.scale = (1, 1, 0.9)
    for p in copa.data.polygons:
        p.use_smooth = True
    for c in copa.users_collection:
        c.objects.unlink(copa)
    EXT.objects.link(copa)
mu.caja("acera", -1.5, -1.6, 35.5, 0, -0.06, 0.0, ACERA, 0.02, EXT)
mu.caja("aparcamiento", 0, -10, 26, -1.6, -0.06, -0.03, ASFALTO, 0, EXT)
for i in range(11):
    x = 1.0 + i * 2.4
    mu.caja(f"raya{i}", x - 0.05, -6.0, x + 0.05, -1.9, -0.03, -0.025, RAYA, 0, EXT)
mu.caja("plaza_pmr", 10.6, -6.0, 13.0, -1.9, -0.03, -0.026, AZUL_PMR, 0, EXT)
for i in range(6):
    mu.caja(f"cebra{i}", 13.15, -2.2 - i * 0.65, 14.2, -2.0 - i * 0.65, -0.03, -0.025, RAYA, 0, EXT)
mu.caja("cesped_izq", -3.5, -10, -1.5, 19, -0.06, -0.02, CESPED, 0, EXT)
mu.caja("cesped_der", 35.5, -10, 37.5, 19, -0.06, -0.02, CESPED, 0, EXT)
mu.caja("seto_izq", -1.2, 0.5, -0.4, 18.5, 0, 0.7, SETO, 0.2, EXT)
mu.caja("seto_der", 34.4, 1.8, 35.2, 18.5, 0, 0.7, SETO, 0.2, EXT)
mu.caja("jardinera_frente", 14.8, -1.3, 25.8, -0.4, 0, 0.45, M("jardinera", "#8B95A6", 0.7), 0.06, EXT)
mu.caja("seto_frente", 14.9, -1.2, 25.7, -0.5, 0.45, 0.8, SETO, 0.2, EXT)
mu.caja("jardin", 26, 0, 34, 1.5, 0, 0.05, CESPED, 0.02, EXT)
for x in (27.0, 29.5, 32.5):
    mu.colocar(planta2, x, 0.75, 0.05, coleccion=EXT)
# rótulo de fachada
mu.caja("rotulo", 0.3, -1.25, 10.3, -0.95, 0, 1.25, MARINO, 0.04, EXT)
mu.texto("rotulo_aloio", "ALOIO STUDIOS", 5.3, -1.27, 0.78, 0.62, BLANCO, coleccion=EXT)
mu.texto("rotulo_by", "ByAloio", 5.3, -1.27, 0.3, 0.3, M("rotulo_gris", "#AEB4BD", 0.5), coleccion=EXT)
# caseta y portón
mu.caja("caseta", 27.6, -4.4, 29.6, -2.2, 0, 2.3, PARED, 0.05, EXT)
mu.caja("caseta_techo", 27.4, -4.6, 29.8, -2.0, 2.3, 2.45, MARINO, 0.04, EXT)
mu.caja("caseta_ventana", 27.75, -4.42, 29.45, -4.38, 1.1, 1.9, VIDRIO, 0, EXT)
for i in range(14):
    x = 30.6 + i * 0.25
    mu.caja(f"porton{i}", x, -0.08, x + 0.1, 0.08, 0, 1.6, OSCURO, 0.02, EXT)
mu.caja("porton_barra", 30.5, -0.1, 34.1, 0.1, 1.55, 1.65, OSCURO, 0.02, EXT)

def coche(nombre, x, y, cuerpo):
    mu.caja(nombre + "_bajo", x - 0.9, y - 2.1, x + 0.9, y + 2.1, 0.25, 0.85, cuerpo, 0.25, EXT)
    mu.caja(nombre + "_cabina", x - 0.78, y - 1.0, x + 0.78, y + 1.2, 0.8, 1.4, cuerpo, 0.3, EXT)
    mu.caja(nombre + "_luna", x - 0.7, y + 1.15, x + 0.7, y + 1.25, 0.88, 1.32, M("luna", "#26303F", 0.1, 0.4), 0.05, EXT)
    mu.caja(nombre + "_techo_vidrio", x - 0.72, y - 0.9, x + 0.72, y + 1.1, 1.36, 1.42, M("luna", "#26303F"), 0.1, EXT)
    for dx in (-0.85, 0.85):
        for dy in (-1.35, 1.35):
            c = mu.cilindro(nombre + "_rueda", x + dx, y + dy, -0.12, 0.12, 0.33, LLANTA, 24, 0.04, EXT)
            c.rotation_euler = (0, math.radians(90), 0)
            c.location.z = 0.33
coche("coche1", 3.4, -4.6, COCHE_OSCURO)
coche("coche2", 8.2, -4.0, COCHE_BLANCO)

# ---------- edificio: suelo, alfombras de departamento ----------
EDI = grupo("edificio")
mu.caja("suelo_edificio", 0, 0, 34, 18, -0.06, 0.0, SUELO, 0, EDI)
salas_suelo = {  # (x0, y0, x1, y1): suelo de salas cerradas, más oscuro, como en la referencia
    "direccion": (0, 12.5, 7, 18), "control": (0, 8, 7, 12.5), "clientes": (0, 2.5, 7, 8),
    "almacen": (7, 13, 12, 18), "servidores": (12, 13, 17.5, 18), "cocina": (17.5, 13, 22, 18),
    "banos": (22, 13, 26, 18), "salida": (26, 15, 34, 18), "finanzas": (26, 10.5, 34, 15),
    "legal": (26, 6, 34, 10.5), "estudio": (26, 1.5, 34, 6), "reuniones": (19, 0, 26, 6),
}
for k, (x0, y0, x1, y1) in salas_suelo.items():
    mu.caja("suelo_" + k, x0, y0, x1, y1, 0.0, 0.01, SUELO_SALA, 0, EDI)
# sin alfombras de color: el área se distingue por su sala y, en la página en vivo, por su rótulo

# ---------- paredes ----------
ALTO = 1.9      # paredes bajas de maqueta
GRUESO = 0.14
PAR = grupo("paredes")

def tramo(x0, y0, x1, y1, tipo="pared", alto=ALTO, grueso=GRUESO):
    h = grueso / 2
    if x0 == x1:
        X0, Y0, X1, Y1 = x0 - h, min(y0, y1), x0 + h, max(y0, y1)
    else:
        X0, Y0, X1, Y1 = min(x0, x1), y0 - h, max(x0, x1), y0 + h
    if tipo == "pared":
        mu.caja("pared", X0, Y0, X1, Y1, 0, alto - 0.04, PARED, 0.02, PAR)
        mu.caja("corte", X0, Y0, X1, Y1, alto - 0.04, alto, CORTE, 0.01, PAR)
    else:  # vidrio con zócalo y perfil arriba
        mu.caja("zocalo", X0, Y0, X1, Y1, 0, 0.1, MARCO, 0.01, PAR)
        if x0 == x1:
            mu.caja("vidrio", x0 - 0.02, Y0, x0 + 0.02, Y1, 0.1, alto - 0.05, VIDRIO, 0, PAR)
        else:
            mu.caja("vidrio", X0, y0 - 0.02, X1, y0 + 0.02, 0.1, alto - 0.05, VIDRIO, 0, PAR)
        mu.caja("perfil", X0, Y0, X1, Y1, alto - 0.05, alto, MARCO, 0.01, PAR)

def muro(x0, y0, x1, y1, puertas=(), tipo="pared", **kw):
    """Pared recta con huecos de puerta; `puertas` = posiciones (centro) a lo largo del muro, de 1 m."""
    vertical = x0 == x1
    a, b = (y0, y1) if vertical else (x0, x1)
    cortes = sorted(puertas)
    pos = a
    for c in cortes + [None]:
        fin = b if c is None else c - 0.5
        if fin - pos > 0.05:
            tramo(x0, pos, x0, fin, tipo, **kw) if vertical else tramo(pos, y0, fin, y0, tipo, **kw)
        if c is not None:
            pos = c + 0.5

G = 0.22  # muro exterior más grueso
# exterior
muro(0, 18, 34, 18, grueso=G)
muro(0, 0, 0, 18, grueso=G)
muro(34, 1.5, 34, 18, grueso=G)
muro(26, 1.5, 34, 1.5, grueso=G)
muro(26, 0, 26, 1.5, grueso=G)
muro(0, 0, 7, 0, tipo="vidrio", grueso=G)          # vestíbulo acristalado
muro(7, 0, 11.3, 0, grueso=G)
muro(12.7, 0, 19, 0, tipo="vidrio", grueso=G)      # fachada de recepción (entrada en 11.3–12.7)
muro(19, 0, 26, 0, grueso=G)
# puerta principal de vidrio
for x in (11.35, 12.05):
    mu.caja("puerta_entrada", x, -0.03, x + 0.6, 0.03, 0.0, 2.1, VIDRIO, 0, PAR)
mu.caja("felpudo", 11.2, -0.9, 12.8, -0.15, 0.0, 0.02, OSCURO, 0.01, PAR)
# columna izquierda
muro(0, 12.5, 7, 12.5, puertas=[5.8])
muro(0, 8, 7, 8, puertas=[5.8])
muro(0, 2.5, 7, 2.5, puertas=[5.8])
muro(7, 13, 7, 18)
muro(7, 8, 7, 12.5, tipo="vidrio")                 # sala de control acristalada
muro(7, 12.5, 7, 13)
muro(7, 2.5, 7, 8, puertas=[4.0])
# fila del fondo
muro(7, 13, 26, 13, puertas=[9.5, 14.75, 19.75, 24.0])
muro(12, 13, 12, 18)
muro(17.5, 13, 17.5, 18)
muro(22, 13, 22, 18)
# columna derecha
muro(26, 13, 26, 18)
muro(26, 1.5, 26, 13, puertas=[3.75, 8.25, 12.0], tipo="vidrio")
muro(26, 15, 34, 15, puertas=[27.0])
muro(26, 10.5, 34, 10.5)
muro(26, 6, 34, 6)
# sala de reuniones (acristalada hacia la recepción)
muro(19, 0, 19, 6, puertas=[5.0], tipo="vidrio")
muro(19, 6, 26, 6, tipo="vidrio")

# ---------- muebles ----------
MUE = grupo("muebles")
def col(m, x, y, z=0.0, giro=0.0, **k):
    """Coloca un mueble del paquete. Giro 0 = la persona mira al frente (hacia la entrada)."""
    giro += {"silla": -90, "silla_visita": -90, "portatil": -90}.get(m.name, 0)  # así vienen los moldes
    return mu.colocar(m, x, y, z, giro, coleccion=MUE, **k)

def puesto(x, y, mira_norte, ancho=1.4, fondo=1.0, con_silla=True):
    """Escritorio con silla y portátil. `mira_norte`: la persona mira hacia el fondo del edificio."""
    col(mesa, x, y, escala=(ancho / mesa_ancho, fondo / mesa_fondo, 1))
    lado = -1 if mira_norte else 1  # la persona se sienta al sur si mira al norte
    if con_silla:
        col(silla, x, y + lado * (fondo / 2 + 0.4), giro=180 if mira_norte else 0)
    col(portatil, x, y + lado * 0.12, 0.75, giro=180 if mira_norte else 0)

xs = [v.co.x for v in mesa.data.vertices]; ys = [v.co.y for v in mesa.data.vertices]
mesa_ancho, mesa_fondo = max(xs) - min(xs), max(ys) - min(ys)

def isla(cx, cy):
    for dx in (-0.7, 0.7):
        puesto(cx + dx, cy + 0.5, mira_norte=False)   # fila de atrás: miran al frente
        puesto(cx + dx, cy - 0.5, mira_norte=True)    # fila de delante: miran al fondo

# Construcción: Kakashi + 15, cuatro islas
for cx in (10.0, 14.5, 19.0, 23.5):
    isla(cx, 9.25)
col(fotocopiadora, 25.0, 12.2, giro=180)
col(reloj, 16.0, 12.9 - 0.1, 1.2, giro=180)
for x, y in ((7.8, 12.3), (25.3, 7.0), (8.0, 6.6)):
    col(planta, x, y)

# Comercial y marca: mostrador de recepción + isla
mu.caja("mostrador", 8.5, 2.2, 13.1, 2.85, 0, 1.05, PARED, 0.06, MUE)
mu.caja("mostrador_tapa", 8.45, 2.15, 13.15, 2.95, 1.05, 1.12, MADERA, 0.03, MUE)
mu.caja("mostrador_franja", 8.5, 2.17, 13.1, 2.2, 0.0, 0.12, OSCURO, 0.01, MUE)
col(silla, 10.75, 3.5, giro=0)
col(portatil, 10.75, 3.0, 1.12, giro=0)
mu.caja("pantalla_logo_pie", 10.5, 5.75, 11.0, 6.05, 0, 0.9, OSCURO, 0.03, MUE)
mu.caja("pantalla_logo_base", 10.1, 5.6, 11.4, 6.2, 0, 0.06, OSCURO, 0.03, MUE)
mu.caja("pantalla_logo", 9.6, 5.85, 11.9, 5.95, 0.9, 2.2, OSCURO, 0.03, MUE)
mu.caja("pantalla_logo_luz", 9.7, 5.83, 11.8, 5.86, 1.0, 2.1, M("pantalla_logo", "#1D2B44", 0.3, brillo=0.6), 0, MUE)
mu.texto("logo_pantalla", "ALOIO", 10.75, 5.82, 1.55, 0.42, BLANCO, coleccion=MUE)
isla(16.0, 3.5)
# zona de espera
mu.caja("sofa_base", 7.4, 3.2, 8.3, 5.6, 0, 0.42, TELA, 0.12, MUE)
mu.caja("sofa_respaldo", 7.25, 3.2, 7.55, 5.6, 0.3, 0.85, TELA, 0.12, MUE)
mu.cilindro("mesita", 9.0, 4.4, 0, 0.42, 0.35, MADERA, coleccion=MUE)
col(planta2, 7.6, 1.0)
col(planta, 18.5, 0.7)

# Clientes y entrega: Shikamaru + isla
puesto(1.8, 6.55, mira_norte=True, ancho=1.6)
isla(4.9, 4.9)
mu.caja("estanteria_clientes", 0.15, 3.0, 0.5, 5.2, 0, 1.6, OSCURO, 0.03, MUE)
for i in range(4):
    col(archivador, 0.32, 3.3 + i * 0.5, 1.6, giro=90)
col(planta, 6.4, 7.4)

# Dirección: Ego
puesto(3.5, 15.6, mira_norte=True, ancho=2.2, fondo=1.1)
for x in (2.9, 4.1):
    col(silla_visita, x, 16.75, giro=180 + 0)
mu.caja("estanteria_dir", 0.15, 13.2, 0.5, 17.6, 0, 1.7, OSCURO, 0.03, MUE)
for i in range(6):
    col(archivador, 0.32, 13.6 + i * 0.6, 1.7, giro=90)
col(planta, 6.4, 17.4)
col(planta2, 6.4, 13.2)

# Sala de control: muro de pantallas y consola
mu.caja("soporte_pantallas", 0.6, 12.2, 6.4, 12.35, 0.6, 1.85, OSCURO, 0.02, MUE)
for i in range(3):
    for j in range(2):
        x = 0.75 + i * 1.9
        mu.caja("pantalla", x, 12.17, x + 1.8, 12.2, 0.68 + j * 0.6, 1.22 + j * 0.6, PANTALLA, 0.01, MUE)
mu.caja("consola", 0.9, 9.8, 6.1, 10.5, 0, 0.78, OSCURO, 0.05, MUE)
for x in (2.0, 3.5, 5.0):
    mu.caja("monitor", x - 0.3, 10.2, x + 0.3, 10.26, 0.82, 1.2, PANTALLA, 0.01, MUE)
    col(silla, x, 9.2, giro=180)

# Despachos de la derecha: jefe + dos agentes
for y_top in (15.0, 10.5, 6.0):
    y = y_top - 1.7
    puesto(27.9, y, mira_norte=True, ancho=1.8)
    puesto(30.55, y, mira_norte=True)
    puesto(32.35, y, mira_norte=True)
    col(planta2, 33.5, y_top - 0.4)
    mu.caja("armario", 26.3, y_top - 0.55, 27.2, y_top - 0.15, 0, 1.4, MADERA, 0.03, MUE)

# Sala de reuniones
mu.caja("mesa_reuniones", 20.5, 2.3, 24.5, 3.6, 0.7, 0.76, MADERA, 0.05, MUE)
for x in (21.0, 24.0):
    mu.caja("pata_reuniones", x - 0.1, 2.8, x + 0.1, 3.1, 0, 0.7, OSCURO, 0.03, MUE)
for i in range(5):
    x = 20.9 + i * 0.8
    col(silla_visita, x, 4.05, giro=0)
    col(silla_visita, x, 1.85, giro=180)
mu.caja("pantalla_reuniones", 25.8, 1.7, 25.88, 4.3, 0.9, 2.0 - 0.05, PANTALLA, 0.01, MUE)
col(planta, 19.5, 5.4)

# Servidores
for i in range(4):
    x = 12.6 + i * 1.2
    mu.caja("rack", x, 15.8, x + 0.8, 16.9, 0, 1.85, OSCURO, 0.03, MUE)
    for j in range(6):
        mu.caja("luz_rack", x + 0.1, 15.78, x + 0.7, 15.8, 0.25 + j * 0.25, 0.28 + j * 0.25, LED, 0, MUE)
mu.caja("climatizador", 12.3, 17.4, 13.3, 17.85, 0, 1.6, PARED, 0.05, MUE)

# Almacén
for x0 in (7.4, 9.9):
    mu.caja("estante", x0, 16.9, x0 + 2.0, 17.6, 0, 1.75, OSCURO, 0.02, MUE)
    for j in range(3):
        mu.caja("balda", x0, 16.9, x0 + 2.0, 17.6, 0.35 + j * 0.55, 0.38 + j * 0.55, MADERA, 0.01, MUE)
        for k in range(3):
            mu.caja("carton", x0 + 0.1 + k * 0.65, 17.0, x0 + 0.6 + k * 0.65, 17.5, 0.38 + j * 0.55, 0.75 + j * 0.55, CAJA_CARTON, 0.02, MUE)

# Cocina
mu.caja("encimera", 17.8, 17.2, 21.7, 17.85, 0, 0.9, PARED, 0.03, MUE)
mu.caja("encimera_tapa", 17.75, 17.15, 21.75, 17.88, 0.9, 0.95, OSCURO, 0.02, MUE)
mu.caja("nevera", 21.0, 15.9, 21.75, 16.7, 0, 1.8, LOZA, 0.06, MUE)
mu.cilindro("mesa_cocina", 19.5, 15.2, 0.0, 0.74, 0.65, MADERA, coleccion=MUE)
for a in (0, 120, 240):
    r = math.radians(a)
    col(silla_visita, 19.5 + math.sin(r) * 1.0, 15.2 - math.cos(r) * 1.0, giro=a + 180)

# Baños
for i in range(3):
    x = 22.3 + i * 1.2
    mu.caja("cabina", x, 16.3, x + 0.06, 17.85, 0, 1.7, PARED, 0.01, MUE)
    mu.caja("inodoro", x + 0.35, 17.2, x + 0.85, 17.75, 0, 0.42, LOZA, 0.12, MUE)
mu.caja("lavabo", 23.0, 13.3, 25.2, 13.8, 0.75, 0.88, LOZA, 0.05, MUE)

# Salida de emergencia
mu.caja("cartel_salida", 30.3, 17.82, 31.3, 17.86, 1.5, 1.8, SALIDA_VERDE, 0.01, MUE)
mu.caja("puerta_salida", 30.2, 17.84, 31.4, 17.9, 0, 1.85, MARCO, 0.01, MUE)
col(planta, 33.4, 17.3)
col(planta2, 26.6, 17.3)

# Vestíbulo
col(planta, 0.7, 0.8)
col(planta2, 6.3, 0.8)
mu.caja("banco", 2.2, 0.6, 4.8, 1.1, 0, 0.45, TELA, 0.1, MUE)

# ---------- luz, cámara y render ----------
mundo = bpy.data.worlds.new("cielo")
esc.world = mundo
mundo.use_nodes = True
fondo = mundo.node_tree.nodes["Background"]
fondo.inputs[0].default_value = mu.lineal("#E9ECF1")
fondo.inputs[1].default_value = 0.9

sol = bpy.data.objects.new("sol", bpy.data.lights.new("sol", "SUN"))
sol.data.energy = 4.0
sol.data.angle = math.radians(8)
sol.rotation_euler = (math.radians(38), math.radians(-10), math.radians(-35))
esc.collection.objects.link(sol)

objetivo = bpy.data.objects.new("objetivo", None)
objetivo.location = (17.0, 5.2, 0)
esc.collection.objects.link(objetivo)
cam = bpy.data.objects.new("camara", bpy.data.cameras.new("camara"))
esc.collection.objects.link(cam)
cam.data.type = "ORTHO"
cam.data.ortho_scale = 41
cam.location = (17.0 - 6, 5.2 - 30, 44)
t = cam.constraints.new("TRACK_TO")
t.target = objetivo
t.track_axis = "TRACK_NEGATIVE_Z"
t.up_axis = "UP_Y"
esc.camera = cam

esc.render.engine = "CYCLES"
esc.cycles.device = "CPU"
esc.cycles.samples = muestras
esc.cycles.use_denoising = True
esc.cycles.max_bounces = 6
esc.view_settings.view_transform = "AgX"
try:
    esc.view_settings.look = "AgX - Medium High Contrast"
except TypeError:
    pass
esc.render.resolution_x, esc.render.resolution_y = 2400, 1600
esc.render.filepath = foto

# guardar los moldes en el archivo para poder rehacer sin el paquete
moldes = bpy.data.collections.new("moldes")
for m in (mesa, silla, silla_visita, portatil, planta, planta2, reloj, fotocopiadora, archivador):
    moldes.objects.link(m)
bpy.ops.wm.save_as_mainfile(filepath=salida)
bpy.ops.render.render(write_still=True)
