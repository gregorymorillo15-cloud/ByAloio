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
SUELO = mu.baldosa("suelo", "#E6E3DE", "#C9C5BE", 0.6, 0.6, 0.03)          # baldosa grande de las zonas abiertas
SUELO_SALA = mu.moqueta("suelo_sala", "#A3A7AE")                          # moqueta de despachos y salas
SUELO_HUMEDO = mu.baldosa("suelo_humedo", "#B9BDC3", "#8F949B", 0.3, 0.5)  # cocina y baños
SUELO_TECNICO = mu.baldosa("suelo_tecnico", "#8C9198", "#5E636A", 0.6, 0.6, 0.05)  # suelo elevado de servidores
MADERA_PUERTA = M("madera_puerta", "#8A6440", 0.5)
LIBROS = [M(f"libro{i}", h, 0.7) for i, h in enumerate(("#3B3F46", "#6B6F76", "#A7A196", "#2B2F35", "#8A7B66", "#C9C4BA"))]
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
# cada coche en el centro de su plaza (las rayas van cada 2,4 m desde x=1)
coche("coche1", 4.6, -4.3, COCHE_OSCURO)
coche("coche2", 7.0, -4.4, COCHE_BLANCO)
coche("coche3", 16.6, -4.3, M("coche_gris", "#8D939C", 0.3, 0.4))
coche("coche4", 21.4, -4.4, COCHE_OSCURO)
HORMIGON = M("hormigon", "#B4B8BE", 0.9)
for i in range(10):
    cx = 2.2 + i * 2.4
    if 10.6 < cx < 14.2:
        continue  # plaza para discapacitados y paso de peatones
    mu.caja("tope", cx - 0.6, -2.35, cx + 0.6, -2.18, 0, 0.1, HORMIGON, 0.03, EXT)
# farolas al fondo del aparcamiento
for x in (1.5, 9.5, 17.5, 25.0):
    mu.cilindro("farola_poste", x, -10.4, 0, 3.6, 0.06, OSCURO, 12, 0, EXT)
    mu.caja("farola_cabeza", x - 0.08, -10.4, x + 0.08, -9.7, 3.5, 3.62, OSCURO, 0.02, EXT)
    mu.caja("farola_luz", x - 0.06, -10.3, x + 0.06, -9.75, 3.48, 3.5, M("farola_luz", "#FFF4DD", 0.3, brillo=4), 0, EXT)
# bolardos a los lados de la entrada
for x in (10.2, 10.9, 13.1, 13.8):
    mu.cilindro("bolardo", x, -1.35, 0, 0.75, 0.09, OSCURO, 16, 0.03, EXT)
# cámaras de seguridad en las esquinas del edificio, como en la referencia
CAMARA_CUERPO = M("camara_cuerpo", "#EEF0F3", 0.4)
for x, y, dx, dy in ((0.1, 17.9, 1, -1), (33.9, 17.9, -1, -1), (0.1, 0.1, 1, -1), (25.9, 0.1, -1, -1), (33.9, 1.6, -1, -1)):
    mu.caja("camara_soporte", x - 0.05, y - 0.05, x + 0.05, y + 0.05, 1.9, 2.05, CAMARA_CUERPO, 0.01, EXT)
    cx, cy = x + dx * 0.15, y + dy * 0.15
    mu.caja("camara", cx - 0.14, cy - 0.07, cx + 0.14, cy + 0.07, 2.0, 2.12, CAMARA_CUERPO, 0.03, EXT)
    mu.cilindro("camara_lente", cx + dx * 0.15, cy + dy * 0.0, 2.03, 2.09, 0.035, OSCURO, 12, 0, EXT)

