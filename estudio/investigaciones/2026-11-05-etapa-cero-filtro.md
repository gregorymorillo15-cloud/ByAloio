# Filtro de la investigación de la Etapa Cero con Agentes de IA (2026-11-05)

Lectura del informe de Gemini Deep Research (`2026-11-05-etapa-cero-gemini.md`), generado a partir del prompt oficial (`2026-11-05-prompt-etapa-cero.md`), comparado con las reglas y la realidad operativa de ALOIO STUDIOS.

Esta investigación responde al compromiso del 5 de noviembre de 2026 (D-0182): antes de fijar las piezas obligatorias de la **Etapa Cero** (planificación y arquitectura antes de programar), queríamos verificar qué exigen las publicaciones oficiales vigentes de Anthropic, OpenAI y Google, junto con los métodos de desarrollo guiado por especificaciones (Spec-Driven Development) y los estándares de ingeniería y seguridad (ISO/IEC/IEEE 29148, ISO 42010, arc42, Modelo C4, NIST SSDF, OWASP, ISO 27001, ISO 42001 e ISO 27701).

---

## 1. Lo que se comprobó con fuentes oficiales (Noviembre 2026)

1. **El principio de ingeniería con agentes de IA:** Un producto no está completamente planificado cuando tiene mucha narrativa en papel o Word, sino **cuando se ha eliminado toda decisión implícita de negocio, datos, firmas de interfaces y seguridad**. Si un agente tiene que adivinar una firma de función, un estado intermedio o cómo responder a un fallo, inventa y se desvía del objetivo.
2. **Anthropic (Claude Code y Harness Design):**
   - El contexto largo no sustituye a la especificación compacta: prescribe arquitecturas de memoria en capas (`CLAUDE.md` < 200 líneas como router hacia subarchivos especializados).
   - **Arnés determinista (*Harness*):** Todo lo que no admite excepciones debe forzarse mediante ganchos en el sistema (`Stop` hooks y `PreToolUse` hooks con salida exit 2 para bloquear acciones inseguras o turnos fallidos).
   - Divide problemas grandes en subagentes especializados y exige un subagente revisor independiente (`reviewer.md` de solo lectura) en sesión fría (sin contexto previo) para auditar el trabajo.
3. **OpenAI (Codex, AGENTS.md y ExecPlans):**
   - Documento `AGENTS.md` estructurado y acotado (< 32 KiB) para orquestación de agentes.
   - **ExecPlans (`PLANS.md`):** Planes ejecutables auto-contenidos donde cada fase describe los archivos exactos a tocar, las firmas de funciones a crear, comandos exactos de validación, criterios TDD («prueba que falla antes y pasa después»), idempotencia y pasos de recuperación (*rollback*).
   - Conversión de SOPs (procedimientos de negocio) en rutinas con validaciones estrictas de entradas y salidas.
4. **Google (Gemini CLI, Design Docs y SRE NALSD):**
   - Estructura obligatoria de *Design Docs*: contexto con evidencia real, objetivos medibles (*Goals* con métrica y línea base), **No-Metas (*Non-Goals*) explícitas** para frenar la expansión del alcance, alternativas descartadas y su justificación.
   - **Cálculo NALSD (Non-Abstract Large System Design):** Validar la capacidad, almacenamiento y latencia proyectada mediante cálculos aritméticos sencillos antes de programar, asegurando que el diseño cumple los SLOs dentro del presupuesto.
5. **AWS Kiro y GitHub Spec Kit (Desarrollo Guiado por Especificaciones - SDD):**
   - Requisitos funcionales redactados con sintaxis **EARS** (*Easy Approach to Requirements Syntax*): `WHEN [evento] THE SYSTEM SHALL [respuesta]`, con pares exactos de Entrada y Salida para caso feliz, caso borde y caso negativo.
   - **Endurecimiento de especificaciones (*Spec Hardening*):** Inserción de cláusulas de seguridad (`[SECURITY: CWE-XXX]`) directamente en los requisitos antes de diseñar la arquitectura.
   - Trazabilidad bidireccional estricta: ningún requisito sin tarea en el plan, ninguna tarea sin requisito que la respalde.
