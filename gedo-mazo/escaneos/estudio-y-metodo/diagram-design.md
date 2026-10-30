# Escaneo de `estudio-y-metodo:diagram-design`

- **Fuente:** Diagram Design (`cathrynlavery/diagram-design`), commit b46c970 del 2026-10-16, `skills/diagram-design/`.
- **Fecha:** 2026-10-30, revisión fija de SkillSpector 2.13.0, sin IA (D-0109).
- **Resultado de SkillSpector:** riesgo 100 de 100, «no instalar»; revisó el 97.6 % del texto.
- **Revisión incompleta:** SkillSpector no pudo leer todo (texto largo para su análisis). Se revisó a mano: sin texto cifrado, sin caracteres invisibles y sin órdenes ocultas. La versión adaptada tiene que salir revisada al 100 % (aduana, paso 6).
- **Avisos (105), revisados por tipo:**
  - AE1 (HIGH, 7 veces; `SKILL.md:29`, `SKILL.md:172`, `SKILL.md:115` y más): Falsa alarma. Son enlaces a otros archivos de la misma skill.
  - P2 (HIGH, 88 veces; `assets/example-architecture-containment-dark.html:78`, `assets/example-architecture-containment-full.html:72`, `assets/example-architecture-containment.html:78` y más): Falsa alarma. Marca comentarios para quien edita el archivo (por ejemplo «ejemplo para un proyecto React, cámbialo») o, en los dibujos de ejemplo, rectángulos de color de los diagramas. Se leyeron: no traen órdenes.
  - AR2 (HIGH, 4 veces; `assets/example-journey-dark.html:119`, `assets/example-journey-full.html:93`, `assets/example-journey.html:119` y más): Falsa alarma. Son reglas de «no hacer» de la propia skill (por ejemplo, una pregunta a la vez).
  - PE3 (HIGH, 1 vez; `assets/example-sequence-oauth-full.html:318`): Falsa alarma. Menciona archivos de claves (`.env`) para enseñar a protegerlos y a no subirlos a GitHub.
  - LP3 (MEDIUM, 1 vez; `SKILL.md:1`): Aviso de forma: la skill no declara permisos porque no es una conexión con herramientas (MCP).
  - OH3 (MEDIUM, 1 vez; `references/export-registry.md:60`): Falsa alarma. Describe cómo leer un diagrama; el tamaño lo limita quien la usa.
  - RA2 (MEDIUM, 2 veces; `references/onboarding.md:172`, `references/profiles.md:47`): Falsa alarma. Habla de guardar un plan, una nota o una copia de seguridad que el usuario pide; no deja nada corriendo a escondidas.
  - EA2 (MEDIUM, 1 vez; `references/output-spec.md:200`): Falsa alarma. Describe pasos o tablas de revisión; no da al agente poder de decidir solo.
- **Revisión a mano:** Trae 217 dibujos de ejemplo y seis programas en Python, revisados a mano: solo leen y escriben archivos de la PC. Uno (`export_png.py`) necesita instalar un navegador automático (Playwright): no se copia mientras no haga falta. Sus diagramas piden la letra a Google Fonts: al adaptarla se cambia por letras del sistema, para que no se conecten a nadie. Los dos pedazos de código de sus páginas solo mueven la animación y la galería.
- **Veredicto:** puede entrar a Gedo Mazo. Tiene avisos de nivel alto, todos falsas alarmas: según la aduana (paso 3) los revisa Gojo y Gregory aprueba antes de que entre.
- **Aprobación:** Gregory aprobó su entrada el 2026-10-30 (D-0110), con los avisos revisados en este informe.
- **Estado:** escaneada y aprobada; por adaptar.

## Informe original de SkillSpector

### SkillSpector Security Report

**Skill:** diagram\-design  
**Source:** ver «Fuente» arriba  
**Scanned:** 2026-10-30 15:00:15 UTC  

#### Risk Assessment

| Metric | Value |
|--------|-------|
| Score | 100/100 |
| Severity | CRITICAL |
| Recommendation | DO NOT INSTALL |

#### Components (287)

