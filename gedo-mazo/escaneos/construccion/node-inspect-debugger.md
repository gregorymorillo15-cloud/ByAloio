# Escaneo de `construccion:node-inspect-debugger`

- **Fuente:** Hermes Agent (`NousResearch/hermes-agent`), versión v2026.9.24 (commit f97608f), `skills/software-development/node-inspect-debugger/`.
- **Fecha:** 2026-11-03, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 6 de 100; revisó el 0 % del texto (no pudo leer el encabezado del original, como en E-0011); el original se leyó a mano entero.
- **Avisos (1), revisados:**
  - RA2 (MEDIUM, 1 vez; `SKILL.md:173`): Real, pero no peligroso. Instala `chrome-remote-interface` con npm, sin versión, en una carpeta de caché. Instalar es nivel 1; la versión adaptada lo quita.
- **Veredicto:** puede entrar a Gedo Mazo solo adaptada: la versión adaptada quita lo que marcó el aviso.
- **Segundo escaneo (versión adaptada para ANBU 12 (Resolvedor de errores), 2026-11-03):** revisión fija de SkillSpector 2.13.0, sin IA; riesgo 0 de 100, sin avisos; revisó el 100 % del texto. Entra a Gedo Mazo.
- **Estado:** adaptada y registrada en `CATALOGO.md` para ANBU 12 (Resolvedor de errores).

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** node\-inspect\-debugger  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-11-03 20:40:45 UTC  

## Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 6/100 |
| Severity | LOW |
| Recommendation | CAUTION |

## Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 319 | No |

## Issues (1)

### 🟡 MEDIUM: RA2

**Location:** `SKILL.md:173`  
**Confidence:** 60%  

**Message:** Session Persistence

**Remediation:** Remove any persistence mechanisms \(cron jobs, startup scripts, state files\)\. Skills should not maintain state across sessions without explicit user consent\.

---

## Inspection Completeness

| Metric | Value |
|--------|-------|
| Execution | successful |
| Status | partial |
| Coverage | 0\.0% |
| Fully inspected | 0 |
| Partially inspected | 1 |
| Entirely uninspected | 0 |

### Ledger Exceptions

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| static\_parse\_limit | `SKILL.md` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| reference\_missing | `SKILL.md:18-18` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:32-32` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:35-35` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:42-42` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:44-44` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:56-56` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:59-59` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:170-170` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:183-183` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:188-188` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:196-196` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:232-232` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:235-235` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:264-264` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:279-279` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:297-297` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

### Analyzer Statuses

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| completed | `` |  |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| completed | `` |  |
| completed | `` |  |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| degraded | `` |  |
| completed | `` |  |

### Limitations

- Analyzer static\_patterns\_tool\_misuse status: degraded\.

## Metadata

- **Executable Scripts:** No

*Generated by SkillSpector v2.13.0*

## Informe del segundo escaneo (ANBU 12 (Resolvedor de errores), 2026-11-03)

### SkillSpector Security Report

**Skill:** construccion:node\-inspect\-debugger  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-11-03 21:04:44 UTC  

## Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 0/100 |
| Severity | LOW |
| Recommendation | CAUTION |

## Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 45 | No |

## Issues (0)

No security issues detected.

## Inspection Completeness

| Metric | Value |
|--------|-------|
| Execution | successful |
| Status | partial |
| Coverage | 100\.0% |
| Fully inspected | 1 |
| Partially inspected | 0 |
| Entirely uninspected | 0 |

### Ledger Exceptions

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| reference\_missing | `SKILL.md:5-5` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:8-8` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:23-23` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

### Analyzer Statuses

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| completed | `` |  |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| completed | `` |  |
| completed | `` |  |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |

## Metadata

- **Executable Scripts:** No

*Generated by SkillSpector v2.13.0*
