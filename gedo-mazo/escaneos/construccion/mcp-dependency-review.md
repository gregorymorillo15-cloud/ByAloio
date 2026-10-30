# Escaneo de `construccion:mcp-dependency-review`

- **Fuente:** ECC (`affaan-m/ECC`), commit 159e3899 del 2026-10-16 (salió después de la v2.2.3), `.agents/skills/mcp-dependency-review/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 12 de 100, «con cuidado»; revisó el 100 % del texto.
- **Avisos (4), revisados por tipo:**
  - RP1 (MEDIUM, 3 veces; `SKILL.md:56`, `SKILL.md:87`, `SKILL.md:89`): **Aviso real (menor).** Un ejemplo ejecuta una herramienta con `npx` sin fijar la versión: si esa herramienta fuera atacada, se bajaría la versión mala. Al adaptarla se fija la versión o se quita (regla de versiones fijas).
  - TM1 (LOW, 1 vez; `SKILL.md:89`): Falsa alarma. Muestra comandos delicados (borrar, forzar una subida, rutas de un programa) como ejemplo o como lo que no se debe hacer.
- **Veredicto:** puede entrar a Gedo Mazo. Su único aviso real (versiones sin fijar) se corrige al adaptarla. Ningún aviso es de nivel alto.
- **Estado:** escaneada; por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** mcp\-dependency\-review  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 15:01:33 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 12/100 |
| Severity | LOW |
| Recommendation | CAUTION |

#### Components (2)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 176 | No |
| `agents/openai.yaml` | yaml | 7 | No |

#### Issues (4)

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:56`  
**Confidence:** 65%  

**Message:** MCP server referenced without pinned version: 'uvx package'\.

**Remediation:** Pin the version: uvx package\-name==1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:87`  
**Confidence:** 70%  

**Message:** MCP server referenced without pinned version: 'npx \-\-package ecc\-universal'\.

**Remediation:** Pin the version: npx @scope/server@1\.2\.3

---

### 🟡 MEDIUM: RP1

**Location:** `SKILL.md:89`  
**Confidence:** 75%  

**Message:** Docker image referenced without tag or digest: 'docker run \-\-rm'\.

**Remediation:** Pin the image: image:tag or image@sha256:abc123

---

### 🟢 LOW: TM1

**Location:** `SKILL.md:89`  
**Confidence:** 15%  

**Message:** Tool Parameter Abuse

**Remediation:** Validate all tool parameters against an allowlist\. Reject dangerous parameter values \(shell=True, \-\-force, \-rf /\) and use safe defaults\.

---

#### Inspection Completeness

| Metric | Value |
|--------|-------|
| Execution | successful |
| Status | partial |
| Coverage | 100\.0% |
| Fully inspected | 2 |
| Partially inspected | 0 |
| Entirely uninspected | 0 |

### Ledger Exceptions

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| reference\_missing | `SKILL.md:16-16` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:73-73` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:74-74` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:75-75` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:76-76` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:77-77` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:78-78` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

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
