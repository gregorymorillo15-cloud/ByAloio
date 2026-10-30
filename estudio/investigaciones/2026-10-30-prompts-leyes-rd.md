# Prompts para Gemini Deep Research: leyes, impuestos y resoluciones de República Dominicana

Pedido de Gregory el 2026-10-30, por recomendación de Yan: que los agentes de Finanzas (Nanami, Mei Mei, Ijichi) y de Legal y registro (Kurapika, Beans, Cheadle) trabajen con las leyes vigentes de RD, incluidas las resoluciones que cambian o amplían lo que dicen las leyes. Son cinco investigaciones, una por tema. Cuando lleguen los resultados se leen, se filtran contra lo decidido y se dice qué se usa (sección 7 de `CLAUDE.md`).

Cada prompt se pega completo en una investigación nueva de Gemini.

---

## 1. Impuestos: Código Tributario, ISR, ITBIS, retenciones y RST

```
Actúa como investigador tributario especializado en República Dominicana. La fecha de hoy es 30 de octubre de 2026. Necesito el estado VIGENTE de la normativa tributaria dominicana, no lo que dicen blogs antiguos.

CONTEXTO: ALOIO STUDIOS es una empresa pequeña de República Dominicana, en proceso de registrarse como SRL. Vende servicios de automatización de procesos con software propio, desarrollo web, contenido hecho con inteligencia artificial y agentes y chatbots, a pymes de RD y de otros países de Latinoamérica. También tendrá productos propios por suscripción mensual (software como servicio). Hoy factura poco (de 1 a 5 clientes). Tendrá agentes de IA que preparan borradores de impuestos y contabilidad; un humano siempre aprueba.

INVESTIGA:
1. Código Tributario (Ley 11-92) y TODAS sus modificaciones vigentes, en especial las de 2024, 2025 y 2026. Verifica si existe una Ley 30-26 y qué cambió exactamente, con sus fechas de entrada en vigor.
2. Impuesto Sobre la Renta para una SRL: tasa, anticipos, gastos deducibles, declaración anual (IR-2) y plazos.
3. ITBIS sobre servicios digitales, desarrollo de software, licencias, suscripciones (SaaS) y servicios de IA. ¿Qué pasa cuando el cliente está fuera de RD (exportación de servicios)? ¿Se cobra ITBIS, a qué tasa, y qué hay que probar?
4. Servicios digitales que ALOIO compra al exterior (IA por API, servidores, herramientas): ¿hay ITBIS o retención por pagos al exterior? ¿Cómo se declara?
5. Retenciones: a personas físicas (honorarios), entre empresas, al Estado; tasas vigentes hoy y desde cuándo.
6. Régimen Simplificado de Tributación (RST): requisitos, topes de ingresos vigentes, si una SRL nueva de servicios califica, ventajas y riesgos frente al régimen ordinario.
7. Normas Generales, Resoluciones y Avisos de la DGII de 2024 a 2026 que afecten a una empresa de servicios digitales o software. Para cada una: número, fecha, qué cambia y si amplió o interpretó una ley de forma distinta a como estaba escrita.
8. Calendario fiscal mensual y anual de una SRL (IT-1, IR-17, 606, 607, 608, IR-2, anticipos, TSS si aplica), con fechas límite.
9. Sanciones y recargos por declarar tarde o mal.

REGLAS:
- Usa primero fuentes oficiales: dgii.gov.do (normas, avisos, resoluciones y consultas), la Gaceta Oficial, la Consultoría Jurídica del Poder Ejecutivo y el Tribunal Constitucional. Usa blogs o firmas de contadores solo como apoyo, y dilo.
- Cada dato debe llevar su norma (número y fecha) y su enlace. Si no encuentras un dato o hay fuentes que se contradicen, dilo claramente y no lo supongas.
- Señala lo que haya cambiado en los últimos 12 meses y lo que tenga fecha futura.

ENTREGA:
- Una tabla por tema con: norma, fecha, qué dice, vigente o modificada (y por cuál), qué significa para ALOIO y el enlace oficial.
- Una lista de «trampas»: resoluciones o avisos que cambiaron lo que la ley decía.
- Una lista de preguntas que ALOIO debe confirmar con un contador colegiado antes de actuar.
- Todo en español.
```

## 2. Facturación electrónica (e-CF) y proveedor de servicios (PSFE)

