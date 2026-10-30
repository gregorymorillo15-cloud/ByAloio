"""Ego's personality file (spec §2.11). Changing personalidad.md is level 1: Gregory approves it."""

from pathlib import Path

PERSONALITY_FILE = Path(__file__).with_name("personalidad.md")


def load_personality() -> str:
    try:
        return PERSONALITY_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise FileNotFoundError(f"falta el archivo de personalidad de Ego: {PERSONALITY_FILE}") from None
