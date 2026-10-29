"""Copia limpia de las conversaciones del cerebro (ByAloio) para el repositorio privado aloio-historial.

Las sesiones del cerebro se hacen en la nube (claude.ai), donde no queda un archivo de conversación en disco.
Por eso se parte de la exportación de datos de claude.ai (un .zip o su conversations.json).

Uso:
    python -I scripts/historial-cerebro.py <exportación.zip|conversations.json> <aloio-historial>/byaloio/conversaciones
    python -I scripts/historial-cerebro.py <...> <destino> --guardar

Sin --guardar solo muestra qué conversaciones tomaría (desde el 2026-10-25 y que hablen de ALOIO).
Con --guardar escribe una por archivo (<id>.jsonl), sin imágenes ni adjuntos, con claves, tokens,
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


def cargar(ruta):
    if ruta.lower().endswith(".zip"):
        with zipfile.ZipFile(ruta) as z:
            nombre = next(n for n in z.namelist() if n.endswith("conversations.json"))
            return json.load(io.TextIOWrapper(z.open(nombre), encoding="utf-8"))
    with open(ruta, encoding="utf-8") as fh:
        return json.load(fh)


def texto_de(m):
    partes = []
    for c in m.get("content") or []:
        if c.get("type") == "text" and c.get("text"):
            partes.append(c["text"])
        elif c.get("type") == "tool_use":
            partes.append("[herramienta: " + str(c.get("name")) + "]")
    return "\n".join(partes) or (m.get("text") or "")


conversaciones = cargar(origen)
elegidas = []
for c in conversaciones:
    fecha = (c.get("created_at") or "")[:10]
    mensajes = c.get("chat_messages") or []
    todo = (c.get("name") or "") + " " + " ".join(texto_de(m)[:2000] for m in mensajes[:6])
    if fecha >= DESDE and TEMA.search(todo):
        elegidas.append(c)

print(f"Conversaciones elegidas: {len(elegidas)} de {len(conversaciones)}")
for c in sorted(elegidas, key=lambda c: c.get("created_at") or ""):
    print(f"  {(c.get('created_at') or '')[:16]}  {len(c.get('chat_messages') or []):4d} mensajes  {c.get('name') or '(sin título)'}")
if not guardar:
    print("Revisa la lista. Para escribirlas, repite con --guardar.")
    sys.exit(0)

os.makedirs(destino, exist_ok=True)
quedan = 0
for c in elegidas:
    ruta = os.path.join(destino, c["uuid"] + ".jsonl")
    with open(ruta, "w", encoding="utf-8") as out:
        out.write(json.dumps({"tipo": "conversacion", "id": c["uuid"], "titulo": limpiar(c.get("name") or ""),
                              "creada": c.get("created_at"), "actualizada": c.get("updated_at")}, ensure_ascii=False) + "\n")
        for m in c.get("chat_messages") or []:
            t = limpiar(texto_de(m))
            quedan += len(IP_PUBLICA.findall(t))
            adj = len(m.get("files") or []) + len(m.get("attachments") or [])
            out.write(json.dumps({"quien": m.get("sender"), "cuando": m.get("created_at"), "texto": t,
                                  "adjuntos_quitados": adj}, ensure_ascii=False) + "\n")
print("Borrado:", ", ".join(f"{k} {v}" for k, v in hits.items() if v) or "nada")
print("IP públicas que quedan:", "ninguna" if quedan == 0 else quedan)