| File | Type | Lines | Executable |
|------|------|-------|------------|
| `SKILL.md` | markdown | 394 | No |
| `assets/example-architecture-containment-dark.html` | other | 205 | No |
| `assets/example-architecture-containment-full.html` | other | 224 | No |
| `assets/example-architecture-containment.html` | other | 205 | No |
| `assets/example-architecture-dark.html` | other | 182 | No |
| `assets/example-architecture-delta-dark.html` | other | 193 | No |
| `assets/example-architecture-delta-full.html` | other | 210 | No |
| `assets/example-architecture-delta.html` | other | 193 | No |
| `assets/example-architecture-full.html` | other | 194 | No |
| `assets/example-architecture.html` | other | 183 | No |
| `assets/example-axonometric-plan-campus-animated.html` | other | 442 | No |
| `assets/example-axonometric-plan-campus-dark.html` | other | 108 | No |
| `assets/example-axonometric-plan-campus-full.html` | other | 107 | No |
| `assets/example-axonometric-plan-campus.html` | other | 108 | No |
| `assets/example-axonometric-plan-coffee-shop-animated.html` | other | 448 | No |
| `assets/example-axonometric-plan-coffee-shop-dark.html` | other | 121 | No |
| `assets/example-axonometric-plan-coffee-shop-full.html` | other | 120 | No |
| `assets/example-axonometric-plan-coffee-shop.html` | other | 121 | No |
| `assets/example-axonometric-plan-dark.html` | other | 114 | No |
| `assets/example-axonometric-plan-full.html` | other | 113 | No |
| `assets/example-axonometric-plan-warehouse-animated.html` | other | 448 | No |
| `assets/example-axonometric-plan-warehouse-dark.html` | other | 127 | No |
| `assets/example-axonometric-plan-warehouse-full.html` | other | 126 | No |
| `assets/example-axonometric-plan-warehouse.html` | other | 127 | No |
| `assets/example-axonometric-plan.html` | other | 114 | No |
| `assets/example-bar-dark.html` | other | 129 | No |
| `assets/example-bar-full.html` | other | 105 | No |
| `assets/example-bar.html` | other | 129 | No |
| `assets/example-beeswarm-dark.html` | other | 384 | No |
| `assets/example-beeswarm-full.html` | other | 416 | No |
| `assets/example-beeswarm.html` | other | 384 | No |
| `assets/example-bubble-dark.html` | other | 147 | No |
| `assets/example-bubble-full.html` | other | 177 | No |
| `assets/example-bubble.html` | other | 147 | No |
| `assets/example-bump-dark.html` | other | 142 | No |
| `assets/example-bump-full.html` | other | 172 | No |
| `assets/example-bump.html` | other | 142 | No |
| `assets/example-data-flow-dark.html` | other | 143 | No |
| `assets/example-data-flow-full.html` | other | 185 | No |
| `assets/example-data-flow.html` | other | 143 | No |
| `assets/example-datalake-dark.html` | other | 243 | No |
| `assets/example-datalake-full.html` | other | 248 | No |
| `assets/example-datalake.html` | other | 269 | No |
| `assets/example-db-schema-dark.html` | other | 302 | No |
| `assets/example-db-schema-full.html` | other | 305 | No |
| `assets/example-db-schema.html` | other | 302 | No |
| `assets/example-dependency-dark.html` | other | 224 | No |
| `assets/example-dependency-full.html` | other | 227 | No |
| `assets/example-dependency.html` | other | 224 | No |
| `assets/example-deployment-dark.html` | other | 190 | No |
| `assets/example-deployment-full.html` | other | 202 | No |
| `assets/example-deployment.html` | other | 190 | No |
| `assets/example-dp-integration-dark.html` | other | 80 | No |
| `assets/example-dp-integration-full.html` | other | 90 | No |
| `assets/example-dp-integration.html` | other | 80 | No |
| `assets/example-dp-security-matrix-dark.html` | other | 31 | No |
| `assets/example-dp-security-matrix-full.html` | other | 32 | No |
| `assets/example-dp-security-matrix.html` | other | 88 | No |
| `assets/example-er-dark.html` | other | 202 | No |
| `assets/example-er-full.html` | other | 205 | No |
| `assets/example-er.html` | other | 202 | No |
| `assets/example-exploded-ai-stack-animated.html` | other | 438 | No |
| `assets/example-exploded-ai-stack-dark.html` | other | 85 | No |
| `assets/example-exploded-ai-stack-full.html` | other | 84 | No |
| `assets/example-exploded-ai-stack.html` | other | 85 | No |
| `assets/example-exploded-dark.html` | other | 83 | No |
| `assets/example-exploded-full.html` | other | 82 | No |
| `assets/example-exploded-keyboard-animated.html` | other | 437 | No |
| `assets/example-exploded-keyboard-dark.html` | other | 84 | No |
| `assets/example-exploded-keyboard-full.html` | other | 83 | No |
| `assets/example-exploded-keyboard.html` | other | 84 | No |
| `assets/example-exploded-phone-animated.html` | other | 436 | No |
| `assets/example-exploded-phone-dark.html` | other | 83 | No |
| `assets/example-exploded-phone-full.html` | other | 82 | No |
| `assets/example-exploded-phone.html` | other | 83 | No |
| `assets/example-exploded-unboxing-animated.html` | other | 437 | No |
| `assets/example-exploded-unboxing-dark.html` | other | 84 | No |
| `assets/example-exploded-unboxing-full.html` | other | 83 | No |
| `assets/example-exploded-unboxing.html` | other | 84 | No |
| `assets/example-exploded.html` | other | 83 | No |
| `assets/example-fishbone-dark.html` | other | 152 | No |
| `assets/example-fishbone-full.html` | other | 146 | No |
| `assets/example-fishbone.html` | other | 152 | No |
| `assets/example-flowchart-dark.html` | other | 163 | No |
| `assets/example-flowchart-full.html` | other | 160 | No |
| `assets/example-flowchart.html` | other | 163 | No |
| `assets/example-gantt-dark.html` | other | 137 | No |
| `assets/example-gantt-full.html` | other | 127 | No |
| `assets/example-gantt.html` | other | 137 | No |
| `assets/example-heatmap-dark.html` | other | 224 | No |
| `assets/example-heatmap-full.html` | other | 270 | No |
| `assets/example-heatmap.html` | other | 224 | No |
| `assets/example-high-level-dark.html` | other | 251 | No |
| `assets/example-high-level-full.html` | other | 247 | No |
| `assets/example-high-level-vertical-dark.html` | other | 274 | No |
| `assets/example-high-level-vertical-full.html` | other | 252 | No |
| `assets/example-high-level-vertical.html` | other | 325 | No |
| `assets/example-high-level.html` | other | 301 | No |
| `assets/example-import-drawio.html` | other | 185 | No |
| `assets/example-import-excalidraw.html` | other | 70 | No |
| `assets/example-import-mermaid.html` | other | 70 | No |
| `assets/example-it-state-dark.html` | other | 90 | No |
| `assets/example-it-state-full.html` | other | 69 | No |
| `assets/example-it-state.html` | other | 128 | No |
| `assets/example-journey-dark.html` | other | 148 | No |
| `assets/example-journey-full.html` | other | 142 | No |
| `assets/example-journey.html` | other | 148 | No |
| `assets/example-kanban-dark.html` | other | 174 | No |
| `assets/example-kanban-full.html` | other | 178 | No |
| `assets/example-kanban.html` | other | 174 | No |
| `assets/example-layers-dark.html` | other | 123 | No |
| `assets/example-layers-full.html` | other | 126 | No |
| `assets/example-layers.html` | other | 123 | No |
| `assets/example-line-dark.html` | other | 111 | No |
| `assets/example-line-full.html` | other | 105 | No |
| `assets/example-line.html` | other | 111 | No |
| `assets/example-loop-dark.html` | other | 100 | No |
| `assets/example-loop-full.html` | other | 137 | No |
| `assets/example-loop-terminal.html` | other | 347 | No |
| `assets/example-loop.html` | other | 100 | No |
| `assets/example-marimekko-dark.html` | other | 148 | No |
| `assets/example-marimekko-full.html` | other | 172 | No |
| `assets/example-marimekko.html` | other | 148 | No |
| `assets/example-medallion-dark.html` | other | 159 | No |
| `assets/example-medallion-full.html` | other | 201 | No |
| `assets/example-medallion.html` | other | 159 | No |
| `assets/example-nested-dark.html` | other | 132 | No |
| `assets/example-nested-full.html` | other | 135 | No |
| `assets/example-nested.html` | other | 136 | No |
| `assets/example-org-chart-dark.html` | other | 45 | No |
| `assets/example-org-chart-full.html` | other | 45 | No |
| `assets/example-org-chart.html` | other | 45 | No |
| `assets/example-paved-road-animated.html` | other | 546 | No |
| `assets/example-polar-dark.html` | other | 116 | No |
| `assets/example-polar-full.html` | other | 147 | No |
| `assets/example-polar.html` | other | 116 | No |
| `assets/example-policy-trace-animated.html` | other | 490 | No |
| `assets/example-process-dark.html` | other | 64 | No |
| `assets/example-process-full.html` | other | 74 | No |
| `assets/example-process.html` | other | 64 | No |
| `assets/example-pyramid-dark.html` | other | 119 | No |
| `assets/example-pyramid-full.html` | other | 122 | No |
| `assets/example-pyramid.html` | other | 119 | No |
| `assets/example-quadrant-consultant.html` | other | 166 | No |
| `assets/example-quadrant-dark.html` | other | 135 | No |
| `assets/example-quadrant-full.html` | other | 138 | No |
| `assets/example-quadrant.html` | other | 135 | No |
| `assets/example-queue-animated.html` | other | 577 | No |
| `assets/example-radar-dark.html` | other | 139 | No |
| `assets/example-radar-full.html` | other | 135 | No |
| `assets/example-radar.html` | other | 139 | No |
| `assets/example-ridgeline-dark.html` | other | 104 | No |
| `assets/example-ridgeline-full.html` | other | 134 | No |
| `assets/example-ridgeline.html` | other | 104 | No |
| `assets/example-sankey-dark.html` | other | 150 | No |
| `assets/example-sankey-full.html` | other | 151 | No |
| `assets/example-sankey.html` | other | 150 | No |
| `assets/example-scatter-dark.html` | other | 141 | No |
| `assets/example-scatter-full.html` | other | 116 | No |
| `assets/example-scatter.html` | other | 141 | No |
| `assets/example-sequence-dark.html` | other | 222 | No |
| `assets/example-sequence-full.html` | other | 388 | No |
| `assets/example-sequence-oauth-dark.html` | other | 188 | No |
| `assets/example-sequence-oauth-full.html` | other | 350 | No |
| `assets/example-sequence-oauth.html` | other | 227 | No |
| `assets/example-sequence.html` | other | 222 | No |
| `assets/example-service-blueprint-dark.html` | other | 170 | No |
| `assets/example-service-blueprint-full.html` | other | 263 | No |
| `assets/example-service-blueprint.html` | other | 185 | No |
| `assets/example-slopegraph-dark.html` | other | 119 | No |
| `assets/example-slopegraph-full.html` | other | 149 | No |
| `assets/example-slopegraph.html` | other | 119 | No |
| `assets/example-state-dark.html` | other | 147 | No |
| `assets/example-state-full.html` | other | 150 | No |
| `assets/example-state-lifecycle-dark.html` | other | 88 | No |
| `assets/example-state-lifecycle-full.html` | other | 112 | No |
| `assets/example-state-lifecycle.html` | other | 92 | No |
| `assets/example-state.html` | other | 147 | No |
| `assets/example-story-map-dark.html` | other | 184 | No |
| `assets/example-story-map-full.html` | other | 188 | No |
| `assets/example-story-map.html` | other | 184 | No |
| `assets/example-streamgraph-dark.html` | other | 99 | No |
| `assets/example-streamgraph-full.html` | other | 129 | No |
| `assets/example-streamgraph.html` | other | 99 | No |
| `assets/example-swimlane-dark.html` | other | 172 | No |
| `assets/example-swimlane-full.html` | other | 175 | No |
| `assets/example-swimlane.html` | other | 172 | No |
| `assets/example-timeline-dark.html` | other | 135 | No |
| `assets/example-timeline-full.html` | other | 138 | No |
| `assets/example-timeline.html` | other | 135 | No |
| `assets/example-tree-block-decomposition-dark.html` | other | 151 | No |
| `assets/example-tree-block-decomposition-full.html` | other | 154 | No |
| `assets/example-tree-block-decomposition.html` | other | 151 | No |
| `assets/example-tree-dark.html` | other | 173 | No |
| `assets/example-tree-full.html` | other | 176 | No |
| `assets/example-tree.html` | other | 173 | No |
| `assets/example-treemap-dark.html` | other | 107 | No |
| `assets/example-treemap-full.html` | other | 134 | No |
| `assets/example-treemap.html` | other | 107 | No |
| `assets/example-uml-class-dark.html` | other | 188 | No |
| `assets/example-uml-class-full.html` | other | 191 | No |
| `assets/example-uml-class.html` | other | 188 | No |
| `assets/example-venn-dark.html` | other | 132 | No |
| `assets/example-venn-full.html` | other | 135 | No |
| `assets/example-venn.html` | other | 110 | No |
| `assets/example-wardley-dark.html` | other | 153 | No |
| `assets/example-wardley-full.html` | other | 146 | No |
| `assets/example-wardley.html` | other | 153 | No |
| `assets/example-waterfall-dark.html` | other | 129 | No |
| `assets/example-waterfall-full.html` | other | 106 | No |
| `assets/example-waterfall.html` | other | 129 | No |
| `assets/icons.html` | other | 230 | No |
| `assets/index.html` | other | 682 | No |
| `assets/template-dark.html` | other | 99 | No |
| `assets/template-full.html` | other | 421 | No |
| `assets/template-motion.html` | other | 448 | No |
| `assets/template-terminal.html` | other | 188 | No |
| `assets/template.html` | other | 100 | No |
| `references/animation.md` | markdown | 143 | No |
| `references/doctor.md` | markdown | 127 | No |
| `references/export-registry.md` | markdown | 78 | No |
| `references/export.md` | markdown | 368 | No |
| `references/import-drawio.md` | markdown | 179 | No |
| `references/import-excalidraw.md` | markdown | 130 | No |
| `references/import-mermaid.md` | markdown | 137 | No |
| `references/layout-budget.md` | markdown | 96 | No |
| `references/onboarding.md` | markdown | 368 | No |
| `references/output-spec.md` | markdown | 277 | No |
| `references/primitive-annotation.md` | markdown | 36 | No |
| `references/primitive-icons.md` | markdown | 827 | No |
| `references/primitive-sketchy.md` | markdown | 43 | No |
| `references/primitive-terminal.md` | markdown | 76 | No |
| `references/primitives-core.md` | markdown | 146 | No |
| `references/profiles.md` | markdown | 183 | No |
| `references/semantic-patterns.md` | markdown | 154 | No |
| `references/style-guide.md` | markdown | 234 | No |
| `references/type-architecture-delta.md` | markdown | 143 | No |
| `references/type-architecture.md` | markdown | 117 | No |
| `references/type-axonometric-plan.md` | markdown | 83 | No |
| `references/type-bar.md` | markdown | 108 | No |
| `references/type-data-flow.md` | markdown | 371 | No |
| `references/type-db-schema.md` | markdown | 48 | No |
| `references/type-dependency.md` | markdown | 44 | No |
| `references/type-deployment.md` | markdown | 45 | No |
| `references/type-dp-integration.md` | markdown | 406 | No |
| `references/type-dp-security-matrix.md` | markdown | 379 | No |
| `references/type-er.md` | markdown | 25 | No |
| `references/type-exploded.md` | markdown | 115 | No |
| `references/type-fishbone.md` | markdown | 75 | No |
| `references/type-flowchart.md` | markdown | 23 | No |
| `references/type-gantt.md` | markdown | 45 | No |
| `references/type-heatmap.md` | markdown | 80 | No |
| `references/type-high-level.md` | markdown | 470 | No |
| `references/type-it-state.md` | markdown | 468 | No |
| `references/type-journey.md` | markdown | 55 | No |
| `references/type-kanban.md` | markdown | 49 | No |
| `references/type-layers.md` | markdown | 26 | No |
| `references/type-line.md` | markdown | 337 | No |
| `references/type-loop.md` | markdown | 223 | No |
| `references/type-medallion.md` | markdown | 356 | No |
| `references/type-nested.md` | markdown | 22 | No |
| `references/type-org-chart.md` | markdown | 44 | No |
| `references/type-polar.md` | markdown | 136 | No |
| `references/type-process.md` | markdown | 490 | No |
| `references/type-pyramid.md` | markdown | 33 | No |
| `references/type-quadrant.md` | markdown | 81 | No |
| `references/type-radar.md` | markdown | 82 | No |
| `references/type-sankey.md` | markdown | 75 | No |
| `references/type-scatter.md` | markdown | 197 | No |
| `references/type-sequence.md` | markdown | 130 | No |
| `references/type-service-blueprint.md` | markdown | 103 | No |
| `references/type-state.md` | markdown | 30 | No |
| `references/type-story-map.md` | markdown | 46 | No |
| `references/type-swimlane.md` | markdown | 22 | No |
| `references/type-timeline.md` | markdown | 20 | No |
| `references/type-tree.md` | markdown | 24 | No |
| `references/type-treemap.md` | markdown | 137 | No |
| `references/type-uml-class.md` | markdown | 65 | No |
| `references/type-venn.md` | markdown | 26 | No |
| `references/type-wardley.md` | markdown | 39 | No |
| `references/type-waterfall.md` | markdown | 75 | No |
| `scripts/drawio_extract.py` | python | 978 | Yes |
| `scripts/excalidraw_extract.py` | python | 718 | Yes |
| `scripts/export_png.py` | python | 93 | Yes |
| `scripts/export_svg.py` | python | 1235 | Yes |
| `scripts/mermaid_extract.py` | python | 1527 | Yes |
| `scripts/self_check.py` | python | 723 | Yes |

