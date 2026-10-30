"""The report Ego prints after a reading: plain Spanish, no JSON, never the text of a document."""

from __future__ import annotations

import unicodedata
from collections.abc import Sequence
from datetime import datetime, timezone

from ego.brain import SyncReport
from ego.github import DOMINICAN_TIME, RunStatus
from ego.injection import Finding
from ego.projects import WINDOW_DAYS, ProjectStatus

MONTHS = ("ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic")
SOURCE_NAMES = {"cerebro": "El cerebro", "historial": "aloio-historial"}
FAILED = ("failure", "timed_out", "startup_failure", "action_required", "cancelled")


def short_date(moment: datetime, tz: timezone = DOMINICAN_TIME) -> str:
    local = moment.astimezone(tz)
    return f"{local.day}-{MONTHS[local.month - 1]}"


def render_report(
    brain: list[SyncReport],
    projects: list[ProjectStatus],
    findings: list[Finding],
    *,
    brain_branch: str = "",
    notes: Sequence[str] = (),
    older_findings: int = 0,
    now: datetime | None = None,
    tz: timezone = DOMINICAN_TIME,
) -> str:
    lines: list[str] = []
    if now is not None:
        local = now.astimezone(tz)
        lines.append(f"Lectura del {short_date(now, tz)} a las {local:%H:%M} (hora de República Dominicana)")
        lines.append("")
    lines.extend(_source_line(report, brain_branch) for report in brain)
    lines.extend(f"Aviso: {note}" for note in notes)
    if findings:
        lines.append("")
        lines.append("Hallazgos (órdenes escondidas en documentos; no se obedecen):")
        lines.extend(_finding_line(f) for f in findings)
    if older_findings:
        lines.append("")
        lines.append(f"Hallazgos registrados antes y sin revisar: {older_findings}")
    lines.append("")
    lines.append("Proyectos:")
    for project in projects:
        lines.extend(_project_lines(project, tz))
    return "\n".join(lines) + "\n"


def clean(text: str) -> str:
    """Drop control characters (ANSI escapes and the like) from text that came from outside."""
    return "".join(" " if c.isspace() else c for c in text if c.isspace() or unicodedata.category(c) != "Cc")


def _finding_line(finding: Finding) -> str:
    where = f" ({clean(finding.source)})" if finding.source else ""
    return f"- {clean(finding.path)}, línea {finding.line}{where}: {finding.phrase}"


def _source_line(report: SyncReport, branch: str) -> str:
    name = SOURCE_NAMES.get(report.source, report.source)
    where = f" (rama {branch})" if report.source == "cerebro" and branch else ""
    if not report.changed:
        return f"{name}{where}: sin cambios desde la última lectura."
    parts = [_count(report.read, "documento nuevo o cambiado", "documentos nuevos o cambiados")]
    if report.removed:
        parts.append(_count(report.removed, "olvidado porque ya no está", "olvidados porque ya no están"))
    if report.skipped:
        # Excluded files never reach `skipped`; it holds non-text and oversized ones.
        parts.append(
            _count(
                len(report.skipped),
                "saltado (no es texto o pesa más de 1 MB)",
                "saltados (no son texto o pesan más de 1 MB)",
            )
        )
    parts.append(_count(report.findings, "hallazgo", "hallazgos") if report.findings else "sin hallazgos")
    text = f"{name}{where}: " + ", ".join(parts) + "."
    if report.truncated:
        text += " GitHub cortó la lista de archivos: la lectura puede estar incompleta."
    return text


def _tests_text(run: RunStatus | None) -> str:
    if run is None:
        return "no tiene"
    if run.conclusion is None:
        return "están corriendo"
    if run.conclusion == "success":
        return "pasan"
    if run.conclusion in FAILED:
        return "fallan"
    return "sin resultado claro"


def _project_lines(project: ProjectStatus, tz: timezone) -> list[str]:
    notes = [f"    · {note}" for note in project.notes]
    if not project.github_sha:
        return [f"- {project.name}: no se pudo leer en GitHub.", *notes]
    changes = _count(len(project.commits_30d), "cambio", "cambios") + f" en {WINDOW_DAYS} días"
    tests = f"pruebas de GitHub: {_tests_text(project.tests)}"
    if not project.has_method:
        head = f"- {project.name}: sin método ALOIO, rama {project.branch}"
    elif project.live_sha is None:
        head = (
            f"- {project.name}: con método, rama {project.branch}, no se sabe si está al día con el cerebro"
        )
    elif project.stale:
        since = f" desde el {short_date(project.stale_since, tz)}" if project.stale_since else ""
        head = f"- {project.name} tiene cambios que el cerebro no sabe{since} (rama {project.branch})"
    else:
        head = f"- {project.name}: con método, rama {project.branch}, al día con el cerebro"
    return [f"{head}; {changes}; {tests}", *notes]


def _count(number: int, singular: str, plural: str) -> str:
    return f"{number} {singular if number == 1 else plural}"
