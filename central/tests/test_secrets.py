from pathlib import Path

import pytest

from ego.secrets import SecretMissingError, load_secret

FAKE = "fake" + "-value-" + "123"


def test_reads_from_credentials_directory(tmp_path: Path) -> None:
    (tmp_path / "github_token").write_text(FAKE + "\n", encoding="utf-8")
    assert load_secret("github_token", {"CREDENTIALS_DIRECTORY": str(tmp_path)}).reveal() == FAKE


def test_credentials_directory_wins_over_env(tmp_path: Path) -> None:
    (tmp_path / "github_token").write_text(FAKE, encoding="utf-8")
    env = {"CREDENTIALS_DIRECTORY": str(tmp_path), "EGO_GITHUB_TOKEN": "other"}
    assert load_secret("github_token", env).reveal() == FAKE


def test_reads_from_env() -> None:
    assert load_secret("ai_api_key", {"EGO_AI_API_KEY": FAKE}).reveal() == FAKE


def test_empty_env_counts_as_missing() -> None:
    with pytest.raises(SecretMissingError):
        load_secret("ai_api_key", {"EGO_AI_API_KEY": "  "})


def test_missing_message_names_secret_in_spanish() -> None:
    with pytest.raises(SecretMissingError) as caught:
        load_secret("github_token", {})
    assert "falta la llave «github_token»" in str(caught.value)


def test_repr_and_str_hide_value() -> None:
    secret = load_secret("telegram_bot_token", {"EGO_TELEGRAM_BOT_TOKEN": FAKE})
    assert FAKE not in repr(secret)
    assert FAKE not in str(secret)
    assert FAKE not in f"{secret}"


def test_unknown_name_rejected() -> None:
    with pytest.raises(ValueError):
        load_secret("password", {})
