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
        "tests_seen": True,  # no default value in ProjectStatus (ANBU 5 B2, 2026-12-18)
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


def sync(**changes: object) -> SyncReport:
    values: dict[str, object] = {
        "source": "cerebro",
        "sha": LONG,
        "changed": True,
        "read": 0,
        "removed": 0,
        "skipped": (),
        "findings": 0,
        "truncated": False,
    }
    values.update(changes)
    return SyncReport(**values)  # type: ignore[arg-type]


def test_singular_values() -> None:
    one = sync(read=1, removed=1, skipped=("a.png",), findings=1)
    text = render_report([one], [project(commits_30d=(Commit(LONG, NOW, "m"),))], [])
    assert "1 documento nuevo o cambiado" in text
    assert "1 olvidado porque ya no está" in text
    assert "1 saltado (no es texto o pesa más de 1 MB)" in text
    assert "1 hallazgo" in text and "1 hallazgos" not in text
    assert "1 cambio en 30 días" in text


def test_plural_and_zero_values() -> None:
    many = sync(read=2, removed=2, skipped=("a.png", "b.png"))
    text = render_report([many], [project(commits_30d=())], [])
    assert "2 documentos nuevos o cambiados" in text
    assert "2 olvidados porque ya no están" in text
    assert "2 saltados (no son texto o pesan más de 1 MB)" in text
    assert "0 cambios en 30 días" in text
    zero = render_report([sync()], [], [])
    assert "0 documentos nuevos o cambiados" in zero and "olvidados" not in zero and "saltado" not in zero


def test_unchanged_and_truncated_lines() -> None:
    text = render_report([sync(changed=False), sync(source="historial", truncated=True, read=3)], [], [])
    assert "El cerebro: sin cambios desde la última lectura." in text
    assert "aloio-historial: 3 documentos nuevos o cambiados, sin hallazgos. GitHub cortó la lista" in text


def test_unknown_live_sha_and_stale_without_date() -> None:
    unknown = project(name="A", live_sha=None)
    stale = project(name="B", stale=True, stale_since=None)
    text = render_report([], [unknown, stale], [])
    assert "A: con método, rama main, no se sabe si está al día con el cerebro" in text
    assert "B tiene cambios que el cerebro no sabe (rama main)" in text
    assert "desde el" not in text


def test_older_findings_line() -> None:
    assert "Hallazgos registrados antes y sin revisar: 3" in render_report([], [], [], older_findings=3)
    assert "registrados antes" not in render_report([], [], [], older_findings=0)


def test_finding_lines_name_their_source() -> None:
    text = render_report([], [], [Finding("CLAUDE.md", 1, "pide ignorar", source="cerebro")])
    assert "- CLAUDE.md, línea 1 (cerebro): pide ignorar" in text


def test_control_characters_are_stripped_from_paths_and_findings() -> None:
    evil = Finding("a\x1b[31m.md", 2, "pide ignorar", source="ce\x07rebro")
    text = render_report([], [], [evil])
    assert "\x1b" not in text and "\x07" not in text


def test_clean_keeps_word_breaks() -> None:
    from ego.report import clean

    assert " ".join(clean("foo\nbar baz\x1b[31m").split()) == "foo bar baz[31m"


def test_action_required_is_unclear_not_failing() -> None:
    """M3 (D-0185 point 3): tests waiting for an approval on GitHub say «sin resultado claro»."""
    waiting = project(name="Reels", tests=RunStatus("action_required", "u", NOW))
    text = render_report(reports(), [waiting], [], now=NOW)
    assert "pruebas de GitHub: sin resultado claro" in text
    assert "fallan" not in text


def test_old_failed_list_is_gone() -> None:
    """M3 (D-0185 point 3): the old list `FAILED` of report.py is deleted; the rule lives in metrics.py."""
    from ego import report

    assert not hasattr(report, "FAILED")
