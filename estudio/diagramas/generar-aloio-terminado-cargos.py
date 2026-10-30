#!/usr/bin/env python3
"""Genera la página de diagramas de ALOIO (sistema terminado) siguiendo Diagram Design."""
import html

PAPER = "#f5f5f5"; INK = "#2d3142"; MUTED = "#4f5d75"; SOFT = "#5a6580"
ACCENT = "#bf4520"; ACCENT_TINT = "rgba(191,69,32,0.08)"; LINK = "#2e5aa8"
SANS = "'Geist', system-ui, sans-serif"; MONO = "'Geist Mono', ui-monospace, Menlo, monospace"
SERIF = "'Instrument Serif', 'Times New Roman', serif"

def e(s):
    return html.escape(s, quote=True)

def defs():
    return f'''<defs>
  <marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>
  <marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACCENT}"/></marker>
  <marker id="arrow-link" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{LINK}"/></marker>
  <marker id="arrow-both" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto-start-reverse"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>
</defs>'''

def svg_open(slug, w, h, title, desc):
    return (f'<svg viewBox="0 0 {w} {h}" style="min-width:{w}px" role="img" '
            f'aria-labelledby="{slug}-title {slug}-desc" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{slug}-title">{e(title)}</title><desc id="{slug}-desc">{e(desc)}</desc>'
            + defs() + f'<rect width="100%" height="100%" fill="{PAPER}"/>')

def zone(x, y, w, h, label):
    lw = len(label) * 5 + 16
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="rgba(45,49,66,0.02)" '
            f'stroke="rgba(45,49,66,0.10)" stroke-width="0.8"/>'
            f'<rect x="{x+12}" y="{y+4}" width="{lw}" height="12" rx="2" fill="{PAPER}"/>'
            f'<text x="{x+12+lw/2}" y="{y+13}" fill="{SOFT}" font-size="7" font-family="{MONO}" '
            f'text-anchor="middle" letter-spacing="0.14em">{e(label.upper())}</text>')

STYLES = {
    "focal":    (ACCENT_TINT, ACCENT, ACCENT),
    "backend":  ("#ffffff", INK, INK),
    "store":    ("rgba(45,49,66,0.05)", INK, INK),
    "external": ("rgba(46,90,168,0.06)", LINK, LINK),
    "input":    ("rgba(45,49,66,0.10)", INK, INK),
}

def node(x, y, w, h, name, sub=None, kind="backend", tag=None, sub2=None, dashed=False):
    fill, stroke, tagc = STYLES[kind]
    cx = x + w / 2
    dash = ' stroke-dasharray="4,3"' if dashed else ''
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{PAPER}"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1"{dash}/>']
    top = y
    if tag:
        tw = len(tag) * 5 + 12
        out.append(f'<rect x="{x+8}" y="{y+6}" width="{tw}" height="12" rx="2" fill="transparent" stroke="{tagc}" stroke-opacity="0.4" stroke-width="0.8"/>')
        out.append(f'<text x="{x+8+tw/2}" y="{y+15}" fill="{tagc}" fill-opacity="0.85" font-size="7" font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">{e(tag.upper())}</text>')
    lines = 1 + (1 if sub else 0) + (1 if sub2 else 0)
    cy = y + h / 2 + (6 if tag else 0)
    first = cy - (lines - 1) * 8 + 4
    out.append(f'<text x="{cx}" y="{first}" fill="{ACCENT if kind=="focal" else INK}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{e(name)}</text>')
    if sub:
        out.append(f'<text x="{cx}" y="{first+16}" fill="{MUTED}" font-size="9" font-family="{MONO}" text-anchor="middle">{e(sub)}</text>')
    if sub2:
        out.append(f'<text x="{cx}" y="{first+29}" fill="{MUTED}" font-size="9" font-family="{MONO}" text-anchor="middle">{e(sub2)}</text>')
    return "".join(out)

