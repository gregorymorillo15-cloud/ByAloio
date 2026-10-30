# Escaneo de `construccion:prisma-patterns`

- **Fuente:** ECC (`affaan-m/ECC`), versión v2.2.3 (commit c05b2d66), `skills/prisma-patterns/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 27 de 100, «con cuidado»; revisó el 100 % del texto.
- **Avisos (9), revisados por tipo:**
  - PE3 (HIGH, 1 vez; `SKILL.md:237`): Falsa alarma. Menciona archivos de claves (`.env`) para enseñar a protegerlos y a no subirlos a GitHub.
  - RP1 (MEDIUM, 8 veces; `SKILL.md:15`, `SKILL.md:305`, `SKILL.md:308` y más): **Aviso real (menor).** Un ejemplo ejecuta una herramienta con `npx` sin fijar la versión: si esa herramienta fuera atacada, se bajaría la versión mala. Al adaptarla se fija la versión o se quita (regla de versiones fijas).
- **Veredicto:** puede entrar a Gedo Mazo. Su único aviso real (versiones sin fijar) se corrige al adaptarla. Tiene avisos de nivel alto, todos falsas alarmas: según la aduana (paso 3) los revisa Gojo y Gregory aprueba antes de que entre.
- **Aprobación:** Gregory aprobó su entrada el 2026-10-30 (D-0110), con los avisos revisados en este informe.
- **Estado:** escaneada y aprobada; por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** prisma\-patterns  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 15:01:57 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 27/100 |
| Severity | MEDIUM |
| Recommendation | CAUTION |

#### Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 401 | No |

#### Issues (9)

### 🔴 HIGH: PE3

**Location:** `SKILL.md:237`  
**Confidence:** 60%  

**Message:** Credential Access

**Remediation:** Remove references to credential paths\. Use environment variables or secrets managers\. For docs, use placeholder paths \(e\.g\., /path/to/config\)\. Never load \.env or token files in production code paths\.

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:15`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:305`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:308`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:311`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:327`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:328`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:338`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx prisma'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:339`  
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
| reference\_missing | `SKILL.md:21-21` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:127-127` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:312-312` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:313-313` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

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