# ---------- edificio: suelo, alfombras de departamento ----------
EDI = grupo("edificio")
mu.caja("suelo_edificio", 0, 0, 34, 18, -0.06, 0.0, SUELO, 0, EDI)
salas_suelo = {  # (x0, y0, x1, y1): suelo de salas cerradas, más oscuro, como en la referencia
    # Plano de Gregory (2026-10-28): centro de control y servidores en una sola sala (sin almacén), espera de
    # clientes grande, Dirección al centro, Comercial donde estaba la cocina y la cocina al fondo a la derecha.
    "control": (0, 13, 9.5, 18), "espera": (0, 6.5, 7, 13), "clientes": (0, 0, 7, 6.5),
    "direccion": (9.5, 13, 17.5, 18), "comercial": (17.5, 13, 22, 18), "banos": (22, 13, 25, 18),
    "cocina": (26, 15, 34, 18), "finanzas": (26, 10.5, 34, 15), "legal": (26, 6, 34, 10.5),
    "estudio": (26, 1.5, 34, 6), "reuniones": (19, 0, 25, 6),
}
suelo_de = {"cocina": SUELO_HUMEDO, "banos": SUELO_HUMEDO, "control": SUELO_TECNICO}
for k, (x0, y0, x1, y1) in salas_suelo.items():
    mu.caja("suelo_" + k, x0, y0, x1, y1, 0.0, 0.01, suelo_de.get(k, SUELO_SALA), 0, EDI)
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

def hoja(vertical, x0, y0, c, lado):
    """Puerta de madera abierta del todo: queda perpendicular al muro, con la bisagra en un borde del hueco."""
    if vertical:   # muro con x fija; la hoja sale hacia x + lado
        xa, xb = sorted((x0, x0 + 0.9 * lado))
        mu.caja("puerta", xa, c - 0.49, xb, c - 0.45, 0, 1.85, MADERA_PUERTA, 0.01, PAR)
        mu.cilindro("pomo", xa + (0.8 if lado > 0 else 0.1), c - 0.43, 0.95, 0.99, 0.03, MARCO, 12, 0, PAR)
    else:          # muro con y fija; la hoja sale hacia y + lado
        ya, yb = sorted((y0, y0 + 0.9 * lado))
        mu.caja("puerta", c - 0.49, ya, c - 0.45, yb, 0, 1.85, MADERA_PUERTA, 0.01, PAR)
        mu.cilindro("pomo", c - 0.43, ya + (0.8 if lado > 0 else 0.1), 0.95, 0.99, 0.03, MARCO, 12, 0, PAR)

def muro(x0, y0, x1, y1, puertas=(), tipo="pared", **kw):
    """Pared recta con huecos de puerta de 1 m. `puertas` = centros del hueco a lo largo del muro;
    cada uno puede ir como (centro, lado) para decir hacia qué lado abre la puerta (+1 o -1)."""
    vertical = x0 == x1
    a, b = (y0, y1) if vertical else (x0, x1)
    huecos = sorted((p, 1) if isinstance(p, (int, float)) else p for p in puertas)
    pos = a
    for c, lado in huecos + [(None, 0)]:
        fin = b if c is None else c - 0.5
        if fin - pos > 0.05:
            tramo(x0, pos, x0, fin, tipo, **kw) if vertical else tramo(pos, y0, fin, y0, tipo, **kw)
        if c is not None:
            hoja(vertical, x0, y0, c, lado)
            pos = c + 0.5

G = 0.22  # muro exterior más grueso
# exterior
muro(0, 18, 34, 18, grueso=G)
muro(0, 0, 0, 18, grueso=G)
muro(34, 1.5, 34, 18, grueso=G)
muro(26, 1.5, 34, 1.5, grueso=G)
muro(26, 0, 26, 1.5, grueso=G)
muro(0, 0, 7, 0, tipo="vidrio", grueso=G)          # Clientes y entrega, con fachada de vidrio
muro(7, 0, 11.3, 0, grueso=G)
muro(12.7, 0, 19, 0, tipo="vidrio", grueso=G)      # fachada de recepción (entrada en 11.3–12.7)
muro(19, 0, 26, 0, grueso=G)
# puerta principal de vidrio
for x in (11.35, 12.05):
    mu.caja("puerta_entrada", x, -0.03, x + 0.6, 0.03, 0.0, 2.1, VIDRIO, 0, PAR)
