# Prompt para Gemini Deep Research: qué debe tener una etapa cero (planificación y arquitectura) completa

Pedido de Gregory el 2026-11-05 (D-0182): antes de fijar las 10 piezas de la etapa cero, comprobar qué piden las publicaciones oficiales de Anthropic, OpenAI y Google y los métodos reconocidos. Se pega completo en una investigación nueva de Gemini. El resultado se guarda como `2026-11-05-etapa-cero-gemini.md` y se filtra en `2026-11-05-etapa-cero-filtro.md`.

---

```
Actúa como arquitecto de software senior e investigador de métodos de ingeniería. La fecha de hoy es 5 de noviembre de 2026. Necesito lo que está VIGENTE hoy, con fuentes oficiales, no resúmenes de blogs antiguos.

CONTEXTO: ALOIO STUDIOS es un estudio pequeño de República Dominicana que construye, con agentes de IA (Claude Code y otros) bajo la dirección de su fundador, software a la medida para pymes de RD y Latinoamérica: automatización de procesos con código propio, aplicaciones web y de escritorio, agentes y chatbots (WhatsApp, Telegram, web) y contenido con IA. Antes de programar hacemos una «etapa cero»: descubrimiento del negocio del cliente, reglas del proyecto, especificación, decisiones, diseño visual y plan por fases. Después, agentes de IA construyen fase por fase con pruebas y revisiones. Todo se prepara para poder certificar más adelante ISO 27001, ISO 42001 e ISO 27701. Queremos saber, con una medida objetiva, cuándo un producto está COMPLETAMENTE planificado (requisitos, arquitectura, datos, seguridad, diseño, plan y operación) para que lo construyan agentes de IA con calidad, sin improvisar.

NUESTRO BORRADOR (evalúalo, no lo des por bueno): 10 piezas obligatorias:
1) problema y objetivo medible; 2) cómo funciona hoy el negocio (mapa del proceso validado por el cliente); 3) funciones, cada una con ejemplo real y criterio de aceptación, y lo que queda fuera; 4) arquitectura con las alternativas descartadas y su porqué; 5) datos (qué se guarda, dónde, cuánto tiempo, quién lo ve); 6) seguridad y ley (amenazas y protecciones, cumplimiento legal, mapa ISO); 7) integraciones externas (costo, límites, qué pasa si fallan); 8) diseño de cada pantalla aprobado; 9) plan por fases con «terminado significa» y pruebas, también contra servicios reales; 10) costo de construir y mantener, entrega, operación y soporte.
Y cuatro pruebas de cierre: nada abierto cambia el producto; investigar más ya no cambia decisiones; cada función tiene su prueba; un revisor que no participó lee todo y no tiene preguntas que cambien el producto.

INVESTIGA:
1. Publicaciones OFICIALES de Anthropic (documentación de Claude Code y sus buenas prácticas, blog de ingeniería, «Building effective agents», guías de especificaciones y planificación antes de programar con agentes), de OpenAI (documentación de Codex, guía práctica para construir agentes, AGENTS.md, buenas prácticas de planificación) y de Google (documentación de Gemini CLI y Gemini Code Assist, Google Cloud Architecture Framework, libros de SRE, cómo escribe Google sus «design docs» y sus prácticas de ingeniería). Para cada una: qué dice que hay que definir ANTES de que un agente de IA programe, con cita y enlace.
2. El enfoque de «desarrollo guiado por especificaciones» con agentes de IA (por ejemplo GitHub Spec Kit, las «specs» de Kiro de AWS y equivalentes): qué documentos exigen (requisitos, diseño, tareas), su orden y qué consideran una especificación terminada.
3. Estándares y marcos reconocidos de requisitos y arquitectura: ISO/IEC/IEEE 29148 (requisitos), ISO/IEC/IEEE 42010 (descripción de arquitectura), arc42, modelo C4, registros de decisiones de arquitectura (ADR), AWS Well-Architected, Microsoft Azure Well-Architected y Security Development Lifecycle, NIST SSDF (SP 800-218), OWASP ASVS y modelado de amenazas (STRIDE u otros). Qué pide cada uno como mínimo y cuál es razonable para un estudio pequeño.
4. Requisitos no funcionales que no deben faltar (rendimiento, disponibilidad, respaldo y recuperación, privacidad, accesibilidad, costos de operación, observabilidad) y cómo se escriben de forma medible.
5. Qué agregan ISO 27001, ISO 42001 (sistemas de IA) e ISO 27701 (privacidad) a la planificación de un producto de software con IA: controles que deben quedar decididos ANTES de construir.
6. Particularidades de productos con IA dentro (agentes y chatbots): evaluación de calidad del modelo, límites de costo, uso de datos del cliente, inyección de instrucciones, supervisión humana. Qué dicen Anthropic, OpenAI y Google que hay que planificar.
7. Criterios de «listo para construir» (Definition of Ready) y puertas de calidad entre planificación y construcción usadas por empresas reconocidas: cómo miden que la planificación está completa.
8. Cómo adaptar todo lo anterior al tamaño del proyecto: qué es imprescindible en un proyecto pequeño (por ejemplo, automatizar el flujo de casos de una oficina de abogados de 5 personas) frente a uno mediano.

ENTREGA:
- Una LISTA DE VERIFICACIÓN DEFINITIVA de la etapa cero completa, por piezas, cada pieza con: qué documento o artefacto, qué debe contener como mínimo, cómo se mide objetivamente que está completa y qué fuente lo respalda.
- Una tabla que compare nuestras 10 piezas y 4 pruebas con lo que piden las fuentes: qué nos falta, qué sobra y qué deberíamos medir distinto.
- Plantillas o estructuras recomendadas para cada documento (por ejemplo, índice de un documento de arquitectura o de una especificación), citando de dónde salen.
- Diagramas o visuales profesionales recomendados (por ejemplo C4 de contexto y de contenedores, diagrama de flujo del proceso, modelo de datos, diagrama de amenazas): cuáles hacer, para qué sirve cada uno y un ejemplo descrito.
- La versión para proyecto pequeño y para proyecto mediano.

REGLAS:
- Usa primero las fuentes oficiales: anthropic.com y docs.anthropic.com / docs.claude.com, openai.com y platform.openai.com / developers.openai.com, google.com, cloud.google.com, developers.google.com, sre.google, iso.org, nist.gov, owasp.org, docs.aws.amazon.com, learn.microsoft.com, arc42.org, c4model.com, github.com/github/spec-kit. Usa blogs solo como apoyo, y dilo.
- Cada dato con su fuente (enlace y fecha de publicación o de la versión). Si una fuente no dice algo, no lo supongas: escribe que no lo encontraste.
- Separa lo que dice cada empresa de lo que es tu recomendación.
- Señala lo que cambió en los últimos 12 meses (sobre todo lo de agentes de IA que programan).
- Escribe en español claro.
```