def path(d, color="muted", dashed=False, marker=True, both=False):
    stroke = {"muted": MUTED, "accent": ACCENT, "link": LINK}[color]
    mk = ""
    if both:
        mk = ' marker-start="url(#arrow-both)" marker-end="url(#arrow-both)"'
    elif marker:
        mk = {"muted": ' marker-end="url(#arrow)"', "accent": ' marker-end="url(#arrow-accent)"', "link": ' marker-end="url(#arrow-link)"'}[color]
    dash = ' stroke-dasharray="5,4"' if dashed else ''
    sw = "1.6" if color == "accent" else "1.2"
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}"{dash}{mk}/>'

def label(cx, cy, text):
    """Etiqueta con máscara centrada en (cx, cy) = centro de la máscara."""
    w = len(text) * 5 + 10
    return (f'<rect x="{cx-w/2}" y="{cy-6}" width="{w}" height="12" rx="2" fill="{PAPER}"/>'
            f'<text x="{cx}" y="{cy+3}" fill="{SOFT}" font-size="8" font-family="{MONO}" text-anchor="middle" letter-spacing="0.06em">{e(text.upper())}</text>')

def legend(y, w, items):
    out = [f'<line x1="30" y1="{y-8}" x2="{w-30}" y2="{y-8}" stroke="rgba(45,49,66,0.10)" stroke-width="0.8"/>',
           f'<text x="30" y="{y+12}" fill="{MUTED}" font-size="8" font-family="{MONO}" letter-spacing="0.14em">CLAVE</text>']
    x = 100
    for kind, text in items:
        if kind in STYLES:
            fill, stroke, _ = STYLES[kind]
            out.append(f'<rect x="{x}" y="{y+2}" width="18" height="12" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        elif kind == "zone":
            out.append(f'<rect x="{x}" y="{y+2}" width="18" height="12" rx="3" fill="rgba(45,49,66,0.02)" stroke="rgba(45,49,66,0.25)" stroke-width="0.8"/>')
        elif kind == "dashed":
            out.append(f'<line x1="{x}" y1="{y+8}" x2="{x+18}" y2="{y+8}" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="5,4"/>')
        elif kind == "accentline":
            out.append(f'<line x1="{x}" y1="{y+8}" x2="{x+18}" y2="{y+8}" stroke="{ACCENT}" stroke-width="1.6"/>')
        out.append(f'<text x="{x+26}" y="{y+12}" fill="{MUTED}" font-size="9" font-family="{SANS}">{e(text)}</text>')
        x += 26 + len(text) * 5.6 + 28
    return "".join(out)

# ───────────────────────── Diagrama 1: la empresa terminada ─────────────────────────
def d1():
    W, H = 1000, 560
    s = [svg_open("sistema", W, H, "La empresa terminada, de un vistazo",
                  "Arquitectura de ALOIO terminada: los clientes llegan a Recepción, el agente central coordina a los agentes en el servidor, el equipo de Claude Code construye desde la PC de Gregory y todo se apoya en el cerebro y los repositorios de GitHub.")]
    # zonas
    s.append(zone(240, 60, 440, 252, "La central · servidor"))
    s.append(zone(700, 60, 270, 252, "GitHub"))
    s.append(zone(350, 380, 240, 112, "PC de Gregory"))
    # flechas (antes que las cajas)
    s.append(path("M190,130 H300", "link"))                                    # clientes -> hinata
    s.append(label(245, 116, "Mensajes"))
    s.append(path("M380,160 V242 Q380,250 388,250 H472 a 8,8 0 0,1 16,0 H500"))  # hinata -> agentes
    s.append(label(426, 205, "Calificados"))
    s.append(path("M110,400 V348 Q110,340 118,340 H472 Q480,340 480,332 V138 Q480,130 488,130 H500", both=True))  # gregory <-> ego
    s.append(label(220, 326, "Telegram"))
    s.append(path("M580,160 V220"))                                           # ego -> agentes
    s.append(label(616, 190, "Encargos"))
    s.append(path("M660,124 H720", "accent"))                                  # ego -> cerebro
    s.append(label(690, 108, "Lee"))
    s.append(path("M660,144 H682 Q690,144 690,152 V242 Q690,250 698,250 H720"))  # ego -> repos
    s.append(path("M500,404 V338 Q500,330 508,330 H852 Q860,330 860,322 V280"))  # pc -> repos
    s.append(label(780, 316, "Sube código"))
    s.append(path("M620,280 V322 a 8,8 0 0,0 0,16 V352 Q620,360 628,360 H752 Q760,360 760,368 V400", "link", dashed=True))  # agentes -> ia
    s.append(label(690, 346, "IA por API"))
    # cajas
    s.append(node(30, 100, 160, 60, "Clientes y prospectos", "web · WhatsApp · Instagram", "external"))
    s.append(node(30, 400, 160, 60, "Gregory", "Telegram · oficina 3D", "input"))
    s.append(node(300, 100, 160, 60, "Recepción", "atiende 24/7", "backend", tag="agente"))
    s.append(node(500, 100, 160, 60, "Agente central", "vigía · bandeja · encargos", "focal", tag="central"))
    s.append(node(500, 220, 160, 60, "Jefes y agentes", "8 departamentos", "backend"))
    s.append(node(720, 100, 220, 60, "Cerebro y biblioteca", "reglas · decisiones · skills", "store", tag="ByAloio"))
    s.append(node(720, 220, 220, 60, "Repositorios", "productos y clientes", "store"))
    s.append(node(370, 404, 200, 64, "Equipo de construcción", "jefe y 15 agentes", "backend", sub2="Claude Code en VS Code"))
    s.append(node(720, 400, 220, 60, "Claude, de Anthropic", "tope 50 USD/mes", "external"))
    s.append(legend(516, W, [("focal", "Centro del sistema"), ("store", "Guarda información"),
                             ("external", "Servicio de afuera"), ("zone", "Dónde vive"), ("dashed", "Llamada a la IA")]))
    s.append("</svg>")
    return "".join(s)

# ───────────────────────── Diagrama 2: organigrama ─────────────────────────
def d2():
    W, H = 1080, 420
    s = [svg_open("organigrama", W, H, "Organigrama de ALOIO",
                  "Organigrama de ALOIO: el agente central coordina tres direcciones y ocho departamentos, cada uno con su jefe y su número de agentes.")]
    xs = [16 + i * 132 for i in range(8)]
    cs = [x + 62 for x in xs]
    groups = [((cs[0] + cs[1]) / 2, "Dirección de Negocios", "Comercial · Clientes"),
              ((cs[2] + cs[3]) / 2, "Dirección de Desarrollo", "Construcción · Desmonte"),
              ((cs[4] + cs[7]) / 2, "Dirección de Control y Operaciones", "Finanzas · Legal · Seguridad · Estudio")]
    ego_cx = 540
    # conectores
    s.append(path(f"M{ego_cx},96 V124", marker=False))
    s.append(path(f"M{groups[0][0]},124 H{groups[2][0]}", marker=False))
    for gcx, _, _ in groups:
        s.append(path(f"M{gcx},124 V150"))
    spans = [(0, 1), (2, 3), (4, 7)]
    for (gcx, _, _), (a, b) in zip(groups, spans):
        s.append(path(f"M{gcx},202 V236", marker=False))
        s.append(path(f"M{cs[a]},236 H{cs[b]}", marker=False))
        for i in range(a, b + 1):
            s.append(path(f"M{cs[i]},236 V260"))
    # cajas
    s.append(node(ego_cx - 90, 36, 180, 60, "Agente central", "representa a los socios", "focal", tag="central"))
    for gcx, name, sub in groups:
        w = max(200, round((len(name) * 7.4 + 40) / 4) * 4)
        s.append(node(gcx - w / 2, 150, w, 52, name, sub, "store"))
    depts = [("Comercial", "Jiraiya", "4"), ("Clientes", "Shikamaru", "4"),
             ("Construcción", "Kakashi", "15"), ("Desmonte", "Ging", "2"),
             ("Finanzas", "Nanami", "2"), ("Legal", "Kurapika", "2"),
             ("Seguridad", "Gojo", "2"), ("Estudio", "Netero", "2")]
    for x, (dep, jefe, n) in zip(xs, depts):
        s.append(node(x, 260, 124, 72, dep, "jefe del área", "backend", sub2=f"+{n} agentes"))
    # nota bajo el organigrama
    s.append(f'<text x="{W/2}" y="372" fill="{MUTED}" font-size="14" font-style="italic" font-family="{SERIF}" text-anchor="middle">'
             f'Los jefes de Seguridad y de Legal pueden frenar el trabajo de cualquier área; solo Gregory lo destraba.</text>')
    s.append(legend(400, W, [("focal", "Agente central"), ("store", "Dirección"), ("backend", "Jefe de departamento")]))
    s.append("</svg>")
    return "".join(s)

# ───────────────────────── Diagrama 3: camino del cliente ─────────────────────────
def d3():
    W, H = 1280, 480
    s = [svg_open("cliente", W, H, "El camino de un cliente por ALOIO",
                  "Recorrido de un cliente en seis etapas, del comentario en Instagram al informe mensual, separando lo que el cliente ve de lo que hacen los agentes por dentro.")]
    stages = ["Descubre", "Pregunta", "Diagnóstico", "Propuesta", "Construcción", "Cada mes"]
    ids = ["descubre", "pregunta", "diagnostico", "propuesta", "construccion", "cada-mes"]
    colx = [96 + i * 192 for i in range(6)]
    for x, st, sid in zip(colx, stages, ids):
        s.append(f'<rect x="{x}" y="24" width="176" height="48" fill="none" data-stage="{sid}"/>')
        s.append(f'<text x="{x+88}" y="54" fill="{INK}" font-size="13" font-weight="600" font-family="{SANS}" text-anchor="middle">{e(st)}</text>')
    layers = [
        ("customer", "Cliente", 96, 64, "#ffffff", INK, [
            ("Comenta en Instagram", "con una palabra corta"), ("Escribe al chat", "web o WhatsApp"),
            ("Paga 50 USD", "y se reúne con Gregory"), ("Elige una opción", "se ajusta a su presupuesto"),
            ("Recibe avances", "con fecha de compromiso"), ("Usa su solución", "y lee su informe")]),
        ("frontstage", "Lo que ve", 176, 64, "#ffffff", INK, [
            ("Recibe la guía", "la escribe Contenido"), ("Recepción responde", "24/7 · filtro de 4 preguntas"),
            ("Entrevista", "Diagnóstico la prepara"), ("Propuesta con opciones", "Propuestas · cronograma"),
            ("Avisos de avance", "Seguimiento de entrega"), ("Informe mensual", "lo arma Seguimiento")]),
        ("backstage", "Por dentro", 264, 64, "rgba(45,49,66,0.05)", INK, [
            ("Ficha de contacto", "registro único · Ventas"), ("Pasa a Ventas", "solo los calificados"),
            ("Informe en 48 horas", "lo revisa el jefe del área"), ("Gregory pone precios", "nivel 1 · por Telegram"),
            ("Construcción", "Seguridad audita"), ("Arreglos o cambios", "Seguimiento clasifica")]),
        ("support", "Apoyo", 344, 48, "rgba(45,49,66,0.05)", INK, [
            ("Mercado mide la guía", None), ("El agente central vigila", None), ("Contador registra el pago", None),
            ("Legal: el contrato", None), ("Repositorio del cliente", None), ("Finanzas mide el costo", None)]),
    ]
    for lid, lname, y, h, fill, stroke, cells in layers:
        s.append(f'<text x="88" y="{y+h/2+3}" fill="{MUTED}" font-size="8" font-family="{MONO}" text-anchor="end" letter-spacing="0.12em">{e(lname.upper())}</text>')
        s.append(f'<g data-layer="{lid}">')
        for x, sid, (a, b) in zip(colx, ids, cells):
            focal = (a == "Gregory pone precios")
            f = "rgba(191,69,32,0.12)" if focal else fill
            st = ACCENT if focal else stroke
            extra = ' data-focal="true"' if focal else ''
            s.append(f'<rect x="{x}" y="{y}" width="176" height="{h}" rx="4" fill="{f}" stroke="{st}" stroke-width="1" data-stage="{sid}" data-name="{e(a)}"{extra}/>')
            if b:
                s.append(f'<text x="{x+88}" y="{y+h/2-3}" fill="{ACCENT if focal else INK}" font-size="12" font-weight="{600 if focal else 500}" font-family="{SANS}" text-anchor="middle">{e(a)}</text>')
                s.append(f'<text x="{x+88}" y="{y+h/2+13}" fill="{MUTED}" font-size="8" font-family="{MONO}" text-anchor="middle">{e(b)}</text>')
            else:
                s.append(f'<text x="{x+88}" y="{y+h/2+4}" fill="{INK}" font-size="11" font-family="{SANS}" text-anchor="middle">{e(a)}</text>')
        s.append('</g>')
    s.append(f'<line x1="96" y1="168" x2="1248" y2="168" stroke="rgba(45,49,66,0.12)" stroke-width="1" data-role="interaction"/>')
    s.append(f'<line x1="96" y1="252" x2="1248" y2="252" stroke="rgba(45,49,66,0.55)" stroke-width="2" data-role="visibility"/>')
    s.append(f'<line x1="96" y1="336" x2="1248" y2="336" stroke="rgba(45,49,66,0.12)" stroke-width="1" data-role="internal-interaction"/>')
    y = 424
    s.append(f'<line x1="30" y1="{y-8}" x2="1250" y2="{y-8}" stroke="rgba(45,49,66,0.10)" stroke-width="0.8"/>')
    s.append(f'<text x="30" y="{y+12}" fill="{MUTED}" font-size="8" font-family="{MONO}" letter-spacing="0.14em">CLAVE</text>')
    s.append(f'<line x1="100" y1="{y+8}" x2="124" y2="{y+8}" stroke="rgba(45,49,66,0.55)" stroke-width="2"/>')
    s.append(f'<text x="132" y="{y+12}" fill="{MUTED}" font-size="9" font-family="{SANS}">Línea de visibilidad: arriba lo que ve el cliente, abajo lo que no ve</text>')
    s.append(f'<rect x="520" y="{y+2}" width="18" height="12" rx="3" fill="rgba(45,49,66,0.05)" stroke="{INK}" stroke-width="1"/>')
    s.append(f'<text x="546" y="{y+12}" fill="{MUTED}" font-size="9" font-family="{SANS}">Trabajo de los agentes</text>')
    s.append(f'<rect x="700" y="{y+2}" width="18" height="12" rx="3" fill="rgba(191,69,32,0.12)" stroke="{ACCENT}" stroke-width="1"/>')
    s.append(f'<text x="726" y="{y+12}" fill="{MUTED}" font-size="9" font-family="{SANS}">Donde decide Gregory</text>')
    s.append("</svg>")
    return "".join(s)

# ───────────────────────── Diagrama 4: aprobaciones ─────────────────────────
def diamond(cx, cy, text, hw=80, hh=40, text2=None):
    pts = f"{cx-hw},{cy} {cx},{cy-hh} {cx+hw},{cy} {cx},{cy+hh}"
    out = f'<polygon points="{pts}" fill="{PAPER}"/><polygon points="{pts}" fill="#ffffff" stroke="{INK}" stroke-width="1"/>'
    if text2:
        out += f'<text x="{cx}" y="{cy-3}" fill="{INK}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{e(text)}</text>'
        out += f'<text x="{cx}" y="{cy+12}" fill="{INK}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{e(text2)}</text>'
    else:
        out += f'<text x="{cx}" y="{cy+4}" fill="{INK}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{e(text)}</text>'
    return out

def oval(x, y, w, h, text, sub=None):
    cx = x + w / 2
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{PAPER}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="rgba(45,49,66,0.10)" stroke="{INK}" stroke-width="1"/>'
    if sub:
        out += f'<text x="{cx}" y="{y+h/2-2}" fill="{INK}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{e(text)}</text>'
        out += f'<text x="{cx}" y="{y+h/2+12}" fill="{MUTED}" font-size="9" font-family="{MONO}" text-anchor="middle">{e(sub)}</text>'
    else:
        out += f'<text x="{cx}" y="{y+h/2+4}" fill="{INK}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{e(text)}</text>'
    return out

def d4():
    W, H = 1000, 740
    s = [svg_open("aprobaciones", W, H, "Cómo se aprueba el trabajo en ALOIO",
                  "Diagrama de flujo de las aprobaciones: el nivel 3 lo hace el agente solo, los niveles 1 y 2 pasan por el jefe, que devuelve lo que está mal; el nivel 2 llega a Gregory en el lote de las 6:30 y el nivel 1 por Telegram al momento.")]
    # flechas
    s.append(path("M500,74 V100"))
    s.append(path("M420,140 H320"))
    s.append(label(370, 126, "Nivel 3"))
    s.append(path("M500,180 V220"))
    s.append(label(548, 200, "Nivel 1 y 2"))
    s.append(path("M500,272 V310"))
    s.append(path("M420,350 H348 Q340,350 340,342 V254 Q340,246 348,246 H400", dashed=True))
    s.append(label(296, 300, "Lo devuelve"))
    s.append(path("M500,390 V430"))
    s.append(label(520, 410, "Sí"))
    s.append(path("M580,470 H660", "accent"))
    s.append(label(620, 456, "Sí"))
    s.append(path("M500,510 V550"))
    s.append(label(520, 530, "No"))
    s.append(path("M770,496 V620", "accent"))
    s.append(path("M600,576 H632 Q640,576 640,584 V634 Q640,642 648,642 H660"))
    # cajas
    s.append(oval(400, 30, 200, 44, "Un agente termina un trabajo"))
    s.append(diamond(500, 140, "¿Qué nivel?"))
    s.append(oval(120, 118, 200, 44, "Lo hace solo", "leer, investigar, borradores"))
    s.append(node(400, 220, 200, 52, "El jefe lo revisa", "desde cero, con su lista", "backend"))
    s.append(diamond(500, 350, "¿Está bien?"))
    s.append(diamond(500, 470, "¿Es nivel 1?"))
    s.append(node(660, 444, 220, 52, "Telegram al momento", "dinero · clientes · contratos", "focal"))
    s.append(node(400, 550, 200, 52, "Lote de las 6:30 a. m.", "lo normal, una vez al día", "backend"))
    s.append(oval(660, 620, 220, 44, "Gregory aprueba", "queda sellado y registrado"))
    s.append(f'<text x="160" y="400" fill="{MUTED}" font-size="14" font-style="italic" font-family="{SERIF}">A la segunda devolución,</text>')
    s.append(f'<text x="160" y="418" fill="{MUTED}" font-size="14" font-style="italic" font-family="{SERIF}">el jefe se lo sube a Gregory.</text>')
    s.append(legend(700, W, [("input", "Inicio o fin"), ("backend", "Paso"), ("focal", "Lo delicado"), ("dashed", "Devolución")]))
    s.append("</svg>")
    return "".join(s)

PAGE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ALOIO terminado, por cargos</title>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--paper:#f5f5f5;--ink:#2d3142;--muted:#4f5d75;--soft:#5a6580;--rule:rgba(45,49,66,0.12);--accent:#bf4520;--link:#2e5aa8;
--sans:'Geist',system-ui,sans-serif;--serif:'Instrument Serif','Times New Roman',serif;--mono:'Geist Mono',ui-monospace,Menlo,monospace}
body{font-family:var(--sans);background:var(--paper);color:var(--ink);padding:3rem 1.5rem}
.container{max-width:1280px;margin:0 auto}
.eyebrow{font-family:var(--mono);font-size:.66rem;font-weight:500;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);margin-bottom:.75rem}
h1{font-family:var(--serif);font-weight:400;font-size:clamp(2rem,3vw + 1rem,2.75rem);letter-spacing:-.02em;line-height:1.1;margin-bottom:.75rem}
h2{font-family:var(--serif);font-weight:400;font-size:1.75rem;letter-spacing:-.01em;line-height:1.15;margin-bottom:.5rem}
.lead{font-size:1.05rem;line-height:1.6;color:var(--muted);max-width:68ch}
section{margin-top:3.5rem;padding-top:2rem;border-top:1px solid var(--rule)}
section p.intro{color:var(--muted);line-height:1.6;max-width:72ch;margin-bottom:1.25rem}
.diagram-container{overflow-x:auto;margin:0 -0.25rem}
svg{width:100%;display:block}
.cards{display:grid;grid-template-columns:1.15fr 1fr .9fr;gap:1rem;margin-top:1.25rem}
@media (max-width:860px){.cards{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--rule);border-radius:6px;padding:1.1rem 1.25rem}
.card-header{display:flex;align-items:center;gap:.6rem;margin-bottom:.75rem;padding-bottom:.75rem;border-bottom:1px solid rgba(45,49,66,.08)}
.dot{width:7px;height:7px;border-radius:50%;flex-shrink:0}
.dot.coral{background:var(--accent)}.dot.ink{background:var(--ink)}.dot.link{background:var(--link)}.dot.muted{background:var(--muted)}
.card h3{font-size:.9rem;font-weight:600}
.card ul{list-style:none;color:var(--muted);font-size:.85rem;line-height:1.55}
.card li{padding-left:.9rem;position:relative;margin-bottom:.3rem}
.card li::before{content:"";position:absolute;left:0;top:.62em;width:4px;height:1px;background:var(--muted)}
footer{margin-top:3.5rem;padding-top:1rem;border-top:1px solid var(--rule);font-family:var(--mono);font-size:.7rem;color:var(--muted);line-height:1.6}
@media print{.diagram-container{overflow-x:visible}svg{min-width:0!important}}
</style>
</head>
<body>
<div class="container">
<header>
<p class="eyebrow">ALOIO STUDIOS · etapa cero · 30 de octubre de 2026</p>
<h1>ALOIO terminado: una empresa operada por agentes</h1>
<p class="lead">Así se verá ALOIO cuando esté construido. Los socios dirigen la empresa; el agente central los representa y coordina a 41 agentes repartidos en ocho departamentos. Lo delicado siempre lo aprueba Gregory. Nada de esto está construido todavía: es el diseño aprobado en la etapa cero, para revisarlo juntos.</p>
</header>