mu.caja("felpudo", 11.2, -0.9, 12.8, -0.15, 0.0, 0.02, OSCURO, 0.01, PAR)
# columna izquierda
muro(0, 13, 9.5, 13, puertas=[(9.0, 1)])          # centro de control y servidores: puerta lejos de las pantallas
muro(0, 6.5, 7, 6.5, puertas=[(5.8, 1)])           # de Clientes y entrega a la espera de clientes
muro(7, 6.5, 7, 13, puertas=[(10.0, -1)], tipo="vidrio")   # espera de clientes, a la vista desde Construcción
muro(7, 0, 7, 6.5, puertas=[(3.6, -1)])            # Clientes y entrega, desde Recepción
# fila del fondo
muro(9.5, 13, 17.5, 13, puertas=[(15.9, 1)], tipo="vidrio")   # Dirección: frente de vidrio hacia Construcción
muro(17.5, 13, 22, 13, puertas=[(18.05, 1)], tipo="vidrio")   # Comercial y marca: también a la vista
muro(22, 13, 25, 13, puertas=[(23.5, -1)])                    # baños
muro(9.5, 13, 9.5, 18)
muro(17.5, 13, 17.5, 18)
muro(22, 13, 22, 18)
muro(25, 13, 25, 18)          # pasillo de 1 m (x 25–26) entre los baños y Finanzas, hacia la cocina
# columna derecha
muro(26, 13, 26, 15)
muro(26, 15, 26, 18, puertas=[(16.5, 1)])                     # cocina, entrando por el pasillo
muro(26, 1.5, 26, 13, puertas=[3.75, 8.25, 12.0], tipo="vidrio")   # Estudio entra por el pasillo de abajo
muro(26, 15, 34, 15)
muro(26, 10.5, 34, 10.5)
muro(26, 6, 34, 6)
# sala de reuniones (acristalada hacia la recepción); pasillo de 1 m (x 25–26) hacia Estudio y método
muro(19, 0, 19, 6, puertas=[(5.0, -1)], tipo="vidrio")
muro(19, 6, 25, 6, tipo="vidrio")
muro(25, 0, 25, 6)

# ---------- muebles ----------
MUE = grupo("muebles")
def col(m, x, y, z=0.0, giro=0.0, **k):
    """Coloca un mueble del paquete. Giro 0 = la persona mira al frente (hacia la entrada)."""
    giro += {"silla": -90, "silla_visita": -90, "portatil": -90}.get(m.name, 0)  # así vienen los moldes
    return mu.colocar(m, x, y, z, giro, coleccion=MUE, **k)

Z_JEFE = 0.95   # los escritorios de los jefes, a la altura de las mesas del kit de personajes (van sentados ahí)

def puesto(x, y, mira_norte, ancho=1.4, fondo=1.0, con_silla=True, con_monitor=False, alto=0.75):
    """Escritorio con silla y portátil. `mira_norte`: la persona mira hacia el fondo del edificio."""
    col(mesa, x, y, escala=(ancho / mesa_ancho, fondo / mesa_fondo, alto / 0.75))
    lado = -1 if mira_norte else 1  # la persona se sienta al sur si mira al norte
    if con_silla:
        col(silla, x, y + lado * (fondo / 2 + 0.4), giro=180 if mira_norte else 0)
    if con_monitor:
        monitor(x - 0.22, y - lado * 0.28, lado, alto)
        col(portatil, x + 0.3, y + lado * 0.12, alto, giro=180 if mira_norte else 0)
    else:
        col(portatil, x, y + lado * 0.12, alto, giro=180 if mira_norte else 0)

