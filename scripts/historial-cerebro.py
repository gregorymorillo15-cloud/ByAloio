"""Copia limpia de las conversaciones del cerebro (ByAloio) para el repositorio privado aloio-historial.

Las sesiones del cerebro se hacen en la nube (claude.ai), donde no queda un archivo de conversación en disco.
Por eso se parte de la exportación de datos de claude.ai: la carpeta con sus .zip, un conversations-000.zip
o un conversations.json.

Uso (en la PC, desde central/: uv run python -I ../scripts/historial-cerebro.py ...):
    python -I scripts/historial-cerebro.py <carpeta|exportación.zip|conversations.json> <aloio-historial>/byaloio
    python -I scripts/historial-cerebro.py <...> <destino> --todo --guardar

Sin --todo toma las conversaciones desde el 2026-10-25 que hablen de ALOIO (D-0080); con --todo, todas las que
tengan mensajes, de cualquier fecha (D-0160). Si el origen es una carpeta, toma también los proyectos, las
memorias y las conversaciones de diseño que haya en sus .zip.
Sin --guardar solo muestra qué tomaría. Con --guardar escribe una por archivo (<id>.jsonl) en conversaciones/,
proyectos/, memorias/ y disenos/ dentro del destino, sin imágenes ni adjuntos, con claves, tokens,
direcciones de servidores, correos y teléfonos borrados. Termina comprobando que no queden IP públicas.
Reglas de limpieza: las mismas de scripts/limpiar-conversaciones.py de Pixel Fund, más correo y teléfono.
"""

import collections
import io
import json
import os
import re
import sys
import zipfile

if len(sys.argv) < 3:
    sys.exit(__doc__)
origen, destino = sys.argv[1], sys.argv[2]
guardar = "--guardar" in sys.argv
todo_lo_que_haya = "--todo" in sys.argv
DESDE = "2026-10-25"
TEMA = re.compile(r"ALOIO|ByAloio|by Aloio|cerebro|Ego\b|organigrama|Kakashi|Jiraiya", re.I)
hits = collections.Counter()
EXTRA = []

