"""Ego's configuration: one TOML file, validated at startup, with every problem reported in Spanish."""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass
from datetime import time, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Literal, cast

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
class Config:
    utc_offset_hours: int
    telegram_chat_id: int
    db_path: Path
    repos: tuple[Repo, ...]
    schedule: Schedule
    test_mode_exclusions: tuple[str, ...]
    thresholds: Thresholds
    budget: Budget
    ai_models: tuple[str, ...]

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
            if any(word in key.lower() for word in SECRET_WORDS):
                self.problems.append(f"«{name}»: las llaves no van en la configuración, van en la bóveda")
            elif key not in allowed:
                self.problems.append(f"no conozco «{name}» (¿está bien escrito?)")

    def get(self, data: dict[str, Any], prefix: str, key: str) -> Any:
        if key not in data:
            self.problems.append(f"falta «{prefix}{key}»")
            return None
        return data[key]

    def integer(self, data: dict[str, Any], prefix: str, key: str) -> int:
        value = self.get(data, prefix, key)
        if value is not None and (not isinstance(value, int) or isinstance(value, bool)):
            self.problems.append(f"«{prefix}{key}» tiene que ser un número entero")
            return 0
        return value or 0

    def text(self, data: dict[str, Any], prefix: str, key: str) -> str:
        value = self.get(data, prefix, key)
        if value is not None and (not isinstance(value, str) or not value.strip()):
            self.problems.append(f"«{prefix}{key}» tiene que ser un texto no vacío")
            return ""
        return value or ""

    def texts(self, data: dict[str, Any], prefix: str, key: str) -> tuple[str, ...]:
        value = self.get(data, prefix, key)
        if value is not None and (not isinstance(value, list) or not all(isinstance(v, str) for v in value)):
            self.problems.append(f"«{prefix}{key}» tiene que ser una lista de textos")
            return ()
        return tuple(value or ())

    def clock(self, data: dict[str, Any], prefix: str, key: str) -> time:
        value = self.text(data, prefix, key)
        try:
            hour, minute = (int(part) for part in value.split(":"))
            return time(hour, minute)
        except ValueError:
            if value:
                self.problems.append(f"«{prefix}{key}» tiene que ser una hora como 19:00")
            return time(0, 0)

    def decimal(self, data: dict[str, Any], prefix: str, key: str) -> Decimal:
        value = self.get(data, prefix, key)
        try:
            return Decimal(str(value)) if value is not None else Decimal(0)
        except InvalidOperation:
            self.problems.append(f"«{prefix}{key}» tiene que ser un número")
            return Decimal(0)

    def section(self, data: dict[str, Any], key: str) -> dict[str, Any]:
        value = self.get(data, "", key)
        if value is not None and not isinstance(value, dict):
            self.problems.append(f"«{key}» tiene que ser una sección [{key}]")
            return {}
        return cast(dict[str, Any], value or {})


def _repos(reader: _Reader, data: dict[str, Any]) -> tuple[Repo, ...]:
    value = reader.get(data, "", "repos")
    if value is None:
        return ()
    if not isinstance(value, list) or not value:
        reader.problems.append("«repos» tiene que tener al menos un repositorio [[repos]]")
        return ()
    repos: list[Repo] = []
    seen: set[str] = set()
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
            if nickname.lower() in seen:
                reader.problems.append(f"apodo repetido «{nickname}»")
            seen.add(nickname.lower())
        repos.append(
            Repo(
                name=reader.text(item, prefix, "name"),
                github=reader.text(item, prefix, "github"),
                nicknames=nicknames,
                kind=cast(Kind, kind),
            )
        )
    return tuple(repos)


def load_config(path: Path) -> Config:
    """Load and validate the configuration; raise ConfigError listing every problem."""
    try:
        raw = path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise ConfigError(f"no encuentro el archivo de configuración: {path}") from None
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
            "utc_offset_hours",
            "telegram_chat_id",
            "db_path",
            "test_mode_exclusions",
            "ai_models",
            "schedule",
            "thresholds",
            "budget",
            "repos",
        ),
    )

    schedule_data = reader.section(data, "schedule")
    reader.table(schedule_data, "schedule.", ("daily", "weekly_day", "weekly"))
    weekly_day = reader.text(schedule_data, "schedule.", "weekly_day")
    if weekly_day and weekly_day not in WEEKDAYS:
        problems.append("«schedule.weekly_day» tiene que ser un día de la semana, como «domingo»")

    thresholds_data = reader.section(data, "thresholds")
    threshold_keys = (
        "green_days",
        "yellow_changes",
        "yellow_client_wait_hours",
        "red_client_days",
        "red_own_days",
    )
    reader.table(thresholds_data, "thresholds.", threshold_keys)

    budget_data = reader.section(data, "budget")
    reader.table(budget_data, "budget.", ("monthly_usd", "warn_ratio"))

    db_path = Path(reader.text(data, "", "db_path"))
    config = Config(
        utc_offset_hours=reader.integer(data, "", "utc_offset_hours"),
        telegram_chat_id=reader.integer(data, "", "telegram_chat_id"),
        db_path=db_path if db_path.is_absolute() else path.parent / db_path,
        repos=_repos(reader, data),
        schedule=Schedule(
            daily=reader.clock(schedule_data, "schedule.", "daily"),
            weekly_day=cast(Weekday, weekly_day),
            weekly=reader.clock(schedule_data, "schedule.", "weekly"),
        ),
        test_mode_exclusions=reader.texts(data, "", "test_mode_exclusions"),
        thresholds=Thresholds(
            *(reader.integer(thresholds_data, "thresholds.", key) for key in threshold_keys)
        ),
        budget=Budget(
            monthly_usd=reader.decimal(budget_data, "budget.", "monthly_usd"),
            warn_ratio=reader.decimal(budget_data, "budget.", "warn_ratio"),
        ),
        ai_models=reader.texts(data, "", "ai_models"),
    )
    if problems:
        raise ConfigError("\n".join(problems))
    return config