PANTALLA_TENUE = M("pantalla_tenue", "#3F6F9C", 0.3, brillo=0.9)

def monitor(x, y, lado, z=0.75):
    """Monitor sobre la mesa, con la pantalla mirando hacia `lado` (+1 al frente del edificio, -1 al fondo)."""
    mu.caja("monitor_pie", x - 0.12, y - 0.08, x + 0.12, y + 0.08, z, z + 0.02, OSCURO, 0.01, MUE)
    mu.caja("monitor_cuello", x - 0.025, y - 0.025, x + 0.025, y + 0.025, z, z + 0.24, OSCURO, 0.01, MUE)
    mu.caja("monitor_marco", x - 0.3, y - 0.022, x + 0.3, y + 0.022, z + 0.2, z + 0.56, OSCURO, 0.015, MUE)
    cara = y + lado * 0.022
    mu.caja("monitor_pantalla", x - 0.27, min(cara, cara + lado * 0.004), x + 0.27, max(cara, cara + lado * 0.004),
            z + 0.23, z + 0.53, PANTALLA_TENUE, 0, MUE)

import random
azar = random.Random(7)   # siempre los mismos libros, para que la foto no cambie cada vez
moqueta_oscura = mu.moqueta("moqueta_oscura", "#5A5F67")

def estanteria(x0, y0, x1, y1, alto, baldas=4):
    """Estantería oscura pegada a la pared, con libros en tonos sobrios. Los libros van a lo largo del lado largo."""
    mu.caja("estanteria", x0, y0, x1, y1, 0, alto, OSCURO, 0.02, MUE)
    a_lo_largo_x = (x1 - x0) >= (y1 - y0)
    largo = (x1 - x0) if a_lo_largo_x else (y1 - y0)
    fondo = (y1 - y0) if a_lo_largo_x else (x1 - x0)
    for j in range(baldas):
        z = 0.06 + j * (alto - 0.1) / baldas
        mu.caja("balda", x0, y0, x1, y1, z, z + 0.025, GRIS, 0, MUE)
        pos = 0.05
        while pos < largo - 0.1:
            ancho = azar.uniform(0.03, 0.06)
            if azar.random() < 0.12:   # huecos de vez en cuando
                pos += azar.uniform(0.08, 0.2)
                continue
            h = azar.uniform(0.16, min(0.3, (alto - 0.1) / baldas - 0.05))
            mat = azar.choice(LIBROS)
            if a_lo_largo_x:
                mu.caja("libro", x0 + pos, y0 + fondo * 0.12, x0 + pos + ancho, y1 - fondo * 0.12, z + 0.025, z + 0.025 + h, mat, 0, MUE)
            else:
                mu.caja("libro", x0 + fondo * 0.12, y0 + pos, x1 - fondo * 0.12, y0 + pos + ancho, z + 0.025, z + 0.025 + h, mat, 0, MUE)
            pos += ancho + 0.004

LAMINA = M("lamina", "#C9C4BA", 0.8)
LAMINA2 = M("lamina2", "#7E848C", 0.8)

def cuadro(x, muro_y, z0, ancho, eje="y", normal=-1):
    """Cuadro colgado en una pared con y fija, mirando hacia `normal`: marco oscuro y lámina de dos tonos."""
    grueso = G if muro_y in (0, 18) else GRUESO
    cara = muro_y + normal * grueso / 2
    alto = ancho * 0.72
    y0, y1 = sorted((cara, cara + normal * 0.03))
    mu.caja("cuadro_marco", x - ancho / 2, y0, x + ancho / 2, y1, z0, z0 + alto, OSCURO, 0.005, MUE)
    y0, y1 = sorted((cara + normal * 0.03, cara + normal * 0.035))
    mu.caja("cuadro_lamina", x - ancho / 2 + 0.04, y0, x + ancho / 2 - 0.04, y1, z0 + 0.04, z0 + alto - 0.04, LAMINA, 0, MUE)
    y0, y1 = sorted((cara + normal * 0.035, cara + normal * 0.037))
    mu.caja("cuadro_franja", x - ancho / 2 + 0.04, y0, x + ancho / 2 - 0.04, y1, z0 + 0.04, z0 + alto * 0.42, LAMINA2, 0, MUE)

