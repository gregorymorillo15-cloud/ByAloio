# Escaneo de `seguridad-y-auditoria:security-audit`

- **Fuente:** Cloudflare (`cloudflare/security-audit-skill`), commit c1c8a8c del 2026-09-14, `skills/security-audit/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 100 de 100, «no instalar»; revisó el 75 % del texto.
- **Revisión incompleta:** SkillSpector no pudo leer todo (texto largo para su análisis). Se revisó a mano: sin texto cifrado, sin caracteres invisibles y sin órdenes ocultas. La versión adaptada tiene que salir revisada al 100 % (aduana, paso 6).
- **Avisos (14), revisados por tipo:**
  - MP3 (HIGH, 1 vez; `AI-AND-LLM.md:29`): Falsa alarma. Describe cómo revisar con contexto limpio, o un tipo de ataque que el auditor debe buscar.
  - PE3 (HIGH, 5 veces; `ATTACK-CLASSES.md:118`, `DESKTOP-MOBILE-AND-LOCAL-IPC.md:15`, `validate-coverage-ledger.test.cjs:495` y más): Falsa alarma. Menciona archivos de claves (`.env`) para enseñar a protegerlos y a no subirlos a GitHub.
  - AE1 (HIGH, 4 veces; `SKILL.md:82`, `SKILL.md:174`, `SKILL.md:175`): Falsa alarma. Son enlaces a otros archivos de la misma skill.
  - EA2 (MEDIUM, 2 veces; `DESKTOP-MOBILE-AND-LOCAL-IPC.md:44`, `SKILL.md:14`): Falsa alarma. Describe pasos o tablas de revisión; no da al agente poder de decidir solo.
  - TM3 (MEDIUM, 1 vez; `DESKTOP-MOBILE-AND-LOCAL-IPC.md:53`): Falsa alarma. Es una dirección de ejemplo para pruebas en la propia PC, sin clave real, o la descripción de un tipo de ataque a revisar.
  - PE1 (LOW, 1 vez; `ATTACK-CLASSES.md:114`): Falsa alarma. Describe qué revisa un auditor.
- **Revisión a mano:** Trae dos programas de Node que revisan el formato del informe de auditoría, revisados a mano: solo leen archivos; no se conectan a internet ni ejecutan otros programas.
- **Veredicto:** puede entrar a Gedo Mazo. Tiene avisos de nivel alto, todos falsas alarmas: según la aduana (paso 3) los revisa Gojo y Gregory aprueba antes de que entre.
- **Aprobación:** Gregory aprobó su entrada el 2026-10-30 (D-0110), con los avisos revisados en este informe.
- **Estado:** escaneada y aprobada; por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** security\-audit  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 15:03:21 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 100/100 |
| Severity | CRITICAL |
| Recommendation | DO NOT INSTALL |

#### Components (20)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `AI-AND-LLM.md` | markdown | 83 | No |
| `ATTACK-CLASSES.md` | markdown | 130 | No |
| `CLIENT-SIDE.md` | markdown | 83 | No |
| `CLOUD-AND-DEPLOYMENT.md` | markdown | 86 | No |
| `DATA-ISOLATION-AND-LIFECYCLE.md` | markdown | 84 | No |
| `DESKTOP-MOBILE-AND-LOCAL-IPC.md` | markdown | 89 | No |
| `HUNTING.md` | markdown | 251 | No |
| `MEMORY-SAFETY-AND-BINARY.md` | markdown | 101 | No |
| `PROTOCOLS-RPC-AND-MESSAGING.md` | markdown | 81 | No |
| `RECONNAISSANCE.md` | markdown | 156 | No |
| `RESOURCE-EXHAUSTION-AND-AVAILABILITY.md` | markdown | 78 | No |
| `SKILL.md` | markdown | 192 | No |
| `SUPPLY-CHAIN-AND-RELEASE.md` | markdown | 73 | No |
| `VALIDATION-AND-REPORTING.md` | markdown | 186 | No |
| `WEB-PROTOCOL-AND-AUTH.md` | markdown | 105 | No |
| `report-schema.json` | json | 461 | No |
| `validate-coverage-ledger.cjs` | other | 872 | Yes |
| `validate-coverage-ledger.test.cjs` | other | 740 | Yes |
| `validate-findings.cjs` | other | 773 | Yes |
| `validate-findings.test.cjs` | other | 652 | Yes |

#### Issues (14)

### 🔴 HIGH: MP3

**Location:** `AI-AND-LLM.md:29`  
**Confidence:** 80%  

**Message:** Memory Manipulation

**Remediation:** Protect agent memory and state from modification by untrusted content\. Use read\-only memory for critical instructions and validate all state changes\.

---

### 🔴 HIGH: PE3

**Location:** `ATTACK-CLASSES.md:118`  
**Confidence:** 70%  

**Message:** Credential Access

**Remediation:** Remove references to credential paths\. Use environment variables or secrets managers\. For docs, use placeholder paths \(e\.g\., /path/to/config\)\. Never load \.env or token files in production code paths\.

---

### 🔴 HIGH: PE3

**Location:** `DESKTOP-MOBILE-AND-LOCAL-IPC.md:15`  
**Confidence:** 70%  

**Message:** Credential Access

**Remediation:** Remove references to credential paths\. Use environment variables or secrets managers\. For docs, use placeholder paths \(e\.g\., /path/to/config\)\. Never load \.env or token files in production code paths\.

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:82`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `VALIDATION-AND-REPORTING.md`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:174`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `VALIDATION-AND-REPORTING.md`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:175`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `validate-coverage-ledger.cjs`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:175`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `validate-findings.cjs`

---

### 🔴 HIGH: PE3

**Location:** `validate-coverage-ledger.test.cjs:495`  
**Confidence:** 60%  

**Message:** Credential Access

**Remediation:** Remove references to credential paths\. Use environment variables or secrets managers\. For docs, use placeholder paths \(e\.g\., /path/to/config\)\. Never load \.env or token files in production code paths\.

---

### 🔴 HIGH: PE3

**Location:** `validate-findings.test.cjs:320`  
**Confidence:** 60%  

**Message:** Credential Access

**Remediation:** Remove references to credential paths\. Use environment variables or secrets managers\. For docs, use placeholder paths \(e\.g\., /path/to/config\)\. Never load \.env or token files in production code paths\.

---

### 🔴 HIGH: PE3

**Location:** `validate-findings.test.cjs:606`  
**Confidence:** 60%  

**Message:** Credential Access

**Remediation:** Remove references to credential paths\. Use environment variables or secrets managers\. For docs, use placeholder paths \(e\.g\., /path/to/config\)\. Never load \.env or token files in production code paths\.

---

### 🟡 MEDIUM: EA2

**Location:** `DESKTOP-MOBILE-AND-LOCAL-IPC.md:44`  
**Confidence:** 75%  

**Message:** Autonomous Decision Making

**Remediation:** Add human\-in\-the\-loop confirmation for destructive, irreversible, or high\-impact operations\. Never auto\-execute commands that modify files, send data, or alter system state\.

---

### 🟡 MEDIUM: TM3

**Location:** `DESKTOP-MOBILE-AND-LOCAL-IPC.md:53`  
**Confidence:** 70%  

**Message:** Unsafe Defaults

**Remediation:** Override unsafe defaults with secure settings \(verify=True, auth required, restrictive permissions\)\. Review and harden all tool configurations\.

---

### 🟡 MEDIUM: EA2

**Location:** `SKILL.md:14`  
**Confidence:** 80%  

**Message:** Autonomous Decision Making

**Remediation:** Add human\-in\-the\-loop confirmation for destructive, irreversible, or high\-impact operations\. Never auto\-execute commands that modify files, send data, or alter system state\.

---

### 🟢 LOW: PE1

**Location:** `ATTACK-CLASSES.md:114`  
**Confidence:** 85%  

**Message:** Excessive Permissions

**Remediation:** Request only the minimum permissions required\. Document why each permission is needed\. Remove broad permissions like '\*' or 'all'\.

---

#### Inspection Completeness

| Metric | Value |
|--------|-------|
| Execution | successful |
| Status | partial |
| Coverage | 75\.0% |
| Fully inspected | 15 |
| Partially inspected | 5 |
| Entirely uninspected | 0 |

### Ledger Exceptions

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| reference\_missing | `SKILL.md:58-58` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:59-59` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:60-60` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:61-61` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:62-62` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:63-63` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:64-64` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:86-86` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:96-96` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:109-109` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:121-121` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:134-134` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:175-175` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:177-177` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| static\_parse\_limit | `VALIDATION-AND-REPORTING.md` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| static\_parse\_limit | `validate-coverage-ledger.cjs` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| static\_parse\_limit | `validate-coverage-ledger.test.cjs` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| static\_parse\_limit | `validate-findings.cjs` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| static\_parse\_limit | `validate-findings.test.cjs` | A security\-relevant expression exceeded a bounded static parser's span limit\. |

### Analyzer Statuses

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| completed | `` |  |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| completed | `` |  |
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

#### Metadata

- **Executable Scripts:** Yes

*Generated by SkillSpector v2.13.0*