<section>
<p class="eyebrow">1 · Arquitectura</p>
<h2>La empresa terminada, de un vistazo</h2>
<p class="intro">El agente central es el centro: lee todo el cerebro y los repositorios, reparte los encargos y le habla a Gregory por Telegram. Los clientes entran por Recepción. El código lo escribe el equipo de construcción desde la PC de Gregory, y todo queda guardado en GitHub.</p>
<div class="diagram-container">{{D1}}</div>
<div class="cards">
<div class="card"><div class="card-header"><span class="dot coral"></span><h3>El agente central</h3></div><ul>
<li>Representa a los socios como dueños y ve todo el cerebro.</li>
<li>Resumen diario a las 7:00 p. m. y lote de aprobaciones a las 6:30 a. m.</li>
<li>Avisa al momento si un proyecto se atrasa o se expone una clave.</li>
<li>Nunca aprueba en nombre de Gregory.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot ink"></span><h3>El cerebro y la biblioteca</h3></div><ul>
<li>El cerebro guarda reglas, metas y más de cien decisiones.</li>
<li>La biblioteca guarda las skills que comparten todos los agentes.</li>
<li>Ninguna skill entra sin pasar por la revisión de SkillSpector.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot link"></span><h3>Lo que pagamos afuera</h3></div><ul>
<li>Claude por API, con tope de 50 USD al mes para el agente central.</li>
<li>Voz con tope aparte de 20 USD al mes.</li>
<li>Servidores en Hostinger.</li></ul></div>
</div>
</section>