xs = [v.co.x for v in mesa.data.vertices]; ys = [v.co.y for v in mesa.data.vertices]
mesa_ancho, mesa_fondo = max(xs) - min(xs), max(ys) - min(ys)

def isla(cx, cy, con_monitor=False):
    for dx in (-0.7, 0.7):
        puesto(cx + dx, cy + 0.5, mira_norte=False, con_monitor=con_monitor)   # fila de atrás: miran al frente
        puesto(cx + dx, cy - 0.5, mira_norte=True, con_monitor=con_monitor)    # fila de delante: miran al fondo

# Construcción: Kakashi + 15, cuatro islas (desarrolladores: monitor además del portátil)
for cx in (10.0, 14.5, 19.0, 23.5):
    isla(cx, 9.25, con_monitor=True)
puesto(16.75, 6.9, mira_norte=True, ancho=1.6, con_monitor=True, alto=Z_JEFE)   # Kakashi, de cara a su equipo
col(fotocopiadora, 8.0, 12.2, giro=180)
col(reloj, 22.5, 12.9 - 0.1, 1.2, giro=180)   # en la pared de los baños (Dirección y Comercial son de vidrio)
for x, y in ((25.3, 7.0), (8.0, 6.6)):
    col(planta, x, y)

# Recepción (vestíbulo de entrada): mostrador, sofá de prospectos y tótem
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
# sofá de prospectos (quien aún no contrata; lo atiende Comercial), a la derecha del mostrador,
# lejos de la puerta de Clientes y entrega
mu.caja("sofa_base", 13.9, 4.6, 16.3, 5.4, 0, 0.42, TELA, 0.12, MUE)
mu.caja("sofa_respaldo", 13.9, 5.15, 16.3, 5.45, 0.3, 0.85, TELA, 0.12, MUE)
mu.cilindro("mesita", 15.1, 3.8, 0, 0.42, 0.35, MADERA, coleccion=MUE)
col(planta2, 7.6, 1.0)
col(planta, 18.5, 0.7)
col(planta, 17.0, 5.0)

# Clientes y entrega: Shikamaru + isla, con la fachada de vidrio
puesto(1.8, 5.0, mira_norte=False, ancho=1.6, con_monitor=True, alto=Z_JEFE)
isla(4.6, 2.6)
estanteria(0.12, 0.6, 0.5, 3.6, 1.6)
col(planta, 0.6, 5.9)
col(planta2, 6.5, 0.6)

# Espera de clientes: cada proyecto abierto = un cliente esperando aquí (8 puestos)
mu.caja("alfombra_clientes", 0.5, 7.7, 4.8, 11.8, 0.01, 0.025, moqueta_oscura, 0.02, MUE)
for y0, y1, ry0, ry1 in ((7.0, 7.8, 7.0, 7.25), (11.7, 12.5, 12.25, 12.5)):   # dos sofás de tres, enfrentados
    mu.caja("sofa_clientes", 0.7, y0, 3.1, y1, 0, 0.42, TELA, 0.12, MUE)
    mu.caja("sofa_clientes_respaldo", 0.7, ry0, 3.1, ry1, 0.3, 0.85, TELA, 0.12, MUE)
for y in (9.1, 10.4):                                                           # dos sillones
    mu.caja("sillon", 3.5, y - 0.4, 4.3, y + 0.4, 0, 0.42, TELA, 0.12, MUE)
    mu.caja("sillon_respaldo", 4.05, y - 0.4, 4.3, y + 0.4, 0.3, 0.85, TELA, 0.12, MUE)