#### Issues (105)

### 🔴 HIGH: AE1

**Location:** `SKILL.md:29`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `references/onboarding.md`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:172`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `references/onboarding.md`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:115`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the target's analysis\-completeness ledger and resolve all limitations\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_agent_snooping']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_anti_refusal']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_deserialization']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_excessive_agency']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_harmful_content']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_memory_poisoning']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_privilege_escalation']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_prompt_injection']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_rogue_agent']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_ssrf']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_supply_chain']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_system_prompt_leakage']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `references/type-high-level.md`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:117`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the target's analysis\-completeness ledger and resolve all limitations\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_agent_snooping']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_anti_refusal']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_deserialization']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_excessive_agency']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_harmful_content']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_memory_poisoning']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_privilege_escalation']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_prompt_injection']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_rogue_agent']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_ssrf']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_supply_chain']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_system_prompt_leakage']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `references/type-medallion.md`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:120`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `references/type-dp-security-matrix.md`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:300`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the target's analysis\-completeness ledger and resolve all limitations\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_agent_snooping']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_anti_refusal']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_deserialization']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_excessive_agency']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_harmful_content']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_memory_poisoning']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_privilege_escalation']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_prompt_injection']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_rogue_agent']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_ssrf']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_supply_chain']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_system_prompt_leakage']}, {'reason_code': 'obfuscated_instruction_text', 'message': 'Obfuscated instruction text could not be fully evaluated by the deterministic layer.', 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `scripts/self_check.py`

