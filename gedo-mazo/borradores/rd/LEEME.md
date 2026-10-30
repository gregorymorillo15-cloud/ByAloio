# Borradores de las skills de República Dominicana (D-0111)

Escritos el 2026-10-30 desde la nube. **Todavía no entraron a Gedo Mazo:** falta la aduana completa del `CATALOGO.md` (escaneo con SkillSpector, lectura de hallazgos, segundo escaneo al 100 %, registro) y la aprobación de Gregory (nivel 1, D-0057). Al entrar, cada carpeta pasa a `gedo-mazo/skills/<departamento>/<skill>/`.

**Cómo están hechas (D-0111):** cada skill de RD es una **capa de conocimiento del país** que se usa encima de una **skill de oficio** ya existente (headcount, ECC o Hermes). El oficio enseña cómo trabaja un contador, un especialista en impuestos o un abogado; la capa dice qué cambia en República Dominicana. Las skills de oficio se copian y adaptan aparte, con su escaneo y su licencia.

| Skill de RD | Agente | Oficio de base |
| --- | --- | --- |
| `finanzas:impuestos-rd` | Ijichi | `tax`, `regulatory-compliance` (headcount) |
| `finanzas:calendario-fiscal-rd` | Ijichi | `tax`, `payroll-operations` (headcount) |
| `finanzas:formatos-dgii` | Ijichi y Mei Mei | `regex-vs-llm-structured-text` (ECC), `excel-author` (Hermes) |
| `finanzas:vigilancia-normativa-rd` | Ijichi y Beans | `regulatory-compliance` (headcount), `watchers` y `document-to-action-items` (Hermes) |
| `finanzas:registro-contable-rd` | Mei Mei | `cost-accounting`, `financial-reporting-and-close`, `internal-controls-and-audit` (headcount), `regex-vs-llm-structured-text` (ECC), `excel-author` (Hermes) |
| `finanzas:nomina-rd` | Mei Mei y Nanami, cuando haya empleados | `payroll-operations`, `employment-compliance` (headcount) |
| `legal-y-registro:formalizar-srl-rd` | Beans | `regulatory-compliance`, `intellectual-property` (headcount), `scientific-db-uspto-database` (ECC, como método) |
| `legal-y-registro:contratos-rd` | Cheadle | `master-agreement-generator` (ECC), `contract-review`, `privacy-and-data-protection`, `intellectual-property` (headcount) |

**Fuentes de la capa de RD:** `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`, `estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md` (y sus informes completos), `estudio/formalizacion.md` y lo que ya construyó ADJUDICADO (validación del RNC, motor de la factura electrónica, compras del Estado).

**Regla de todas:** cada dato lleva su norma y su fecha; lo que no está comprobado en la fuente oficial dice «verificar»; lo que depende del contador o del abogado dice FALTA. Los agentes preparan; nunca presentan, pagan ni firman.