mu.caja("mesa_centro_clientes", 1.2, 9.2, 2.6, 10.3, 0, 0.4, MADERA, 0.05, MUE)
mu.caja("revistas", 1.5, 9.5, 1.9, 9.8, 0.4, 0.43, LIBROS[2], 0.01, MUE)
mu.caja("dispensador_clientes", 6.2, 12.2, 6.6, 12.6, 0, 1.0, PARED, 0.04, MUE)
mu.cilindro("garrafa_clientes", 6.4, 12.4, 1.0, 1.42, 0.14, M("garrafa", "#BFD8EA", 0.1), 16, 0.04, MUE)
col(planta, 0.5, 12.6)
col(planta2, 6.5, 7.0)

# Dirección: Ego, al centro del fondo (9,5–17,5 × 13–18)
mu.caja("alfombra_dir", 11.4, 14.0, 15.6, 17.6, 0.01, 0.025, moqueta_oscura, 0.02, MUE)
DX, DY = 13.5, 16.0                       # escritorio de Ego
col(mesa, DX, DY, escala=(2.4 / mesa_ancho, 1.1 / mesa_fondo, Z_JEFE / 0.75))
col(silla, DX, DY + 0.95, giro=0)         # Ego se sienta al fondo, mirando a la puerta
for x in (DX - 0.6, DX + 0.6):            # las visitas, delante del escritorio, mirándolo a él
    col(silla_visita, x, DY - 0.95, giro=180)

def pantalla_ancha(x, y, z=Z_JEFE):
    """Monitor ancho de escritorio gamer, con la pantalla mirando al fondo (hacia Ego)."""
    mu.caja("pantalla_ancha_pie", x - 0.16, y - 0.12, x + 0.16, y + 0.06, z, z + 0.02, OSCURO, 0.01, MUE)
    mu.caja("pantalla_ancha_cuello", x - 0.03, y - 0.1, x + 0.03, y - 0.05, z, z + 0.26, OSCURO, 0.01, MUE)
    mu.caja("pantalla_ancha_marco", x - 0.5, y - 0.07, x + 0.5, y - 0.03, z + 0.2, z + 0.58, OSCURO, 0.015, MUE)
    mu.caja("pantalla_ancha_imagen", x - 0.47, y - 0.03, x + 0.47, y - 0.026, z + 0.23, z + 0.55, PANTALLA_TENUE, 0, MUE)
for x in (DX - 0.52, DX + 0.52):
    pantalla_ancha(x, DY - 0.05)
Z = Z_JEFE
mu.caja("teclado", DX - 0.32, DY + 0.18, DX + 0.22, DY + 0.36, Z, Z + 0.025, OSCURO, 0.01, MUE)
mu.caja("raton", DX + 0.34, DY + 0.22, DX + 0.42, DY + 0.34, Z, Z + 0.03, OSCURO, 0.02, MUE)
mu.caja("alfombrilla", DX + 0.28, DY + 0.14, DX + 0.56, DY + 0.4, Z, Z + 0.005, TELA, 0.005, MUE)
# zona de estar y estantería
mu.caja("sofa_dir_base", 9.65, 14.0, 10.45, 16.4, 0, 0.42, TELA, 0.1, MUE)
mu.caja("sofa_dir_respaldo", 9.6, 14.0, 9.88, 16.4, 0.3, 0.82, TELA, 0.1, MUE)
mu.cilindro("mesita_dir", 11.0, 15.2, 0, 0.4, 0.32, MADERA, coleccion=MUE)
estanteria(15.0, 17.5, 17.3, 17.86, 1.7)
cuadro(11.6, 18, 1.0, 0.8, "y", -1)
col(planta, 17.1, 13.5)
col(planta2, 9.9, 17.5)

