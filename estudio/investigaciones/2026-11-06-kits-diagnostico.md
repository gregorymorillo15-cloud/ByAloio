# Revisión de los dos kits de diagnóstico y del prompt AEO regalados a Gregory (2026-11-06)

Revisados en claude.ai (WEB) el 2026-11-06. Gregory los recibió de regalo de **Divisual Project** (Juanpe, youtuber y mentor de IA para empresas, uno de los referentes de Gregory), que los regaló en su comunidad gratuita; Gregory los subió a la conversación el 2026-11-06. **Los kits no se copian al repositorio** hasta saber en qué condiciones se pueden usar: no traen licencia propia.

## 1. Kit de diagnóstico de procesos (`kit-diagnostico-procesos`)
**Qué es:** la fase 1 de un diagnóstico de cuatro fases: cómo trabaja hoy la empresa. El cliente llena un cuestionario (un solo HTML, sin internet, 30 a 45 minutos) sobre sus procesos en cuatro áreas: marketing, ventas, entrega y administración, con un catálogo de 32 procesos típicos. Después Claude Code:
- dibuja cada proceso con el estándar BPMN 2.0 (ISO/IEC 19510), con un carril por cada puesto;
- escribe el manual paso a paso de cada proceso;
- calcula las señales: traspasos, pasos a mano, esperas, dependencia de una persona y horas al mes;
- entrega un informe HTML con la marca del consultor (marca blanca).

Las fases 2 a 4 (oportunidades de IA, seguridad, hoja de ruta) **no están construidas**, pero el cuestionario ya recoge sus datos.

**Calidad:** alta. Tiene programas reales en Node (unas 3.300 líneas), sin bibliotecas de terceros, salvo el visor bpmn-js de Camunda (MIT; su sello de bpmn.io no se puede quitar). Se probó aquí: la autocomprobación pasa (`doctor.mjs`: 1 diagrama, 1 manual y el informe en 0,1 s). Cita sus fuentes de método (Bruce Silver, APQC, Dumas, Lean). Trae un negocio de práctica con errores puestos a propósito.

**Seguridad:**
- No se conecta a internet.
- Solo pide permiso para correr `node`.
- Para el trabajo si encuentra correos, teléfonos, cuentas, documentos de identidad o contraseñas en las respuestas.
- Lo único que envía datos es un webhook opcional, apagado por defecto. Habla de n8n, Make o Zapier, que ALOIO no usa (D-0029): se deja vacío.

**Para usarlo en RD hay que adaptar:**
- **El idioma:** español de España («ordenador», «fulfillment», «en cristiano»).
- **Los precios:** en euros y de España; se quitan, porque ALOIO no los pone en el informe.
- **El detector de privacidad:** busca DNI; hay que sumar cédula, RNC y teléfonos 809, 829 y 849.
- **La ley:** cita el contrato de encargado de tratamiento de España; aquí aplica la Ley 172-13.
- **La marca:** ALOIO en `marca/marca.json`.

**Encaja con:** la pieza P02 de la etapa cero (proceso actual), casi tal cual, y los datos de herramientas y seguridad que piden P04, P07 y P08. Sirve como **servicio de mapa de procesos** y como entrada de cada proyecto de cliente.

## 2. Kit de auditoría de negocio (`03-kit-auditoria-negocio`)
**Qué es:** audita un negocio por sus dos caras y entrega un solo informe HTML:
- **Por fuera:** web, redes, oferta y precios, anuncios activos en la Biblioteca de Anuncios de Meta, ficha de Google, reseñas y competencia. Da una nota de 0 a 100 en 11 dimensiones con pesos.
- **Por dentro:** un formulario de 36 preguntas que el negocio llena en 10 minutos. Da un nivel de madurez de 1 a 5 en 8 áreas.
- **El cruce de las dos:** «el anuncio lleva a un WhatsApp que nadie mira».

El informe trae las horas y el dinero que se pierden al mes (solo con lo que declaró el negocio), dos mapas del recorrido del cliente, un plan único y lo que **no** conviene automatizar todavía.