6. **Normativa ISO y República Dominicana:**
   - **ISO 27701:2025 y Ley 172-13:** Es obligatorio definir formalmente en la etapa cero el rol de ALOIO (Encargado/Procesador) vs. el cliente (Responsable/Controlador de datos personales), el tiempo de retención (TTL), los mecanismos de borrado seguro al terminar el contrato y la prohibición estricta de usar datos personales reales en pruebas (ISO 27001 A.8.33).
   - **ISO 42001:2023 (Sistemas de IA):** Si el producto incluye IA (agentes o LLMs), exige una **Evaluación de Impacto de IA** (derechos, sesgos, riesgos éticos y operativos, ISO 42005:2025) y una suite de evaluaciones (*evals*) con al menos 20 casos de prueba y solución de referencia antes de ponerlo en producción.

---

## 2. Evaluación crítica de nuestro borrador (10 piezas y 4 pruebas)

### Qué teníamos bien
- El enfoque integral de negocio a operación: cubrir desde el problema del cliente hasta el costo de soporte.
- La regla de que el cliente valide cómo funciona hoy su negocio antes de escribir una sola línea de código.
- La exigencia de que cada función tenga su criterio de aceptación y su prueba correspondiente.
- Tener un plan por fases con «terminado significa» claro.

### Qué faltaba (Brechas técnicas detectadas)
1. **Línea base y No-Metas (*Non-Goals*) en la Pieza 1:** Un objetivo no está bien definido si solo dice «hacer más rápido el proceso»; debe tener la métrica actual (línea base, ej. «tardan 45 minutos por expediente») y al menos 3 No-Metas explícitas aprobadas por el cliente para evitar que el alcance crezca sin cobrarlo.
2. **Máquina de estados formal e invariantes de negocio en la Pieza 2:** Un mapa de procesos puramente descriptivo («cómo lo hacen en papel o Excel») deja que el agente de IA suponga el orden o confíe solo en validaciones de pantalla. Hace falta definir los estados formales del sistema (ej. `BORRADOR -> REVISADO -> FIRMADO`) y las reglas infranqueables (invariantes de negocio) que el servidor debe forzar.
3. **Sintaxis EARS y casos borde/negativos en la Pieza 3:** Requisitos redactados en texto libre llevan a ambigüedades («fácil», «rápido»). La sintaxis EARS y la inclusión obligatoria de qué pasa cuando hay error o datos maliciosos cierran la puerta a la improvisación.
4. **Contratos de interfaz y firmas prescritas en la Pieza 4:** Si el documento de arquitectura no define las firmas de las funciones principales y los esquemas de API/datos antes de programar, los agentes inventan nombres de parámetros, estructuras y tipos incompatibles entre fases.
5. **Arnés determinista y evaluaciones de IA (*evals*):** Para agentes y chatbots faltaban los casos de prueba de evaluación (*evals*) y la configuración de ganchos (*hooks*) de bloqueo determinista en el repositorio.

### Qué sobraba o generaba fricción
1. **Exigir diseño de alta fidelidad (Figma) para todo en la Pieza 8:** Para automatizaciones sin pantalla (*headless*), bots de WhatsApp/Telegram o paneles internos sencillos, exigir pantallas diseñadas en alta fidelidad retrasa semanas la etapa cero y cuesta dinero innecesario. Lo imprescindible es: especificación de estados de pantalla (vacío, carga, error, éxito), contrato de campos y mockups/wireframes funcionales rápidos.
2. **Crear un «mapa ISO» completo de cientos de controles en cada proyecto pequeño:** Levantar los 93 controles de ISO 27001, 38 de ISO 42001 y 73 de ISO 27701 para una pyme de 5 personas es inviable. Lo correcto es que **ALOIO STUDIOS mantenga su Declaración de Aplicabilidad (SoA) maestra**, y en cada proyecto de cliente solo se documenten los controles específicos que tocan el producto (seguridad de datos, privacidad y desarrollo seguro).

