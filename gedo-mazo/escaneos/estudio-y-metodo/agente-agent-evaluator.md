# Escaneo de `estudio-y-metodo:agent-evaluator` (agente)

- **Fuente:** ECC (`affaan-m/ECC`), versión v2.2.3 (commit c05b2d66), agente `agents/agent-evaluator.md`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 54 de 100, «no instalar»; revisó el 100 % del texto.
- **Avisos (6), revisados por tipo:**
  - SC2 (HIGH, 4 veces; `agent-evaluator.md:34`): Falsa alarma. Es la lista de comandos permitidos y prohibidos, o la lista de seguridad que manda rechazar órdenes peligrosas.
  - AS3 (MEDIUM, 1 vez; `agent-evaluator.md:25`): Falsa alarma. Pide citar evidencia o etiquetar formularios; no espía nada.
  - EA2 (MEDIUM, 1 vez; `agent-evaluator.md:175`): Falsa alarma. Describe pasos o tablas de revisión; no da al agente poder de decidir solo.
- **Veredicto:** puede entrar a Gedo Mazo. Tiene avisos de nivel alto, todos falsas alarmas: según la aduana (paso 3) los revisa Gojo y Gregory aprueba antes de que entre.
- **Aprobación:** Gregory aprobó su entrada el 2026-10-30 (D-0110), con los avisos revisados en este informe.
- **Estado:** escaneada y aprobada; por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** unknown  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 14:48:18 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 54/100 |
| Severity | HIGH |
| Recommendation | DO NOT INSTALL |

#### Components (1)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `agent-evaluator.md` | markdown | 215 | No |

#### Issues (6)

### 🔴 HIGH: SC2

**Location:** `agent-evaluator.md:34`  
**Confidence:** 90%  

**Message:** External Script Fetching

**Remediation:** Avoid downloading and executing remote scripts\. Use trusted packages from PyPI/npm\. If remote fetch is required, verify checksums and use HTTPS\.

---

### 🔴 HIGH: SC2

**Location:** `agent-evaluator.md:34`  
**Confidence:** 90%  

**Message:** External Script Fetching

**Remediation:** Avoid downloading and executing remote scripts\. Use trusted packages from PyPI/npm\. If remote fetch is required, verify checksums and use HTTPS\.

---

### 🔴 HIGH: SC2

**Location:** `agent-evaluator.md:34`  
**Confidence:** 90%  

**Message:** External Script Fetching

**Remediation:** Avoid downloading and executing remote scripts\. Use trusted packages from PyPI/npm\. If remote fetch is required, verify checksums and use HTTPS\.

---

### 🔴 HIGH: SC2

**Location:** `agent-evaluator.md:34`  
**Confidence:** 90%  

**Message:** External Script Fetching

**Remediation:** Avoid downloading and executing remote scripts\. Use trusted packages from PyPI/npm\. If remote fetch is required, verify checksums and use HTTPS\.

---

### 🟡 MEDIUM: AS3

**Location:** `agent-evaluator.md:25`  
**Confidence:** 80%  

**Message:** Skill Enumeration

**Remediation:** Remove all code or instructions that list or read other skills' files or directories\. Skills should operate independently; cross\-skill access is a privilege escalation\.

---

### 🟡 MEDIUM: EA2

**Location:** `agent-evaluator.md:175`  
**Confidence:** 75%  

**Message:** Autonomous Decision Making

**Remediation:** Add human\-in\-the\-loop confirmation for destructive, irreversible, or high\-impact operations\. Never auto\-execute commands that modify files, send data, or alter system state\.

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
| manifest\_absent | `` | No compatible manifest was present for this analyzer\. |
| completed | `` |  |
| manifest\_absent | `` | No compatible manifest was present for this analyzer\. |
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
