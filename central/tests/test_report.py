import re
from datetime import UTC, datetime

from ego.brain import SyncReport
from ego.github import Commit, RunStatus
from ego.injection import Finding
from ego.projects import ProjectStatus
from ego.report import render_report, short_date

NOW = datetime(2026, 10, 30, 22, 30, tzinfo=UTC)
LONG = "c9ec82e" + "a" * 33
ENGLISH = ("the ", "token", "workflow", "pipeline", "error:", "failed", "success", "null", "true")


def project(**changes: object) -> ProjectStatus:
    values: dict[str, object] = {
        "name": "j-rod",
        "repo": "o/j-rod",
        "has_method": True,
        "branch": "main",
        "live_sha": "c9ec82e",
        "github_sha": LONG,
        "stale": False,
        "stale_since": None,
        "commits_30d": tuple(Commit(LONG, NOW, "m") for _ in range(12)),
        "tests": None,
        "team": (),
        "notes": (),
    }
    values.update(changes)
    return ProjectStatus(**values)  # type: ignore[arg-type]


def reports() -> list[SyncReport]:
    return [
        SyncReport("cerebro", LONG, True, 40, 1, ("a.png", "b.png"), 1, False),
        SyncReport("historial", LONG, False, 0, 0, (), 0, False),
    ]


def test_report_is_plain_spanish() -> None:
    stale = project(name="ADJUDICADO", stale=True, stale_since=datetime(2026, 10, 29, 15, tzinfo=UTC))
    bare = project(name="Pixel Fund", has_method=False, live_sha=None)
    failing = project(name="Reels", tests=RunStatus("failure", "u", NOW))
    text = render_report(
        reports(),
        [project(), stale, bare, failing],
        [Finding("clientes/x.md", 7, "pide ignorar o olvidar las instrucciones")],
        brain_branch="main",
        now=NOW,
    )
    lowered = text.lower()
    assert "{" not in text and "}" not in text
    assert not re.search(r"[0-9a-f]{40}", text)
    assert not any(word in lowered for word in ENGLISH)
    assert "j-rod: con método, rama main, al día con el cerebro; 12 cambios en 30 días" in text
    assert "pruebas de GitHub: no tiene" in text
    assert "ADJUDICADO tiene cambios que el cerebro no sabe desde el 29-oct" in text
    assert "pruebas de GitHub: fallan" in text
    assert "Pixel Fund: sin método ALOIO" in text
    for color in ("verde", "amarillo", "rojo"):
        assert color not in lowered
    assert "clientes/x.md, línea 7" in text
    assert "2 saltados" in text


def test_report_times_use_dominican_time() -> None:
    assert short_date(datetime(2026, 10, 30, 2, 0, tzinfo=UTC)) == "29-oct"
    text = render_report([], [], [], now=NOW)
    assert "18:30" in text


def test_report_shows_unreadable_project_and_notes() -> None:
    broken = project(github_sha="", notes=("No se pudo leer «j-rod» en GitHub: sin conexión",))
    text = render_report(reports(), [broken], [], notes=["No pude leer aloio-historial: x"])
    assert "j-rod: no se pudo leer en GitHub" in text
    assert "No pude leer aloio-historial" in text
