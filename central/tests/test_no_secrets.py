"""Guard: no keys, passwords or server addresses written anywhere in central/ (central/CLAUDE.md, rule 7)."""

from pathlib import Path

from ego.secret_patterns import find_secrets

CENTRAL = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".venv", ".mypy_cache", ".ruff_cache", ".pytest_cache", "__pycache__", "datos", "oficina"}
TEXT_SUFFIXES = {".py", ".toml", ".md", ".txt", ".example", ".cfg", ".ini", ".json", ".yml", ".yaml", ""}


def files_to_check() -> list[Path]:
    return [
        path
        for path in CENTRAL.rglob("*")
        if path.is_file()
        and not SKIP_DIRS.intersection(path.relative_to(CENTRAL).parts)
        and path.name != "uv.lock"
        and path.suffix in TEXT_SUFFIXES
    ]


def test_detector_finds_fake_keys() -> None:
    fake_telegram = "1234567890" + ":" + "A" * 35
    fake_github = "gh" + "p_" + "a" * 36
    fake_anthropic = "sk" + "-ant-" + "b" * 20
    fake_ip = ".".join(["203", "0", "113", "7"])
    text = " ".join([fake_telegram, fake_github, fake_anthropic, fake_ip, "127.0.0.1"])
    assert sorted(find_secrets(text)) == sorted(
        ["llave de Telegram", "llave de GitHub", "llave de Anthropic", "dirección IP"]
    )


def test_central_has_no_secrets() -> None:
    problems = [
        f"{path.relative_to(CENTRAL)}: {name}"
        for path in files_to_check()
        for name in find_secrets(path.read_text(encoding="utf-8", errors="ignore"))
    ]
    assert problems == [], "\n".join(problems)