```
Actúa como investigador especializado en la facturación electrónica de República Dominicana. La fecha de hoy es 30 de octubre de 2026. Necesito el estado VIGENTE.

CONTEXTO: ALOIO STUDIOS es una empresa pequeña de RD, en proceso de registrarse como SRL, que vende automatización de procesos con software propio a pymes. Quiere: (a) emitir sus propias facturas electrónicas; (b) ofrecer a sus clientes un servicio que automatice su facturación electrónica conectándose a un proveedor autorizado; y (c) más adelante, quizás convertirse en Proveedor de Servicios de Facturación Electrónica (PSFE).

INVESTIGA:
1. Ley 32-23 de Facturación Electrónica, su reglamento y todas las Normas Generales y Resoluciones de la DGII que la desarrollan o la modifican, con número y fecha.
2. El calendario de obligatoriedad por tipo de contribuyente (grandes, medianos, pequeños, micro, no clasificados, personas físicas) con las fechas vigentes hoy; si alguna fecha se aplazó, cuál y por qué norma.
3. Qué debe hacer una empresa nueva que nace después de esas fechas: ¿nace obligada a emitir e-CF?
4. Tipos de e-CF y cuándo se usa cada uno; facturas a clientes del exterior.
5. Requisitos para ser PSFE: inscripción, certificaciones técnicas, documentos de soporte, políticas exigidas (seguridad, contingencia, datos personales), responsabilidades y sanciones.
6. Cómo funciona la conexión técnica con la DGII y con los proveedores autorizados (certificado digital, pruebas de certificación).
7. Lista oficial actual de proveedores autorizados y si publican API para integradores.
8. Sanciones por no emitir o por emitir mal.

REGLAS:
- Fuentes oficiales primero: dgii.gov.do (sección de facturación electrónica, normas, avisos), Gaceta Oficial. Blogs solo como apoyo y señalados.
- Cada dato con su norma, su fecha y su enlace. Si algo no está claro o se contradice, dilo.
- Señala lo que cambió en los últimos 12 meses.

ENTREGA: tablas por tema (norma, fecha, qué dice, vigente o modificada, qué significa para ALOIO, enlace); las «trampas» (resoluciones que cambiaron lo que decía la ley); y las preguntas para confirmar con un contador. En español.
```

## 3. Derecho comercial y societario: SRL, registro, nombre y mipymes

```
Actúa como investigador de derecho comercial y societario de República Dominicana. La fecha de hoy es 30 de octubre de 2026. Necesito el estado VIGENTE.

CONTEXTO: ALOIO STUDIOS se va a registrar como Sociedad de Responsabilidad Limitada (SRL) con dos socios: uno con el 90 % y otro con el 10 %. El socio minoritario quizá aporte trabajo en vez de dinero. La empresa vende servicios digitales y software, y usa la marca pública «ByAloio».

INVESTIGA:
1. Ley 479-08 de Sociedades Comerciales y Empresas Individuales de Responsabilidad Limitada, y su modificación por la Ley 31-11, más cualquier cambio posterior: requisitos de una SRL (capital mínimo, número de socios, gerente, asambleas, libros, cuotas sociales).
2. Aportes en naturaleza y aportes en trabajo o industria: ¿se permiten en una SRL? Si no, qué alternativas legales hay (prestaciones accesorias, cesión de cuotas, pacto de socios).
3. Código de Comercio vigente: qué partes siguen aplicando a una SRL de servicios.
4. Registro Mercantil (Ley 3-02) y Cámara de Comercio y Producción: pasos, costos y plazos actuales para constituir una SRL; renovación.
5. ONAPI: registro de nombre comercial y marca (Ley 20-00), costos y plazos; si «ByAloio» y «ALOIO STUDIOS» deben registrarse aparte.
6. RNC ante la DGII y actividades económicas: cuál código corresponde a desarrollo de software, servicios de automatización y contenido digital.
7. Ley 488-08 de mipymes y su reglamento: registro, certificación y beneficios vigentes para una empresa nueva.
8. Normas o resoluciones de 2024 a 2026 del MICM, la ONAPI, las Cámaras o la DGII que cambiaron estos trámites (por ejemplo, ventanilla única o Formalízate).

REGLAS:
- Fuentes oficiales primero: Gaceta Oficial, Consultoría Jurídica del Poder Ejecutivo, onapi.gob.do, camarasantodomingo.do, micm.gob.do, dgii.gov.do, formalizate.gob.do. Blogs de abogados solo como apoyo y señalados.
- Cada dato con su norma, fecha y enlace. Si no encuentras algo o se contradice, dilo.

ENTREGA: tablas por tema (norma, fecha, qué dice, vigente o modificada, qué significa para ALOIO, enlace); la lista de pasos en orden para constituir la SRL con costos y plazos actuales; y preguntas para confirmar con un abogado. En español.
```

## 4. Contratos, trabajo, datos personales y comercio electrónico

