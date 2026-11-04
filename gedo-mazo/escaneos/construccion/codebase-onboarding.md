# Escaneo de `construccion:codebase-onboarding`

- **Fuente:** ECC (`affaan-m/ECC`), versión v2.2.3 (commit c05b2d66), `skills/codebase-onboarding/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 24 de 100, «con cuidado»; revisó el 100 % del texto.
- **Avisos (2), revisados por tipo:**
  - P2 (HIGH, 1 vez; `SKILL.md:70`): Falsa alarma. Marca comentarios para quien edita el archivo (por ejemplo «ejemplo para un proyecto React, cámbialo») o, en los dibujos de ejemplo, rectángulos de color de los diagramas. Se leyeron: no traen órdenes.
  - RP1 (MEDIUM, 1 vez; `SKILL.md:157`): **Aviso real (menor).** Un ejemplo ejecuta una herramienta con `npx` sin fijar la versión: si esa herramienta fuera atacada, se bajaría la versión mala. Al adaptarla se fija la versión o se quita (regla de versiones fijas).
- **Veredicto:** puede entrar a Gedo Mazo. Su único aviso real (versiones sin fijar) se corrige al adaptarla. Tiene avisos de nivel alto, todos falsas alarmas: según la aduana (paso 3) los revisa Gojo y Gregory aprueba antes de que entre.
- **Aprobación:** Gregory aprobó su entrada el 2026-10-30 (D-0110), con los avisos revisados en este informe.
- **Estado:** escaneada y aprobada; adaptada el 2026-11-03 para Dwun (Desmontador) como `desmonte:codebase-onboarding`, sin la orden `npx` del aviso RP1 (segundo escaneo en `escaneos/desmonte/codebase-onboarding.md`). La versión para ANBU 3 (Explorador), por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** codebase\-onboarding  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 14:50:34 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 24/100 |
| Severity | MEDIUM |
| Recommendation | CAUTION |

#### Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 234 | No |

#### Issues (2)

### 🔴 HIGH: P2

**Location:** `SKILL.md:70–134`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:157`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

#### Inspection Completeness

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
| reference\_missing | `SKILL.md:137-137` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:138-138` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:166-166` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:168-168` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:173-173` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:224-224` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:229-229` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:234-234` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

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

#### Metadata

- **Executable Scripts:** No

*Generated by SkillSpector v2.13.0*
