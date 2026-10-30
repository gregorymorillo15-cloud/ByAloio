# Escaneo de `construccion:tdd-workflow`

- **Fuente:** ECC (`affaan-m/ECC`), versión v2.2.3 (commit c05b2d66), `skills/tdd-workflow/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 22 de 100, «con cuidado»; revisó el 0 % del texto.
- **Revisión incompleta:** SkillSpector no pudo leer todo (texto largo para su análisis). Se revisó a mano: sin texto cifrado, sin caracteres invisibles y sin órdenes ocultas. La versión adaptada tiene que salir revisada al 100 % (aduana, paso 6).
- **Avisos (1), revisados por tipo:**
  - SC2 (HIGH, 1 vez; `SKILL.md:35`): Falsa alarma. Es la lista de comandos permitidos y prohibidos, o la lista de seguridad que manda rechazar órdenes peligrosas.
- **Veredicto:** puede entrar a Gedo Mazo. Tiene avisos de nivel alto, todos falsas alarmas: según la aduana (paso 3) los revisa Gojo y Gregory aprueba antes de que entre.
- **Aprobación:** Gregory aprobó su entrada el 2026-10-30 (D-0110), con los avisos revisados en este informe.
- **Estado:** escaneada y aprobada; por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** tdd\-workflow  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 15:03:36 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 22/100 |
| Severity | MEDIUM |
| Recommendation | CAUTION |

#### Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 583 | No |

#### Issues (1)

### 🔴 HIGH: SC2

**Location:** `SKILL.md:35`  
**Confidence:** 90%  

**Message:** External Script Fetching

**Remediation:** Avoid downloading and executing remote scripts\. Use trusted packages from PyPI/npm\. If remote fetch is required, verify checksums and use HTTPS\.

---

#### Inspection Completeness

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
| obfuscated\_instruction\_text | `SKILL.md` | Obfuscated instruction text could not be fully evaluated by the deterministic layer\. |
| reference\_missing | `SKILL.md:95-95` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:98-98` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:100-100` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:101-101` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:102-102` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:114-114` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:254-254` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:255-255` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:268-268` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:298-298` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:319-319` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:324-324` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |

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
| degraded | `` |  |
| degraded | `` |  |
| completed | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| completed | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| degraded | `` |  |
| completed | `` |  |

### Limitations

- Analyzer static\_patterns\_agent\_snooping status: degraded\.
- Analyzer static\_patterns\_anti\_refusal status: degraded\.
- Analyzer static\_patterns\_deserialization status: degraded\.
- Analyzer static\_patterns\_excessive\_agency status: degraded\.
- Analyzer static\_patterns\_harmful\_content status: degraded\.
- Analyzer static\_patterns\_memory\_poisoning status: degraded\.
- Analyzer static\_patterns\_privilege\_escalation status: degraded\.
- Analyzer static\_patterns\_prompt\_injection status: degraded\.
- Analyzer static\_patterns\_rogue\_agent status: degraded\.
- Analyzer static\_patterns\_ssrf status: degraded\.
- Analyzer static\_patterns\_supply\_chain status: degraded\.
- Analyzer static\_patterns\_system\_prompt\_leakage status: degraded\.
- Analyzer static\_patterns\_tool\_misuse status: degraded\.

#### Metadata

- **Executable Scripts:** No

*Generated by SkillSpector v2.13.0*
