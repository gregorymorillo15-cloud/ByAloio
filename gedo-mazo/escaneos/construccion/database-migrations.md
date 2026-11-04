# Escaneo de `construccion:database-migrations`

- **Fuente:** ECC (`affaan-m/ECC`), versión v2.2.3 (commit c05b2d66), `skills/database-migrations/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 12 de 100, «con cuidado»; revisó el 100 % del texto.
- **Avisos (8), revisados por tipo:**
  - RP1 (MEDIUM, 8 veces; `SKILL.md:134`, `SKILL.md:137`, `SKILL.md:140` y más): **Aviso real (menor).** Un ejemplo ejecuta una herramienta con `npx` sin fijar la versión: si esa herramienta fuera atacada, se bajaría la versión mala. Al adaptarla se fija la versión o se quita (regla de versiones fijas).
- **Veredicto:** puede entrar a Gedo Mazo. Su único aviso real (versiones sin fijar) se corrige al adaptarla. Ningún aviso es de nivel alto.
- **Segundo escaneo (versión adaptada para ANBU 8 (Revisor de base de datos), 2026-11-03):** revisión fija de SkillSpector 2.13.0, sin IA; riesgo 0 de 100, sin avisos; revisó el 100 % del texto. Entra a Gedo Mazo.
- **Estado:** adaptada y registrada en `CATALOGO.md` para ANBU 8 (Revisor de base de datos).

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** database\-migrations  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 14:50:57 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 12/100 |
| Severity | LOW |
| Recommendation | CAUTION |

#### Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 430 | No |

#### Issues (8)

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:134`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:137`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:140`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:143`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:169`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:184`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx drizzle\-kit'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:187`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx drizzle\-kit'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:190`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx drizzle\-kit'\.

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
| reference\_missing | `SKILL.md:128-128` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:173-173` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:178-178` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:208-208` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:232-232` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:270-270` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:383-383` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:387-387` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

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

## Informe del segundo escaneo (ANBU 8 (Revisor de base de datos), 2026-11-03)

### SkillSpector Security Report

**Skill:** construccion:database\-migrations  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-11-03 21:03:17 UTC  

## Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 0/100 |
| Severity | LOW |
| Recommendation | CAUTION |

## Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 57 | No |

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