**Calidad:** buena como método. Casi todo es una skill de 1.073 líneas, con reglas firmes: cada nota con dos evidencias y cada nivel con la cita del formulario; lo que no se pudo leer sale como «sin datos», nunca estimado. Trae un programa en Python, sin bibliotecas, que dibuja los mapas, y una peluquería de práctica.

**Seguridad:** su `.claude/settings.json` deja correr **sin preguntar** `curl`, `python` y **cualquier orden de `powershell`**. Es demasiado permiso para la PC de CERTV: hay que reducirlo o quitarlo antes de abrirlo allí. Lee páginas públicas sin entrar con cuentas; no se usan cuentas propias de redes para leer (riesgo de bloqueo, sección 7 del `CLAUDE.md`).

**Para usarlo en RD hay que adaptar:**
- el idioma y los precios en euros;
- RGPD por la Ley 172-13;
- el tono: «propuesta comercial» en la voz de Gregory (`voz/`).

**Encaja con:** la pieza P01 de la etapa cero (el problema con su número de hoy) y, sobre todo, con **conseguir clientes**: la mitad «por fuera» se hace sin pedirle nada al negocio, y un informe con sus propios datos muestra el trabajo, que es como Gregory quiere vender (sección 1 de `CLAUDE.md`). Cuidado: un informe que el negocio no pidió se presenta como diagnóstico, no como lista de reproches, y se le muestra a Gregory antes de enviarlo (regla de aprobación).

## 3. Prompt para un auditor AEO (`Copia_de_PROMPT_AEO.pdf`)
**Qué es:** no es un programa, es un prompt de 10 páginas para que Claude Code construya un auditor que mide si una web la pueden leer y citar ChatGPT, Perplexity, Claude y Gemini. Lo central:
- cada página se baja dos veces, sin ejecutar JavaScript (lo que ve un buscador de IA) y con el navegador (lo que ve una persona), y se mide cuánto se pierde;
- 8 ejes con pesos;
- un catálogo de buscadores de IA;
- una prueba de cinco casos para leer bien `robots.txt`;
- el escáner gratuito de Cloudflare (isitagentready.com).

Está bien pensado: avisa de fallos concretos y prohíbe prometer apariciones en las respuestas de la IA.

**Datos sin comprobar:** Perplexity cita marcas en cerca del 13 % de sus respuestas y ChatGPT en el 0,59 %; `llms.txt` tiene una adopción cercana al 10 % y Google confirmó que no lo usa. Se comprueban si se construye.

**Encaja con:** un servicio nuevo para las webs que hace ALOIO (y la de ALOIO). Construirlo es un proyecto con su propia etapa cero. **No entra ahora** (D-0135 (WEB)): va a ideas a futuro.

## ¿Sirve a una idea a futuro? (D-0125 (WEB))
- **Kage Bunshin y preparación ISO:** el kit de procesos da el mapa con el que se empieza a replicar una empresa.
- **ALOIO Academy:** el método BPMN y el de auditoría son material de lecciones.
- **Auditoría de agentes de IA:** las preguntas de IA y seguridad del cuestionario de procesos sirven de base.

## Lo que decide Gregory
1. **Condiciones de uso:** vienen de Divisual Project (comunidad gratuita). Son marca blanca y están hechos para usarse con clientes, pero no traen licencia escrita: se usan con clientes, no se revenden ni se publican, y se guarda la nota de origen. Tomar piezas de su código para productos de ALOIO pasa por Ging (Desmonte).
2. **Cuándo:** recomendación, una prueba ahora con los dos negocios de práctica, en una carpeta aparte de la PC y fuera del cerebro. Tienen relación directa con la meta de 1 cliente pagado antes del 25 de noviembre. Después se adaptan a RD. Es una excepción al cierre de revisiones, porque es para vender, no para el sistema.
3. **Diagnóstico de 50 USD** (pendiente de D-0183): con estos kits puede entregar P01 (auditoría por fuera y por dentro) y P02 (mapa de procesos). Falta medir cuánto trabajo lleva cada uno con un caso real para ver si cabe en 50 USD y 48 horas.
