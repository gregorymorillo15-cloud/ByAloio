"""Ego's configuration: one TOML file, validated at startup, with every problem reported in Spanish."""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass
from datetime import time, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Literal, cast

from ego.secret_patterns import find_secrets

Kind = Literal["cliente", "propio"]
Weekday = Literal["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
WEEKDAYS: tuple[str, ...] = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")
SECRET_WORDS = ("token", "key", "secret", "password", "clave")


class ConfigError(Exception):
    """Configuration problems, one per line, in Spanish."""


@dataclass(frozen=True)
class Repo:
    name: str
    github: str
    nicknames: tuple[str, ...]
    kind: Kind


@dataclass(frozen=True)
class Schedule:
    daily: time
    weekly_day: Weekday
    weekly: time


@dataclass(frozen=True)
class Thresholds:
    green_days: int
    yellow_changes: int
    yellow_client_wait_hours: int
    red_client_days: int
    red_own_days: int


@dataclass(frozen=True)
class Budget:
    monthly_usd: Decimal
    warn_ratio: Decimal


@dataclass(frozen=True)
class BrainSource:
    repo: str
    live_branch: str
    branch_file: str
    history_repo: str


@dataclass(frozen=True)
class Config:
    test_mode: bool
    utc_offset_hours: int
    telegram_chat_id: int
    db_path: Path
    repos: tuple[Repo, ...]
    schedule: Schedule
    test_mode_exclusions: tuple[str, ...]
    thresholds: Thresholds
    budget: Budget
    ai_models: tuple[str, ...]
    brain: BrainSource

    @property
    def tz(self) -> timezone:
        return timezone(timedelta(hours=self.utc_offset_hours))


class _Reader:
    """Reads fields from a TOML table and collects problems instead of stopping at the first one."""

    def __init__(self, problems: list[str]) -> None:
        self.problems = problems

    def table(self, data: dict[str, Any], prefix: str, allowed: tuple[str, ...]) -> None:
        for key in data:
            name = f"{prefix}{key}"
            if find_secrets(key):
                self.problems.append(
                    "un nombre de campo parece una llave: "
                    "las llaves no van en la configuración, van en la bóveda"
                )
            elif any(word in key.lower() for word in SECRET_WORDS):
                self.problems.append(f"«{name}»: las llaves no van en la configuración, van en la bóveda")
            elif key not in allowed:
                self.problems.append(f"no conozco «{name}» (¿está bien escrito?)")

    def get(self, data: dict[str, Any], prefix: str, key: str) -> Any:
        if key not in data:
            self.problems.append(f"falta «{prefix}{key}»")
            return None
        return data[key]

    def integer(
        self, data: dict[str, Any], prefix: str, key: str, low: int | None = None, high: int | None = None
    ) -> int:
        value = self.get(data, prefix, key)
        if value is None:
            return 0
        if not isinstance(value, int) or isinstance(value, bool):
            self.problems.append(f"«{prefix}{key}» tiene que ser un número entero")
            return 0
        if low is not None and high is not None and not low <= value <= high:
            self.problems.append(f"«{prefix}{key}» tiene que estar entre {low} y {high}")
        elif low is not None and high is None and value < low:
            self.problems.append(f"«{prefix}{key}» tiene que ser mayor que cero")
        return value

    def boolean(self, data: dict[str, Any], prefix: str, key: str) -> bool:
        value = self.get(data, prefix, key)
        if value is not None and not isinstance(value, bool):
            self.problems.append(f"«{prefix}{key}» tiene que ser verdadero o falso")
            return False
        return bool(value)

    def repo_name(self, data: dict[str, Any], prefix: str, key: str) -> str:
        value = self.text(data, prefix, key)
        if value and not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", value):
            self.problems.append(f"«{prefix}{key}» tiene que ser como dueño/nombre")
            return ""
        return value

    def text(self, data: dict[str, Any], prefix: str, key: str) -> str:
        value = self.get(data, prefix, key)
        if value is not None and (not isinstance(value, str) or not value.strip()):
            self.problems.append(f"«{prefix}{key}» tiene que ser un texto no vacío")
            return ""
        if value is not None and find_secrets(value):
            self.problems.append(self.secret_value(prefix, key))
            return ""
        return value or ""

    @staticmethod
    def secret_value(prefix: str, key: str) -> str:
        return (
            f"«{prefix}{key}» parece contener una llave o una dirección de servidor; "
            "eso no va en la configuración"
        )

    def texts(self, data: dict[str, Any], prefix: str, key: str) -> tuple[str, ...]:
        value = self.get(data, prefix, key)
        if value is not None and (not isinstance(value, list) or not all(isinstance(v, str) for v in value)):
            self.problems.append(f"«{prefix}{key}» tiene que ser una lista de textos")
            return ()
        if value is not None and any(find_secrets(v) for v in value):
            self.problems.append(self.secret_value(prefix, key))
            return ()
        return tuple(value or ())

    def clock(self, data: dict[str, Any], prefix: str, key: str) -> time:
        value = self.get(data, prefix, key)
        if isinstance(value, time):  # written without quotes: daily = 19:00:00
            return value
        try:
            hour, minute = (int(part) for part in str(value).split(":"))
            return time(hour, minute)
        except ValueError:
            if value is not None:
                self.problems.append(f"«{prefix}{key}» tiene que ser una hora como 19:00")
            return time(0, 0)

    def decimal(self, data: dict[str, Any], prefix: str, key: str, at_most_one: bool = False) -> Decimal:
        value = self.get(data, prefix, key)
        if value is None:
            return Decimal(0)
        try:
            number = Decimal(str(value))
        except InvalidOperation:
            self.problems.append(f"«{prefix}{key}» tiene que ser un número")
            return Decimal(0)
        if at_most_one and not (number.is_finite() and 0 < number <= 1):
            self.problems.append(f"«{prefix}{key}» tiene que estar entre 0 y 1")
        elif not at_most_one and not (number.is_finite() and number > 0):
            self.problems.append(f"«{prefix}{key}» tiene que ser mayor que cero")
        return number

    def section(self, data: dict[str, Any], key: str) -> tuple[_Reader, dict[str, Any]]:
        """The section and the reader for its fields. If the section is missing or wrong, that one
        problem is reported and its fields are read quietly, so one mistake gives one line."""
        value = self.get(data, "", key)
        if value is not None and not isinstance(value, dict):
            self.problems.append(f"«{key}» tiene que ser una sección [{key}]")
        if isinstance(value, dict):
            return self, cast(dict[str, Any], value)
        return _Reader([]), {}


def _repos(reader: _Reader, data: dict[str, Any]) -> tuple[Repo, ...]:
    value = reader.get(data, "", "repos")
    if value is None:
        return ()
    if not isinstance(value, list) or not value:
        reader.problems.append("«repos» tiene que tener al menos un repositorio [[repos]]")
        return ()
    repos: list[Repo] = []
    seen: set[str] = set()
    seen_names: set[str] = set()
    seen_github: set[str] = set()
    for index, item in enumerate(value, start=1):
        prefix = f"repos {index}."
        if not isinstance(item, dict):
            reader.problems.append(f"«repos» {index} tiene que ser una sección [[repos]]")
            continue
        reader.table(item, prefix, ("name", "github", "nicknames", "kind"))
        kind = reader.text(item, prefix, "kind")
        if kind and kind not in ("cliente", "propio"):
            reader.problems.append(f"«{prefix}kind» tiene que ser «cliente» o «propio»")
        nicknames = reader.texts(item, prefix, "nicknames")
        for nickname in nicknames:
            if not nickname.strip():
                reader.problems.append(f"apodo vacío en «repos {index}»")
                continue
            if nickname.lower() in seen:
                reader.problems.append(f"apodo repetido «{nickname}»")
            seen.add(nickname.lower())
        name = reader.text(item, prefix, "name")
        github = reader.text(item, prefix, "github")
        if name and name.lower() in seen_names:
            reader.problems.append(f"nombre repetido «{name}»")
        if github and github.lower() in seen_github:
            reader.problems.append(f"repositorio de GitHub repetido «{github}»")
        seen_names.add(name.lower())
        seen_github.add(github.lower())
        repos.append(Repo(name=name, github=github, nicknames=nicknames, kind=cast(Kind, kind)))
    return tuple(repos)


def load_config(path: Path) -> Config:
    """Load and validate the configuration; raise ConfigError listing every problem."""
    try:
        raw = path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise ConfigError(f"no encuentro el archivo de configuración: {path}") from None
    except UnicodeDecodeError:
        raise ConfigError(
            "el archivo de configuración no está en UTF-8: "
            f"ábrelo con el Bloc de notas y guárdalo como UTF-8: {path}"
        ) from None
    except OSError:
        raise ConfigError(f"no se puede abrir el archivo de configuración: {path}") from None
    try:
        data = tomllib.loads(raw)
    except tomllib.TOMLDecodeError as error:
        # Python 3.12 only gives the line inside the message: "... (at line 2, column 22)".
        found = re.search(r"line (\d+)", str(error))
        where = f" (línea {found.group(1)})" if found else ""
        raise ConfigError(f"no se puede leer el archivo de configuración{where}: {path}") from None

    problems: list[str] = []
    reader = _Reader(problems)
    reader.table(
        data,
        "",
        (
            "test_mode",
            "utc_offset_hours",
            "telegram_chat_id",
            "db_path",
            "test_mode_exclusions",
            "ai_models",
            "schedule",
            "thresholds",
            "budget",
            "brain",
            "repos",
        ),
    )

    schedule_reader, schedule_data = reader.section(data, "schedule")
    schedule_reader.table(schedule_data, "schedule.", ("daily", "weekly_day", "weekly"))
    weekly_day = schedule_reader.text(schedule_data, "schedule.", "weekly_day").lower()
    if weekly_day and weekly_day not in WEEKDAYS:
        problems.append("«schedule.weekly_day» tiene que ser un día de la semana, como «domingo»")

    thresholds_reader, thresholds_data = reader.section(data, "thresholds")
    threshold_keys = (
        "green_days",
        "yellow_changes",
        "yellow_client_wait_hours",
        "red_client_days",
        "red_own_days",
    )
    thresholds_reader.table(thresholds_data, "thresholds.", threshold_keys)

    budget_reader, budget_data = reader.section(data, "budget")
    budget_reader.table(budget_data, "budget.", ("monthly_usd", "warn_ratio"))

    brain_reader, brain_data = reader.section(data, "brain")
    brain_reader.table(brain_data, "brain.", ("repo", "live_branch", "branch_file", "history_repo"))

    db_path = Path(reader.text(data, "", "db_path"))
    config = Config(
        test_mode=reader.boolean(data, "", "test_mode"),
        utc_offset_hours=reader.integer(data, "", "utc_offset_hours", low=-23, high=23),
        telegram_chat_id=reader.integer(data, "", "telegram_chat_id"),
        db_path=db_path if db_path.is_absolute() else path.parent / db_path,
        repos=_repos(reader, data),
        schedule=Schedule(
            daily=schedule_reader.clock(schedule_data, "schedule.", "daily"),
            weekly_day=cast(Weekday, weekly_day),
            weekly=schedule_reader.clock(schedule_data, "schedule.", "weekly"),
        ),
        test_mode_exclusions=reader.texts(data, "", "test_mode_exclusions"),
        thresholds=Thresholds(
            *(thresholds_reader.integer(thresholds_data, "thresholds.", key, low=1) for key in threshold_keys)
        ),
        budget=Budget(
            monthly_usd=budget_reader.decimal(budget_data, "budget.", "monthly_usd"),
            warn_ratio=budget_reader.decimal(budget_data, "budget.", "warn_ratio", at_most_one=True),
        ),
        ai_models=reader.texts(data, "", "ai_models"),
        brain=BrainSource(
            repo=brain_reader.repo_name(brain_data, "brain.", "repo"),
            live_branch=brain_reader.text(brain_data, "brain.", "live_branch"),
            branch_file=brain_reader.text(brain_data, "brain.", "branch_file"),
            history_repo=brain_reader.repo_name(brain_data, "brain.", "history_repo"),
        ),
    )
    if problems:
        raise ConfigError("\n".join(problems))
    return config