<section>
<p class="eyebrow">2 · Organigrama</p>
<h2>El agente central y ocho departamentos</h2>
<p class="intro">Cada departamento tiene un agente jefe, que revisa el trabajo de su equipo antes de que llegue a Gregory. Cuando contratemos a alguien para un área, esa persona toma el lugar del jefe para aprobar lo normal.</p>
<div class="diagram-container">{{D2}}</div>
<div class="cards">
<div class="card"><div class="card-header"><span class="dot coral"></span><h3>Dirección de Negocios</h3></div><ul>
<li>Comercial y marca: jefe, Recepción, Ventas, Contenido e Investigación de mercado.</li>
<li>Clientes y entrega: jefe, Diagnóstico, Propuestas, Seguimiento de entrega y Soporte.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot ink"></span><h3>Dirección de Desarrollo</h3></div><ul>
<li>Construcción: jefe y 15 agentes, del planificador al documentador.</li>
<li>Desmonte: jefe, Desmontador y Comparador; estudian herramientas para rehacerlas a nuestra medida.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot muted"></span><h3>Dirección de Control y Operaciones</h3></div><ul>
<li>Finanzas: jefe, Contador e Impuestos.</li>
<li>Legal y registro: jefe, Formalización y Contratos.</li>
<li>Seguridad y auditoría: jefe, Auditor y Guardia de operación.</li>
<li>Estudio y método: jefe, Investigador y Memoria del cerebro.</li></ul></div>
</div>
</section>

