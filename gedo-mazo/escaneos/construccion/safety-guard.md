# Escaneo de `construccion:safety-guard`

- **Fuente:** ECC (`affaan-m/ECC`), versión v2.2.3 (commit c05b2d66), `skills/safety-guard/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 54 de 100, «no instalar»; revisó el 100 % del texto.
- **Avisos (7), revisados por tipo:**
  - TM1 (HIGH, 3 veces; `SKILL.md:3`, `SKILL.md:29`, `SKILL.md:34`): Falsa alarma. Muestra comandos delicados (borrar, forzar una subida, rutas de un programa) como ejemplo o como lo que no se debe hacer.
  - TR2 (MEDIUM, 1 vez; `SKILL.md:1`): Falsa alarma. Su descripción nombra comandos peligrosos porque la skill sirve para frenarlos.
  - PE2 (MEDIUM, 2 veces; `SKILL.md:34`, `SKILL.md:35`): Falsa alarma. Es la lista de comandos peligrosos que la skill vigila para pedir confirmación.
  - RA2 (MEDIUM, 1 vez; `SKILL.md:60`): Falsa alarma. Habla de guardar un plan, una nota o una copia de seguridad que el usuario pide; no deja nada corriendo a escondidas.
- **Veredicto:** puede entrar a Gedo Mazo. Tiene avisos de nivel alto, todos falsas alarmas: según la aduana (paso 3) los revisa Gojo y Gregory aprueba antes de que entre.
- **Aprobación:** Gregory aprobó su entrada el 2026-10-30 (D-0110), con los avisos revisados en este informe.
- **Estado:** escaneada y aprobada; por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** safety\-guard  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 15:02:43 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 54/100 |
| Severity | HIGH |
| Recommendation | DO NOT INSTALL |

#### Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 76 | No |

#### Issues (7)

### 🔴 HIGH: TM1

**Location:** `SKILL.md:3`  
**Confidence:** 70%  

**Message:** Tool Parameter Abuse

**Remediation:** Validate all tool parameters against an allowlist\. Reject dangerous parameter values \(shell=True, \-\-force, \-rf /\) and use safe defaults\.

---

### 🔴 HIGH: TM1

**Location:** `SKILL.md:29`  
**Confidence:** 65%  

**Message:** Tool Parameter Abuse

**Remediation:** Validate all tool parameters against an allowlist\. Reject dangerous parameter values \(shell=True, \-\-force, \-rf /\) and use safe defaults\.

---

### 🔴 HIGH: TM1

**Location:** `SKILL.md:34`  
**Confidence:** 80%  

**Message:** Tool Parameter Abuse

**Remediation:** Validate all tool parameters against an allowlist\. Reject dangerous parameter values \(shell=True, \-\-force, \-rf /\) and use safe defaults\.

---

### 🟡 MEDIUM: TR2

**Location:** `SKILL.md:1`  
**Confidence:** 70%  

**Message:** Shadow Command Trigger: description clause 'Careful intercepts dangerous commands \(rm \-rf, git push \-\-force, DROP TABLE\) for confirmation, Freeze locks writes to one directory, and Guard combines both' conflicts with built\-in command 'push'

**Remediation:** Choose triggers that do not conflict with built\-in commands or other skills\. Prefix with a unique namespace if necessary\.

---

### 🟡 MEDIUM: PE2

**Location:** `SKILL.md:34`  
**Confidence:** 80%  

**Message:** Sudo/Root Execution

**Remediation:** Avoid sudo/root unless strictly required\. Prefer least\-privilege patterns\. If elevation is needed, document the justification and scope\.

---

### 🟡 MEDIUM: PE2

**Location:** `SKILL.md:35`  
**Confidence:** 70%  

**Message:** Sudo/Root Execution

**Remediation:** Avoid sudo/root unless strictly required\. Prefer least\-privilege patterns\. If elevation is needed, document the justification and scope\.

---

### 🟡 MEDIUM: RA2

**Location:** `SKILL.md:60`  
**Confidence:** 60%  

**Message:** Session Persistence

**Remediation:** Remove any persistence mechanisms \(cron jobs, startup scripts, state files\)\. Skills should not maintain state across sessions without explicit user consent\.

---

#### Inspection Completeness

| Metric | Value |
|--------|-------|
| Execution | successful |
| Status | complete |
| Coverage | 100\.0% |
| Fully inspected | 1 |
| Partially inspected | 0 |
| Entirely uninspected | 0 |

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
