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


def test_ansi_file_message_in_spanish(tmp_path: Path) -> None:
    path = tmp_path / "ego.toml"
    path.write_bytes(EXAMPLE.read_text(encoding="utf-8").encode("cp1252"))
    with pytest.raises(ConfigError) as caught:
        load_config(path)
    assert "guárdalo como UTF-8" in str(caught.value)


def test_unreadable_path_message_in_spanish(tmp_path: Path) -> None:
    with pytest.raises(ConfigError) as caught:
        load_config(tmp_path)
    assert "no se puede abrir el archivo de configuración" in str(caught.value)


def test_utc_offset_out_of_range(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8").replace("utc_offset_hours = -4", "utc_offset_hours = 99")
    assert "«utc_offset_hours» tiene que estar entre -23 y 23" in error_for(tmp_path, text)


def test_key_as_field_name_not_echoed(tmp_path: Path) -> None:
    fake = "gh" + "p_" + "F" * 30
    message = error_for(tmp_path, f"{fake} = 1\n" + EXAMPLE.read_text(encoding="utf-8"))
    assert fake not in message
    assert "parece una llave" in message


def test_key_as_value_rejected_without_echo(tmp_path: Path) -> None:
    fake = "gh" + "p_" + "F" * 30
    text = EXAMPLE.read_text(encoding="utf-8").replace('"gregorymorillo15-cloud/j-rod"', f'"{fake}"')
    message = error_for(tmp_path, text)
    assert fake not in message
    assert "parece contener una llave" in message


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    [
        ('monthly_usd = "50"', 'monthly_usd = "nan"', "«budget.monthly_usd» tiene que ser mayor que cero"),
        ('monthly_usd = "50"', 'monthly_usd = "-5"', "«budget.monthly_usd» tiene que ser mayor que cero"),
        ('warn_ratio = "0.8"', 'warn_ratio = "1.5"', "«budget.warn_ratio» tiene que estar entre 0 y 1"),
        ("green_days = 5", "green_days = -3", "«thresholds.green_days» tiene que ser mayor que cero"),
        ('nicknames = ["el basket"]', 'nicknames = [""]', "apodo vacío"),
        ('name = "J-ROD"', 'name = "ADJUDICADO"', "nombre repetido «ADJUDICADO»"),
        (
            "telegram_chat_id = 0",
            "telegram_chat_id = true",
            "«telegram_chat_id» tiene que ser un número entero",
        ),
    ],
)
def test_bad_values_named(tmp_path: Path, old: str, new: str, expected: str) -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    assert old in text
    assert expected in error_for(tmp_path, text.replace(old, new))


def test_missing_section_reported_once(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8").replace("[schedule]", "schedule = 'x'\n[sin_uso]")
    message = error_for(tmp_path, text.replace("[sin_uso]\n", "[budget2]\n"))
    assert "«schedule» tiene que ser una sección" in message
    assert "schedule.daily" not in message


def test_natural_times_and_capital_day_accepted(tmp_path: Path) -> None:
    text = (
        EXAMPLE.read_text(encoding="utf-8")
        .replace('daily = "19:00"', "daily = 19:00:00")
        .replace('weekly_day = "domingo"', 'weekly_day = "Domingo"')
    )
    config = load_config(write(tmp_path, text))
    assert config.schedule.daily.hour == 19
    assert config.schedule.weekly_day == "domingo"


def test_brain_section_loaded() -> None:
    brain = load_config(EXAMPLE).brain
    assert brain.repo == "gregorymorillo15-cloud/ByAloio"
    assert brain.live_branch == "estado-vivo"
    assert brain.branch_file == "RAMA-DEL-CEREBRO"
    assert brain.history_repo == "gregorymorillo15-cloud/aloio-historial"


def test_test_mode_loaded() -> None:
    assert load_config(EXAMPLE).test_mode is True


def test_test_mode_required(tmp_path: Path) -> None:
    assert "falta «test_mode»" in error_for(tmp_path, example_without("test_mode"))


def test_test_mode_must_be_boolean(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8").replace("test_mode = true", 'test_mode = "si"')
    assert "«test_mode» tiene que ser verdadero o falso" in error_for(tmp_path, text)


@pytest.mark.parametrize("key", ["repo", "history_repo"])
def test_brain_repo_must_be_owner_slash_name(tmp_path: Path, key: str) -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    line = next(row for row in text.splitlines() if row.startswith(f"{key} = "))
    message = error_for(tmp_path, text.replace(line, f'{key} = "ByAloio"'))
    assert f"brain.{key}" in message
    assert "dueño/nombre" in message


def test_brain_section_missing_reported_once(tmp_path: Path) -> None:
    text = EXAMPLE.read_text(encoding="utf-8")
    start = text.index("[brain]")
    end = text.index("\n[", start + 1) if "\n[" in text[start + 1 :] else len(text)
    message = error_for(tmp_path, text[:start] + text[end:])
    assert "falta «brain»" in message
    assert "brain.repo" not in message