<section>
<p class="eyebrow">3 · Camino del cliente</p>
<h2>Lo que ve el cliente y lo que pasa por dentro</h2>
<p class="intro">Arriba de la línea gruesa está lo que el cliente ve; abajo, el trabajo de los agentes. Todo cliente empieza con el diagnóstico de 50 USD, que se descuenta si contrata. El único punto marcado es donde Gregory decide: los precios.</p>
<div class="diagram-container">{{D3}}</div>
<div class="cards">
<div class="card"><div class="card-header"><span class="dot coral"></span><h3>Seis paquetes para vender</h3></div><ul>
<li>Factura que sale sola (e-CF), Filtro de clientes, Recepcionista con voz.</li>
<li>Comenta y recibe, Videos que se hacen solos, Asistente con el saber de tu empresa.</li>
<li>Precios: se definen al registrar la empresa.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot ink"></span><h3>Lo que retiene al cliente</h3></div><ul>
<li>Un informe mensual con conversaciones atendidas, horas ahorradas y su valor.</li>
<li>Los arreglos de lo entregado se cubren; los cambios nuevos se cotizan aparte.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot link"></span><h3>Horario</h3></div><ul>
<li>Recepción atiende las 24 horas.</li>
<li>Pasarle un cliente a Gregory: de 8:00 a. m. a 10:00 p. m.</li></ul></div>
</div>
</section>

