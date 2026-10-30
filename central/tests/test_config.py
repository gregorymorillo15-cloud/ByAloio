from datetime import timedelta
from decimal import Decimal
from pathlib import Path

import pytest

from ego.config import ConfigError, load_config

EXAMPLE = Path(__file__).resolve().parents[1] / "config.example.toml"


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "ego.toml"
    path.write_text(text, encoding="utf-8")
    return path


def example_without(*lines: str) -> str:
    return "\n".join(
        line
        for line in EXAMPLE.read_text(encoding="utf-8").splitlines()
        if line.split("=")[0].strip() not in lines
    )


def error_for(tmp_path: Path, text: str) -> str:
    with pytest.raises(ConfigError) as caught:
        load_config(write(tmp_path, text))
    return str(caught.value)


def test_example_config_loads() -> None:
    config = load_config(EXAMPLE)
    assert len(config.repos) == 5
    assert config.thresholds.red_own_days == 14
    assert config.budget.monthly_usd == Decimal("50")
    assert config.tz.utcoffset(None) == timedelta(hours=-4)


def test_missing_field_is_named_in_spanish(tmp_path: Path) -> None:
    assert "falta «telegram_chat_id»" in error_for(tmp_path, example_without("telegram_chat_id"))


def test_all_problems_reported_at_once(tmp_path: Path) -> None:
    message = error_for(tmp_path, example_without("telegram_chat_id", "utc_offset_hours"))
    assert "falta «telegram_chat_id»" in message
    assert "falta «utc_offset_hours»" in message


def test_wrong_type_is_named(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8").replace("green_days = 5", 'green_days = "cinco"')
    message = error_for(tmp_path, text)
    assert "«thresholds.green_days»" in message
    assert "número entero" in message


def test_unknown_key_rejected(tmp_path: Path) -> None:
    text = "tope_gasto = 50\n" + EXAMPLE.read_text(encoding="utf-8")
    assert "no conozco «tope_gasto»" in error_for(tmp_path, text)


def test_secret_in_config_rejected_without_echo(tmp_path: Path) -> None:
    fake = "1234567890" + ":" + "A" * 35
    text = f'telegram_bot_token = "{fake}"\n' + EXAMPLE.read_text(encoding="utf-8")
    message = error_for(tmp_path, text)
    assert "las llaves no van en la configuración" in message
    assert fake not in message


def test_duplicate_nickname_rejected(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8").replace('"el basket"', '"la app"')
    assert "apodo repetido «la app»" in error_for(tmp_path, text)


def test_windows_notepad_file_loads(tmp_path: Path) -> None:
    path = tmp_path / "ego.toml"
    path.write_bytes(
        b"\xef\xbb\xbf" + EXAMPLE.read_text(encoding="utf-8").replace("\n", "\r\n").encode("utf-8")
    )
    assert len(load_config(path).repos) == 5


def test_missing_file_message(tmp_path: Path) -> None:
    with pytest.raises(ConfigError) as caught:
        load_config(tmp_path / "no-existe.toml")
    assert "no encuentro el archivo de configuración" in str(caught.value)


def test_broken_toml_message(tmp_path: Path) -> None:
    message = error_for(tmp_path, "utc_offset_hours = -4\ntelegram_chat_id = = 3\n")
    assert "no se puede leer" in message
    assert "línea 2" in message


def test_db_path_relative_to_config_dir(tmp_path: Path) -> None:
    config = load_config(write(tmp_path, EXAMPLE.read_text(encoding="utf-8")))
    assert config.db_path == tmp_path / "datos" / "ego.sqlite"
