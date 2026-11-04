# Escaneo de `construccion:python-debugpy`

- **Fuente:** Hermes Agent (`NousResearch/hermes-agent`), versión v2026.9.24 (commit f97608f), `skills/software-development/python-debugpy/`.
- **Fecha:** 2026-11-03, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 25 de 100; revisó el 100 % del texto.
- **Avisos (1), revisados:**
  - TM2 (HIGH) y PE2 (MEDIUM), `SKILL.md:193`: Real. Pide cambiar un ajuste del sistema (`ptrace_scope`) con `sudo`. En ALOIO no se usan permisos de administrador; la versión adaptada lo quita.
- **Veredicto:** puede entrar a Gedo Mazo solo adaptada: la versión adaptada quita lo que marcó el aviso.
- **Segundo escaneo (versión adaptada para ANBU 12 (Resolvedor de errores), 2026-11-03):** revisión fija de SkillSpector 2.13.0, sin IA; riesgo 0 de 100, sin avisos; revisó el 100 % del texto. Entra a Gedo Mazo.
- **Estado:** adaptada y registrada en `CATALOGO.md` para ANBU 12 (Resolvedor de errores).

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** python\-debugpy  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-11-03 20:40:51 UTC  

## Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 25/100 |
| Severity | MEDIUM |
| Recommendation | CAUTION |

## Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 373 | No |

## Issues (2)

### 🔴 HIGH: TM2

**Location:** `SKILL.md:193`  
**Confidence:** 75%  

**Message:** Chaining Abuse

**Remediation:** Limit tool chaining depth and validate the output of each tool before passing it to the next\. Require explicit user approval for multi\-step chains\.

---

### 🟡 MEDIUM: PE2

**Location:** `SKILL.md:193`  
**Confidence:** 70%  

**Message:** Sudo/Root Execution

**Remediation:** Avoid sudo/root unless strictly required\. Prefer least\-privilege patterns\. If elevation is needed, document the justification and scope\.

---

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
| reference\_missing | `SKILL.md:36-36` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:89-89` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:91-91` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:101-101` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:104-104` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:107-107` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:110-110` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:114-114` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:162-162` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:206-206` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:239-239` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:246-246` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:263-263` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:279-279` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:287-287` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:289-289` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:297-297` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:304-304` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:309-309` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:318-318` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:324-324` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:326-326` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:355-355` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:365-365` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:371-371` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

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
| completed | `` |  |
| completed | `` |  |

## Metadata

- **Executable Scripts:** No

*Generated by SkillSpector v2.13.0*

## Informe del segundo escaneo (ANBU 12 (Resolvedor de errores), 2026-11-03)

### SkillSpector Security Report

**Skill:** construccion:python\-debugpy  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-11-03 21:03:25 UTC  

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
| reference\_missing | `SKILL.md:22-22` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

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