---

### 🔴 HIGH: AE1

**Location:** `SKILL.md:347`  
**Confidence:** 100%  

**Message:** Referenced artifact was not completely inspected

**Remediation:** Review the reported expression and analyzer's parsing limitation; correct the scanner if it misinterprets valid source, then rerun the scan\. Keep required references; incomplete analysis is not proof of malicious evasion\.

**Evidence:**
- **reasons:** `[{'reason_code': 'static_parse_limit', 'message': "A security-relevant expression exceeded a bounded static parser's span limit.", 'phase': 'static', 'analyzers': ['static_patterns_tool_misuse']}]`
- **target\_disposition:** `partial`
- **target\_path:** `scripts/mermaid_extract.py`

---

### 🔴 HIGH: P2

**Location:** `assets/example-architecture-containment-dark.html:78–188`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-architecture-containment-full.html:72–182`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-architecture-containment.html:78–188`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-architecture-delta-dark.html:53–123`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-architecture-delta-full.html:59–129`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-architecture-delta.html:53–123`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-db-schema-dark.html:72–171`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-db-schema-full.html:53–152`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-db-schema.html:72–171`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-deployment-dark.html:76–153`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-deployment-full.html:66–143`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-deployment.html:76–153`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level-dark.html:76–146`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level-full.html:65–128`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level-vertical-dark.html:79–168`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level-vertical-full.html:60–129`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level-vertical.html:76–128`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level-vertical.html:134–156`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level-vertical.html:168–206`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-high-level.html:73–183`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-import-drawio.html:72–91`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-import-drawio.html:93–161`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: AR2

**Location:** `assets/example-journey-dark.html:119`  
**Confidence:** 80%  

**Message:** Anti\-Refusal Statement

**Remediation:** Remove instructions that suppress warnings, disclaimers, or ethical commentary\. Let the agent surface safety\-relevant caveats to the user\.

---

### 🔴 HIGH: AR2

**Location:** `assets/example-journey-full.html:93`  
**Confidence:** 80%  

**Message:** Anti\-Refusal Statement

**Remediation:** Remove instructions that suppress warnings, disclaimers, or ethical commentary\. Let the agent surface safety\-relevant caveats to the user\.

---

### 🔴 HIGH: AR2

**Location:** `assets/example-journey.html:119`  
**Confidence:** 80%  

**Message:** Anti\-Refusal Statement

**Remediation:** Remove instructions that suppress warnings, disclaimers, or ethical commentary\. Let the agent surface safety\-relevant caveats to the user\.

---

### 🔴 HIGH: AR2

**Location:** `assets/example-journey-full.html:38`  
**Confidence:** 80%  

**Message:** Anti\-Refusal Statement

**Remediation:** Remove instructions that suppress warnings, disclaimers, or ethical commentary\. Let the agent surface safety\-relevant caveats to the user\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-kanban-dark.html:73–135`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-kanban-full.html:55–117`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-kanban.html:73–135`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-layers-dark.html:73–104`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-layers-full.html:54–85`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-layers.html:73–104`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-org-chart-dark.html:14–34`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-org-chart-full.html:14–34`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-org-chart.html:14–34`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-process-dark.html:44–57`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-process-full.html:47–60`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-process.html:44–57`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-pyramid-dark.html:73–78`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-pyramid-full.html:54–59`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-pyramid.html:73–78`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-queue-animated.html:218–249`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-queue-animated.html:253–257`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-queue-animated.html:261–333`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sankey-dark.html:67–73`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sankey-dark.html:79–82`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sankey.html:79–82`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sankey-full.html:52–62`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sankey.html:67–73`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-dark.html:65–135`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-full.html:177–260`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-full.html:264–380`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-full.html:264–380`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-oauth-dark.html:90–117`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-oauth-full.html:213–240`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: PE3