# Centro de control y servidores (una sola sala, 0–9,5 × 13–18): servidores contra la pared izquierda,
# muro de pantallas al fondo y consola delante; la puerta queda abajo a la derecha, lejos de las pantallas
for i in range(4):
    y = 13.6 + i * 1.05
    mu.caja("rack", 0.2, y, 1.3, y + 0.85, 0, 1.85, OSCURO, 0.03, MUE)
    for j in range(6):
        mu.caja("luz_rack", 1.3, y + 0.1, 1.32, y + 0.75, 0.25 + j * 0.25, 0.28 + j * 0.25, LED, 0, MUE)
mu.caja("bandeja_cables", 0.6, 13.5, 0.9, 17.8, 1.86, 1.9, GRIS, 0.005, MUE)
mu.caja("climatizador", 1.6, 17.4, 2.4, 17.85, 0, 1.6, PARED, 0.05, MUE)
mu.caja("soporte_pantallas", 2.6, 17.65, 9.0, 17.8, 0.6, 1.85, OSCURO, 0.02, MUE)
for i in range(3):
    for j in range(2):
        x = 2.75 + i * 2.1
        mu.caja("pantalla", x, 17.62, x + 1.95, 17.65, 0.68 + j * 0.6, 1.22 + j * 0.6, PANTALLA, 0.01, MUE)
mu.caja("consola", 3.2, 15.6, 8.4, 16.3, 0, 0.78, OSCURO, 0.05, MUE)
for x in (4.3, 5.8, 7.3):
    mu.caja("monitor", x - 0.3, 15.62, x + 0.3, 15.68, 0.82, 1.2, PANTALLA, 0.01, MUE)
    col(silla, x, 15.0, giro=180)

# Comercial y marca (17,5–22 × 13–18): Jiraiya al fondo y su equipo delante, a la vista desde Construcción
puesto(19.75, 16.4, mira_norte=False, ancho=1.8, con_monitor=True, alto=Z_JEFE)
for x in (18.6, 19.95, 21.3):
    puesto(x, 14.6, mira_norte=True, ancho=1.3)
estanteria(17.6, 17.55, 18.8, 17.88, 1.5)
col(planta, 21.6, 17.5)

# Despachos de la derecha: jefe + dos agentes
for y_top in (15.0, 10.5, 6.0):
    y = y_top - 1.7
    puesto(27.9, y, mira_norte=True, ancho=1.8, con_monitor=True)
    puesto(30.55, y, mira_norte=True)
    puesto(32.35, y, mira_norte=True)
    col(planta2, 33.5, y_top - 0.4)
    mu.caja("armario", 26.3, y_top - 0.55, 27.2, y_top - 0.15, 0, 1.4, GRIS, 0.03, MUE)
    estanteria(29.6, y_top - 0.42, 32.9, y_top - 0.08, 1.45)
    cuadro(28.3, y_top, 1.05, 0.6, "y", -1)

# Sala de reuniones
mu.caja("mesa_reuniones", 20.5, 2.3, 24.5, 3.6, 0.7, 0.76, MADERA, 0.05, MUE)
for x in (21.0, 24.0):
    mu.caja("pata_reuniones", x - 0.1, 2.8, x + 0.1, 3.1, 0, 0.7, OSCURO, 0.03, MUE)
for i in range(5):
    x = 20.9 + i * 0.8
    col(silla_visita, x, 4.05, giro=0)
    col(silla_visita, x, 1.85, giro=180)
mu.caja("pantalla_reuniones", 24.82, 1.7, 24.9, 4.3, 0.9, 2.0 - 0.05, PANTALLA, 0.01, MUE)
col(planta, 24.4, 5.5)