RULES = [
    (
        "clave_privada",
        re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S),
    ),
    ("token_telegram", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b")),
    ("clave_sk", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}")),
    ("token_github", re.compile(r"\b(?:ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}")),
    ("clave_alpaca", re.compile(r"\b[AP]K[A-Z0-9]{16,}\b")),
    ("hash_argon2", re.compile(r"\$argon2id?\$[^\s\"'\\]+")),
    ("url_con_clave", re.compile(r"(\w+://[^:/\s\"'@]+:)[^@\s\"'/]+@")),
    (
        "asignacion_secreta",
        re.compile(
            r"(?i)\b([A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD|PASS|CHAT_ID|DATABASE_URL)[A-Z0-9_]*)"
            r"(\s*[=:]\s*[\"']?)(?!\[)(?!\$\{)([^\s\"'<>`,;)]{6,})"
        ),
    ),
    ("hex_32_40", re.compile(r"\b[0-9a-fA-F]{32}\b|\b[0-9a-fA-F]{40}\b")),
    ("ip", re.compile(r"\b(?!127\.0\.0\.1\b)(?!0\.0\.0\.0\b)(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("puerto_ssh", re.compile(r"(\b[\w-]+-vps:|ssh\s(?:[^\n]*?\s)?-p\s?|\bPort\s)\d{2,5}\b")),
    (
        "cadena_larga_mixta",
        re.compile(
            r"(?<![\w/.-])(?!toolu_|msg_|req_|srvtoolu_)(?=[A-Za-z0-9+/_-]*[A-Z])(?=[A-Za-z0-9+/_-]*[a-z])"
            r"(?=[A-Za-z0-9+/_-]*\d)[A-Za-z0-9+/_-]{36,}={0,2}(?![\w/.-])"
        ),
    ),
]


def clean_text(s: str) -> str:
    for literal in EXTRA:
        n = s.count(literal)
        if n:
            s = s.replace(literal, "[BORRADO:servidor_interno]")
            hits["servidor_interno"] += n
    for name, rx in RULES:
        if name == "url_con_clave":
            s, n = rx.subn(lambda m: m.group(1) + "[BORRADO]@", s)
        elif name == "asignacion_secreta":
            s, n = rx.subn(lambda m: m.group(1) + m.group(2) + "[BORRADO]", s)
        elif name == "puerto_ssh":
            s, n = rx.subn(lambda m: m.group(1) + "[BORRADO:puerto]", s)
        else:
            s, n = rx.subn("[BORRADO:" + name + "]", s)
        hits[name] += n
    return s


RULES += [
    ("correo", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("telefono", re.compile(r"(?<!\d)(?:\+?1[\s.-]?)?\(?8[024]9\)?[\s.-]?\d{3}[\s.-]?\d{4}(?!\d)")),
]
IP_PUBLICA = re.compile(r"\b(?!127\.)(?!0\.0\.0\.0)(?!10\.)(?!192\.168\.)(?!172\.(?:1[6-9]|2\d|3[01])\.)(?:\d{1,3}\.){3}\d{1,3}\b")


def limpiar(s):
    for name, rx in RULES:
        if name == "url_con_clave":
            s, n = rx.subn(lambda m: m.group(1) + "[BORRADO]@", s)
        elif name == "asignacion_secreta":
            s, n = rx.subn(lambda m: m.group(1) + m.group(2) + "[BORRADO]", s)
        elif name == "puerto_ssh":
            s, n = rx.subn(lambda m: m.group(1) + "[BORRADO:puerto]", s)
        else:
            s, n = rx.subn("[BORRADO:" + name + "]", s)
        hits[name] += n
    return s


def leer_zip(ruta, termina):
    """Lista de (nombre, contenido JSON) de los archivos del .zip cuyo nombre termina en `termina`."""
    with zipfile.ZipFile(ruta) as z:
        return [(n, json.load(io.TextIOWrapper(z.open(n), encoding="utf-8")))
                for n in sorted(z.namelist()) if n.endswith(termina)]


def zips_de(carpeta, categoria):
    return [os.path.join(carpeta, n) for n in sorted(os.listdir(carpeta))
            if n.startswith(categoria + "-") and n.endswith(".zip")]


def cargar(ruta):
    if os.path.isdir(ruta):
        return [c for z in zips_de(ruta, "conversations") for _, lista in leer_zip(z, "conversations.json") for c in lista]
    if ruta.lower().endswith(".zip"):
        return leer_zip(ruta, "conversations.json")[0][1]
    with open(ruta, encoding="utf-8") as fh:
        return json.load(fh)


def texto_de(m):
    partes = []
    contenido = m.get("content") or []
    if isinstance(contenido, str):
        return contenido
    for c in contenido:
        if c.get("type") == "text" and c.get("text"):
            partes.append(c["text"])
        elif c.get("type") == "tool_use":
            partes.append("[herramienta: " + str(c.get("name")) + "]")
    return "\n".join(partes) or (m.get("text") or "")


def escribir(carpeta, id_, cabecera, lineas):
    """Escribe un .jsonl limpio: la cabecera y cada línea, con su texto pasado por limpiar()."""
    global quedan
    os.makedirs(carpeta, exist_ok=True)
    with open(os.path.join(carpeta, id_ + ".jsonl"), "w", encoding="utf-8") as out:
        out.write(json.dumps(cabecera, ensure_ascii=False) + "\n")
        for linea in lineas:
            linea["texto"] = limpiar(linea["texto"])
            quedan += len(IP_PUBLICA.findall(linea["texto"]))
            out.write(json.dumps(linea, ensure_ascii=False) + "\n")


conversaciones = cargar(origen)
elegidas = []
for c in conversaciones:
    fecha = (c.get("created_at") or "")[:10]
    mensajes = c.get("chat_messages") or []
    todo = (c.get("name") or "") + " " + " ".join(texto_de(m)[:2000] for m in mensajes[:6])
    if todo_lo_que_haya:
        if mensajes:
            elegidas.append(c)
    elif fecha >= DESDE and TEMA.search(todo):
        elegidas.append(c)

proyectos, memorias, disenos = [], [], []
if os.path.isdir(origen):
    proyectos = [p for z in zips_de(origen, "projects") for _, p in leer_zip(z, ".json")]
    memorias = [m for z in zips_de(origen, "memories") for _, m in leer_zip(z, ".json")]
    disenos = [d for z in zips_de(origen, "design_chats") for _, d in leer_zip(z, ".json") if d.get("messages")]

print(f"Conversaciones elegidas: {len(elegidas)} de {len(conversaciones)}")
for c in sorted(elegidas, key=lambda c: c.get("created_at") or ""):
    print(f"  {(c.get('created_at') or '')[:16]}  {len(c.get('chat_messages') or []):4d} mensajes  {c.get('name') or '(sin título)'}")
if proyectos or memorias or disenos:
    print(f"Proyectos: {len(proyectos)} · memorias: {len(memorias)} · conversaciones de diseño: {len(disenos)}")
    for p in proyectos:
        print(f"  proyecto {(p.get('created_at') or '')[:10]}  {len(p.get('docs') or []):4d} documentos  {p.get('name') or '(sin nombre)'}")
    for d in disenos:
        print(f"  diseño   {(d.get('created_at') or '')[:10]}  {len(d['messages']):4d} mensajes    {(d.get('project') or {}).get('name') or d.get('title')}")
if not guardar:
    print("Revisa la lista. Para escribirlas, repite con --guardar.")
    sys.exit(0)

quedan = 0
for c in elegidas:
    escribir(os.path.join(destino, "conversaciones"), c["uuid"],
             {"tipo": "conversacion", "id": c["uuid"], "titulo": limpiar(c.get("name") or ""),
              "creada": c.get("created_at"), "actualizada": c.get("updated_at")},
             [{"quien": m.get("sender"), "cuando": m.get("created_at"), "texto": texto_de(m),
               "adjuntos_quitados": len(m.get("files") or []) + len(m.get("attachments") or [])}
              for m in c.get("chat_messages") or []])
for p in proyectos:
    escribir(os.path.join(destino, "proyectos"), p["uuid"],
             {"tipo": "proyecto", "id": p["uuid"], "titulo": limpiar(p.get("name") or ""),
              "descripcion": limpiar(p.get("description") or ""), "instrucciones": limpiar(p.get("prompt_template") or ""),
              "creado": p.get("created_at"), "actualizado": p.get("updated_at")},
             [{"archivo": limpiar(d.get("filename") or ""), "creado": d.get("created_at"), "texto": d.get("content") or ""}
              for d in p.get("docs") or []])
for m in memorias:
    escribir(os.path.join(destino, "memorias"), m.get("account_uuid") or "memoria",
             {"tipo": "memoria"},
             [{"ruta": "resumen de las conversaciones", "texto": m.get("conversations_memory") or ""}]
             + [{"ruta": f.get("path"), "actualizada": f.get("updated_at"), "texto": f.get("content") or ""}
                for f in m.get("memory_files") or []])
for d in disenos:
    escribir(os.path.join(destino, "disenos"), d["uuid"],
             {"tipo": "diseno", "id": d["uuid"], "titulo": limpiar(d.get("title") or ""),
              "proyecto": limpiar((d.get("project") or {}).get("name") or ""),
              "creada": d.get("created_at"), "actualizada": d.get("updated_at")},
             [{"quien": x.get("role"), "cuando": x.get("created_at"), "texto": texto_de(x.get("content") or {}),
               "adjuntos_quitados": len((x.get("content") or {}).get("attachments") or [])}
              for x in d["messages"]])
print("Borrado:", ", ".join(f"{k} {v}" for k, v in hits.items() if v) or "nada")
print("IP públicas que quedan:", "ninguna" if quedan == 0 else quedan)