<section>
<p class="eyebrow">4 · Aprobaciones</p>
<h2>Cómo se aprueba el trabajo</h2>
<p class="intro">Todo lo que hacen los agentes cae en uno de tres niveles. Lo simple lo hacen solos; lo normal lo revisa su jefe y llega a Gregory en un solo lote diario; lo delicado le llega al momento por Telegram.</p>
<div class="diagram-container">{{D4}}</div>
<div class="cards">
<div class="card"><div class="card-header"><span class="dot coral"></span><h3>Nivel 1: siempre Gregory</h3></div><ul>
<li>Dinero, precios y cobros.</li>
<li>Todo lo que sale a nombre de ALOIO.</li>
<li>Contratos, trámites y desplegar a producción.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot ink"></span><h3>Nivel 2: el jefe</h3></div><ul>
<li>El trabajo normal del área, ya revisado.</li>
<li>Mientras no haya empleados, llega a Gregory en el lote de las 6:30 a. m.</li></ul></div>
<div class="card"><div class="card-header"><span class="dot muted"></span><h3>Prohibido siempre</h3></div><ul>
<li>Escribir claves en un repositorio.</li>
<li>Desactivar una prueba para que pase.</li>
<li>Que un agente apruebe en nombre de Gregory.</li></ul></div>
</div>
</section>

<footer>Diseño de la etapa cero de ALOIO STUDIOS, aprobado «por ahora» por Gregory y pendiente de revisar con Yan. Diagramas hechos con las reglas de Diagram Design (Cathryn Lavery, licencia MIT). Colores de fábrica: la identidad visual de ALOIO aún no está definida.</footer>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    out = PAGE.replace("{{D1}}", d1()).replace("{{D2}}", d2()).replace("{{D3}}", d3()).replace("{{D4}}", d4())
    open("aloio-terminado-cargos.html", "w").write(out)
    print("ok", len(out))

def check_files():
    import os
    os.makedirs("/tmp/chk", exist_ok=True)
    for name, fn in [("d1", d1), ("d2", d2), ("d3", d3), ("d4", d4)]:
        open(f"/tmp/chk/c{name}.html", "w").write("<!DOCTYPE html><html><body>" + fn() + "</body></html>")

if __name__ == "__main__":
    check_files()