# Cocina (26–34 × 15–18), al fondo a la derecha; se entra por el pasillo. Salida de emergencia al exterior.
ACERO = M("acero", "#AEB3BA", 0.25, 0.9)
mu.caja("encimera", 26.9, 17.2, 30.6, 17.85, 0, 0.9, PARED, 0.03, MUE)
mu.caja("encimera_tapa", 26.85, 17.15, 30.65, 17.88, 0.9, 0.95, OSCURO, 0.02, MUE)
mu.caja("muebles_altos", 26.9, 17.5, 30.6, 17.85, 1.45, 1.85, GRIS, 0.02, MUE)
mu.caja("fregadero", 27.4, 17.3, 28.1, 17.75, 0.94, 0.955, ACERO, 0.02, MUE)
mu.cilindro("grifo", 27.75, 17.78, 0.95, 1.2, 0.02, ACERO, 12, 0, MUE)
mu.caja("cafetera", 29.25, 17.4, 29.6, 17.75, 0.95, 1.32, OSCURO, 0.03, MUE)
mu.caja("microondas", 29.8, 17.35, 30.4, 17.8, 0.95, 1.27, GRIS, 0.03, MUE)
mu.caja("microondas_puerta", 29.85, 17.33, 30.2, 17.35, 1.0, 1.22, OSCURO, 0, MUE)
mu.caja("nevera", 30.8, 17.05, 31.55, 17.85, 0, 1.8, LOZA, 0.06, MUE)
mu.cilindro("mesa_cocina", 32.0, 16.1, 0.0, 0.74, 0.55, MADERA, coleccion=MUE)
for a in (0, 120, 240):
    r = math.radians(a)
    col(silla_visita, 32.0 + math.sin(r) * 0.9, 16.1 - math.cos(r) * 0.9, giro=a + 180)
mu.caja("puerta_salida", 33.84, 16.6, 33.9, 17.75, 0, 1.85, MARCO, 0.01, MUE)
mu.caja("cartel_salida", 33.82, 16.75, 33.86, 17.6, 1.5, 1.8, SALIDA_VERDE, 0.01, MUE)

# Baños (22–25 × 13–18): tres cabinas, lavabos contra la pared izquierda
for i in range(3):
    x = 22.05 + i * 0.97
    mu.caja("cabina", x, 16.3, x + 0.06, 17.85, 0, 1.7, PARED, 0.01, MUE)
    mu.caja("inodoro", x + 0.25, 17.2, x + 0.72, 17.75, 0, 0.42, LOZA, 0.12, MUE)
    mu.caja("puerta_cabina", x + 0.08, 16.27, x + 0.92, 16.31, 0.15, 1.65, GRIS, 0.01, MUE)
mu.caja("lavabo", 22.08, 13.6, 22.6, 15.6, 0.75, 0.88, LOZA, 0.05, MUE)
mu.caja("espejo", 22.07, 13.7, 22.09, 15.5, 1.05, 1.6, M("espejo", "#DDE3EA", 0.05, 1.0), 0.005, MUE)
for y in (14.1, 15.1):
    mu.caja("pila", 22.17, y - 0.22, 22.51, y + 0.22, 0.87, 0.885, M("pila", "#D6DADF", 0.2), 0.03, MUE)

# ---------- más detalle (2026-10-28) ----------
mu.caja("alfombra_espera", 13.5, 3.0, 16.7, 5.7, 0.01, 0.025, moqueta_oscura, 0.02, MUE)
for x, y in ((11.6, 7.4), (12.2, 5.6), (20.8, 11.1), (18.2, 3.0), (2.9, 6.15), (31.4, 11.6)):
    mu.cilindro("papelera", x, y, 0, 0.36, 0.14, OSCURO, 16, 0.02, MUE)
mu.caja("dispensador", 12.8, 12.25, 13.2, 12.65, 0, 1.0, PARED, 0.04, MUE)
mu.cilindro("garrafa", 13.0, 12.45, 1.0, 1.42, 0.14, M("garrafa", "#BFD8EA", 0.1), 16, 0.04, MUE)
# cuadros en las paredes que dan a Construcción
cuadro(6.0, 13, 1.0, 0.8, "y", -1)
cuadro(24.5, 13, 1.0, 0.6, "y", -1)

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
