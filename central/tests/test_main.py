from pathlib import Path

import pytest

from ego.__main__ import main

EXAMPLE = Path(__file__).resolve().parents[1] / "config.example.toml"


def copy_example(tmp_path: Path, drop: str = "") -> Path:
    lines = EXAMPLE.read_text(encoding="utf-8").splitlines()
    path = tmp_path / "ego.toml"
    path.write_text(
        "\n".join(line for line in lines if not drop or not line.startswith(drop)), encoding="utf-8"
    )
    return path


def test_starts_with_example_config(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--config", str(copy_example(tmp_path))]) == 0
    assert "Ego listo: 5 proyectos" in capsys.readouterr().out
    assert (tmp_path / "datos" / "ego.sqlite").is_file()


def test_refuses_missing_field_in_spanish(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--config", str(copy_example(tmp_path, drop="telegram_chat_id"))]) == 2
    err = capsys.readouterr().err
    assert "Ego no arranca:" in err
    assert "falta «telegram_chat_id»" in err


def test_refuses_missing_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--config", str(tmp_path / "no-existe.toml")]) == 2
    assert "no encuentro el archivo de configuración" in capsys.readouterr().err