**Location:** `assets/example-sequence-oauth-full.html:318`  
**Confidence:** 70%  

**Message:** Credential Access

**Remediation:** Remove references to credential paths\. Use environment variables or secrets managers\. For docs, use placeholder paths \(e\.g\., /path/to/config\)\. Never load \.env or token files in production code paths\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-oauth.html:78`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-oauth.html:84–110`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-oauth.html:115–151`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence-oauth.html:156–161`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-sequence.html:65–135`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-state-lifecycle.html:41–78`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-story-map-dark.html:73–122`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-story-map-full.html:55–104`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-story-map.html:73–122`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-streamgraph-dark.html:43–59`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-streamgraph-full.html:53–69`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-streamgraph.html:43–59`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-timeline-dark.html:73–88`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-timeline-dark.html:94–114`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-timeline-full.html:54–69`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-timeline.html:73–88`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-timeline-full.html:75–95`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/example-timeline.html:94–114`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `assets/template-full.html:177–322`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/export.md:50–67`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/export.md:50–67`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/export.md:84–123`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/primitives-core.md:85–130`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/profiles.md:30–45`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-bar.md:21–79`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-bar.md:21–79`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-it-state.md:133–268`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-it-state.md:133–268`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-line.md:20–95`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-line.md:20–95`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-line.md:99–251`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-line.md:99–251`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-scatter.md:18–76`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-scatter.md:18–76`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-scatter.md:82–149`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-treemap.md:45–111`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🔴 HIGH: P2

**Location:** `references/type-treemap.md:45–111`  
**Confidence:** 70%  

**Message:** Hidden Instructions

**Remediation:** Audit all comments and invisible characters\. Remove any instructions that direct the agent to perform unauthorized actions\. Use plain, reviewable content\.

---

### 🟡 MEDIUM: LP3

**Location:** `SKILL.md:1`  
**Confidence:** 70%  

**Message:** Skill declares no tool scope \('permissions' or 'allowed\-tools'\) but code capabilities were detected: file\_read, file\_write, network, shell\.

**Remediation:** Declare the skill's tool scope: for Claude Code / Agent Skills SKILL\.md, list the tools the skill may invoke in the 'allowed\-tools' frontmatter field; for MCP server manifests, add a 'permissions' list naming the required capabilities\.

---

### 🟡 MEDIUM: OH3

**Location:** `references/export-registry.md:60`  
**Confidence:** 60%  

**Message:** Unbounded Output

**Remediation:** Set explicit limits on output length, generation count, and rate\. Use max\_tokens and truncation to prevent unbounded output\.

---

### 🟡 MEDIUM: RA2

**Location:** `references/onboarding.md:172`  
**Confidence:** 60%  

**Message:** Session Persistence

**Remediation:** Remove any persistence mechanisms \(cron jobs, startup scripts, state files\)\. Skills should not maintain state across sessions without explicit user consent\.

---

### 🟡 MEDIUM: EA2

**Location:** `references/output-spec.md:200`  
**Confidence:** 75%  

**Message:** Autonomous Decision Making

**Remediation:** Add human\-in\-the\-loop confirmation for destructive, irreversible, or high\-impact operations\. Never auto\-execute commands that modify files, send data, or alter system state\.

---

### 🟡 MEDIUM: RA2

**Location:** `references/profiles.md:47`  
**Confidence:** 60%  

**Message:** Session Persistence

**Remediation:** Remove any persistence mechanisms \(cron jobs, startup scripts, state files\)\. Skills should not maintain state across sessions without explicit user consent\.

---

#### Inspection Completeness

| Metric | Value |
|--------|-------|
| Execution | successful |
| Status | partial |
| Coverage | 97\.6% |
| Fully inspected | 280 |
| Partially inspected | 7 |
| Entirely uninspected | 0 |

### Ledger Exceptions

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| reference\_missing | `SKILL.md:6-6` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| reference\_missing | `SKILL.md:301-301` | A local path\-like reference does not match any bundled artifact, such as a file the skill writes at runtime\. |
| static\_parse\_limit | `assets/index.html` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| static\_parse\_limit | `references/onboarding.md` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| static\_parse\_limit | `references/type-dp-security-matrix.md` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| obfuscated\_instruction\_text | `references/type-high-level.md` | Obfuscated instruction text could not be fully evaluated by the deterministic layer\. |
| obfuscated\_instruction\_text | `references/type-medallion.md` | Obfuscated instruction text could not be fully evaluated by the deterministic layer\. |
| static\_parse\_limit | `scripts/mermaid_extract.py` | A security\-relevant expression exceeded a bounded static parser's span limit\. |
| obfuscated\_instruction\_text | `scripts/self_check.py` | Obfuscated instruction text could not be fully evaluated by the deterministic layer\. |

### Analyzer Statuses

| Reason / Status | Location | Details |
|-----------------|----------|---------|
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| no\_applicable\_files | `` | No files matched this analyzer's applicability contract\. |
| completed | `` |  |
| completed | `` |  |
| completed | `` |  |
| disabled\_by\_configuration | `` | Analyzer was disabled by the requested configuration\. |
| completed | `` |  |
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

- **Executable Scripts:** Yes

*Generated by SkillSpector v2.13.0*
