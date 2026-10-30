"""What a key or a server address looks like. Shared by the config check and the repository guard test."""

import re

# Patterns are built from pieces so this file never looks like it holds a key itself.
PATTERNS = {
    "llave de Telegram": re.compile(r"\b\d{8,10}" + ":" + r"[A-Za-z0-9_-]{35}\b"),
    "llave de GitHub": re.compile("gh" + "p_[A-Za-z0-9]{20,}|github" + "_pat_[A-Za-z0-9_]{20,}"),
    "llave de Anthropic": re.compile("sk" + "-ant-[A-Za-z0-9_-]{10,}"),
    "dirección IP": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
}
ALLOWED_IPS = {"127.0.0.1", "0.0.0.0"}  # noqa: S104 - only the names of the safe local addresses


def find_secrets(text: str) -> list[str]:
    """Names of what looks like a key or a server address in the text (never the value itself)."""
    found = []
    for name, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            if name == "dirección IP" and match.group() in ALLOWED_IPS:
                continue
            found.append(name)
    return found