```
Actúa como investigador legal de República Dominicana. La fecha de hoy es 30 de octubre de 2026. Necesito el estado VIGENTE de las normas que afectan a una empresa pequeña de servicios digitales que trabaja con inteligencia artificial.

CONTEXTO: ALOIO STUDIOS (SRL en formación) vende automatización, desarrollo web, chatbots y agentes de IA a pymes de RD y de Latinoamérica. Firma contratos de servicio, maneja datos de los clientes de sus clientes (nombres, teléfonos, conversaciones de WhatsApp e Instagram), cobra con enlaces de pago, y al principio contratará personas por proyecto en vez de empleados fijos.

INVESTIGA:
1. Protección de datos personales: Ley 172-13 y cualquier ley, proyecto aprobado o reglamento nuevo de 2024 a 2026. Qué debe tener una política de privacidad, consentimiento, transferencia de datos al exterior (servidores e IA en otros países) y sanciones.
2. Comercio electrónico, documentos y firmas digitales: Ley 126-02 y su reglamento; validez de contratos firmados en línea y de la aceptación por correo o WhatsApp.
3. Protección al consumidor: Ley 358-05 (Pro Consumidor) aplicada a servicios digitales y suscripciones: cobros recurrentes, cancelación, reembolsos.
4. Ciberdelitos: Ley 53-07 y cambios recientes, en lo que toca a guardar datos, auditorías de seguridad y pruebas de seguridad hechas con permiso.
5. Trabajo: Código de Trabajo (Ley 16-92) y Seguridad Social (Ley 87-01, TSS): diferencia legal entre contratista independiente y empleado, riesgos de que un contratista sea considerado empleado, y obligaciones al contratar al primer empleado. Si hay reforma laboral aprobada, su estado.
6. Regulación o guías oficiales sobre inteligencia artificial en RD (INDOTEL, OGTIC, estrategia nacional de IA, proyectos de ley) y si obligan a avisar que quien atiende es un asistente virtual.
7. Telecomunicaciones y mensajería: reglas de INDOTEL o de protección al usuario sobre mensajes comerciales automáticos por WhatsApp, SMS o llamadas.
8. Propiedad intelectual del software y del contenido hecho con IA: Ley 65-00 de Derecho de Autor; quién es dueño del código que ALOIO hace para un cliente.

REGLAS:
- Fuentes oficiales primero: Gaceta Oficial, Consultoría Jurídica del Poder Ejecutivo, Tribunal Constitucional, indotel.gob.do, proconsumidor.gob.do, mt.gob.do, tss.gob.do, ogtic.gob.do, onda.gob.do. Blogs de abogados solo como apoyo y señalados.
- Cada dato con su norma, fecha y enlace. Si no encuentras algo o se contradice, dilo.

ENTREGA: tablas por tema (norma, fecha, qué dice, vigente o modificada, qué significa para ALOIO, enlace); qué cláusulas deben llevar los contratos de servicio de ALOIO por ley; y preguntas para confirmar con un abogado. En español.
```

## 5. Cómo mantenerse al día: resoluciones que cambian leyes

```
Actúa como investigador de derecho administrativo y tributario de República Dominicana. La fecha de hoy es 30 de octubre de 2026.

CONTEXTO: Mi socio advierte que en República Dominicana las resoluciones, normas generales y avisos de las instituciones (sobre todo la DGII) a menudo amplían o cambian lo que las leyes no dejaban claro. Mi empresa, ALOIO STUDIOS, tendrá agentes de inteligencia artificial que vigilan esos cambios y preparan borradores de impuestos, contratos y trámites; un humano siempre aprueba. Necesito que esos agentes sepan cómo funciona el sistema y dónde mirar.

INVESTIGA:
1. Jerarquía de las normas en RD: Constitución, leyes, decretos, reglamentos, normas generales, resoluciones, avisos y consultas de la DGII. ¿Qué vale más cuando se contradicen?
2. Qué fuerza tienen las consultas o respuestas de la DGII (si son vinculantes y para quién).
3. Casos de 2020 a 2026 en que el Tribunal Constitucional o el Tribunal Superior Administrativo anularon o limitaron normas o resoluciones de la DGII u otras instituciones por ir más allá de la ley. Con número de sentencia, fecha y enlace.
4. Cómo y dónde se publican oficialmente los cambios: Gaceta Oficial, secciones de la DGII (normas, avisos, resoluciones, consultas públicas), Congreso Nacional (proyectos en trámite), Consultoría Jurídica. Si alguna tiene suscripción o canal de avisos.
5. Proyectos de ley o reformas en trámite a octubre de 2026 que puedan afectar a una empresa de servicios digitales: reforma fiscal, protección de datos, IA, laboral.
6. Una rutina recomendada de vigilancia semanal y mensual para una empresa pequeña: qué páginas revisar, qué buscar y cómo registrar cada cambio.

REGLAS:
- Fuentes oficiales primero: tribunalconstitucional.gob.do, poderjudicial.gob.do, dgii.gov.do, consultoria.gov.do, camaradediputados.gob.do, senadord.gob.do. Doctrina o firmas de abogados solo como apoyo y señaladas.
- Cada dato con su fuente, fecha y enlace. Si no encuentras algo, dilo y no lo supongas.

ENTREGA: la jerarquía explicada en lenguaje llano; la tabla de sentencias; la lista de fuentes oficiales para vigilar con su enlace y cada cuánto revisarlas; y los proyectos en trámite con su estado. En español.
```