---

## 3. Síntesis definitiva para ALOIO STUDIOS

### Las 12 Piezas Obligatorias de la Etapa Cero
1. **P01. Propósito, Objetivos Medibles y No-Metas:** Problema con métrica actual, meta numérica, ≥ 3 No-Metas y tabla de interesados.
2. **P02. Proceso Actual, Máquina de Estados e Invariantes:** Flujo operativo validado, tabla de estados y eventos permitidos, e invariantes de negocio que el sistema jamás permite violar.
3. **P03. Requisitos Funcionales en EARS y Seguridad CWE:** Requisitos estructurados con ID único, casos de entrada/salida (éxito, borde y error) y cláusulas de seguridad esenciales.
4. **P04. Requisitos No Funcionales (SLOs), Capacidad y FinOps:** Metas medibles de latencia, disponibilidad, respaldos (RPO/RTO) y tope mensual de costo operativo (servidores, APIs, tokens de IA).
5. **P05. Arquitectura C4, Contratos y ADRs:** Diagramas de contexto y contenedores (C4 Nivel 1 y 2), esquemas de interfaz/firmas de módulos y decisiones de arquitectura con sus alternativas descartadas.
6. **P06. Datos, Privacidad (Ley 172-13 / ISO 27701) y Retención:** Esquema tipado de datos, clasificación de sensibilidad, roles de protección de datos, tiempo de retención y borrado seguro.
7. **P07. Seguridad, Amenazas y SoA Específico:** Modelado de amenazas (amenazas web + amenazas de agentes de IA), controles aplicados y firma de aceptación de riesgo si el cliente decide no pagar una protección.
8. **P08. Integraciones Externas, Fallos y Límites:** Lista de APIs externas con costos, límites de llamadas (*rate limits*), autenticación por proxy/backend y comportamiento definido ante caídas del servicio externo.
9. **P09. Especificación UI/UX y Estados de Pantalla:** Flujo de navegación, contratos de campos y los 4 estados obligatorios por vista (vacío, cargando, error y éxito); prototipo visual solo donde aporte valor.
10. **P10. Componentes de IA, Evaluación (*Evals*) y Defensas (si aplica):** Lista de herramientas y permisos del agente, protección contra inyecciones de instrucciones, supervisión humana en acciones delicadas y suite de ≥ 20 pruebas de evaluación con respuestas esperadas.
11. **P11. Arnés de Construcción Determinista (Repositorio Base):** `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, ganchos de parada ante fallos de pruebas/tipos y protecciones de rutas activas antes de empezar a codificar.
12. **P12. Plan de Construcción por Fases (`PLANS.md`), Pruebas y Operación:** Fases de desarrollo con comandos exactos de validación TDD, plan de reversión (*rollback*), manual de despliegue y soporte.

---

### Las 6 Puertas de Cierre Deterministas (*Definition of Ready Gates*)
Para decir que un producto está **COMPLETAMENTE PLANIFICADO** y listo para construir, debe cruzar 6 puertas objetivas:
- **G1 (Cero incógnitas):** 0 preguntas abiertas sin respuesta del cliente y 0 adjetivos ambiguos («rápido», «intuitivo») en los requisitos.
- **G2 (Viabilidad técnica comprobada):** Toda integración externa dudosa tiene un prototipo rápido de prueba validado y los cálculos confirman que el diseño cumple los límites de costo y tiempo.
- **G3 (Trazabilidad 100 %):** Todo requisito funcional, invariante de negocio y control de seguridad tiene asignada una tarea en el plan de fases y al menos una prueba definida.
- **G4 (Auditoría en sesión fría):** Un subagente revisor en una conversación limpia (sin memoria de cómo se escribió el plan) lee la documentación; debe arrojar 0 dudas o vacíos sobre cómo programar el sistema, complementado con la verificación de Gregory.
- **G5 (Arnés determinista probado):** Se comprueba que los ganchos del repositorio detienen al agente si una prueba falla o si intenta modificar archivos protegidos.
- **G6 (Gobernanza firmada por el cliente):** El cliente aprueba formalmente los objetivos, las No-Metas, las responsabilidades de datos personales y la cotización de costos operativos.

---

## 4. Adaptación al tamaño del cliente (Tailoring)

La investigación confirma que el rigor no significa burocracia para un estudio ágil:

- **Proyecto Pequeño (Pymes de RD — 2 a 4 semanas de construcción, ej. automatización de oficina, bot de atención, sistema de citas):**
  - Se empaqueta en **3 archivos en el repositorio** + carpeta `evals/`:
    1. `CLAUDE.md` / `AGENTS.md` (< 150 líneas) con comandos y reglas.
    2. `SPEC.md`: Consolida las piezas P01 a P10 en un solo documento de 8 a 15 páginas (objetivos con línea base, estados del negocio, requisitos EARS, esquema de datos, integraciones y límites de costo).
    3. `PLANS.md`: Fases ejecutables de construcción con pruebas TDD y pasos de despliegue.
  - La etapa cero dura de **2 a 5 días laborables**.
- **Proyecto Mediano (Plataformas SaaS, sistemas multitenant, sistemas con pagos o salud — 2 a 4 meses):**
  - Estructura modular completa en la carpeta `docs/` (`01-spec.md` a `07-operations-runbook.md`).
  - Diagramas C4 completos y modelos de amenazas detallados.
  - La etapa cero dura de **2 a 3 semanas**.

---

## 5. Lo que se aprovecha en ALOIO STUDIOS

1. **Para el Método ALOIO:** Integrar esta definición de 12 piezas y 6 puertas de cierre en `estudio/metodologia.md` y en las plantillas del kit del método (`estudio/metodo-aloio/`).
2. **Para las ventas y el diagnóstico de 50 USD:** El diagnóstico de 50 USD entrega el borrador inicial de las piezas P01, P02 y P04 (el problema con su línea base, el mapa de cómo operan hoy y los límites de costo), demostrando al cliente profesionalismo de nivel internacional desde el primer contacto.
3. **Para los proyectos en curso:**
   - **Best Vacations Tours:** Aplicar el arnés determinista y las invariantes de negocio para la gestión de tours y reservas.
   - **J-ROD (Basket Stats):** Fijar los esquemas de interfaz y contratos de datos antes de programar la ampliación.
   - **ADJUDICADO:** Servirá de modelo para la versión de proyecto mediano con su modelo de datos y aislamiento multitenant.

---

## 6. Lo que está incompleto o sobredimensionado en el informe de Gemini

- **Sobrecarga de herramientas externas:** El informe menciona herramientas comerciales pesadas (como frameworks empresariales de gestión de requisitos o plugins cerrados). Para ALOIO STUDIOS, la combinación de scripts ligeros de Node/Python, pruebas nativas, y fichas de agentes con `CLAUDE.md` / `AGENTS.md` es más rápida, económica y auditable.
- **Riesgo de sobre-documentar proyectos pequeños:** El informe original tiende a proponer diagramas formales y artefactos extensos para cada punto. El filtro deja claro que en proyectos pequeños todo se concentra en `SPEC.md` sin perder determinismo.

---

## 7. Decisiones para Gregory

1. **Aprobar la transición del borrador (10 piezas -> 12 piezas compactas y 6 puertas de cierre):** Reemplazar el borrador provisional por esta estructura en el método ALOIO.
2. **Fijar el paquete de Proyecto Pequeño (3 archivos: `CLAUDE.md`, `SPEC.md`, `PLANS.md`):** Confirmar si este empaquetado compacto es la norma estándar para los clientes de República Dominicana.
3. **Actualizar las plantillas de la Etapa Cero en el Kit del Método:** Crear los archivos base de ejemplo en `estudio/metodo-aloio/plantillas/` para que cualquier nuevo proyecto arranque con esta estructura lista.

