# Formalización de ALOIO STUDIOS (República Dominicana)

> Estado al 2026-10-26: **nada formalizado todavía** (dicho por Gregory).
> Información sacada de la guía de la DGII «Cómo formalizar tu negocio» y de un artículo sobre facturación electrónica; los costos y plazos pueden haber cambiado. **Confirmar con un contador o abogado antes de pagar o firmar.** Esto no es asesoría legal ni fiscal.

## Decisión previa (pendiente de Gregory)
¿Empezar como **persona física** con actividad comercial o constituir una **sociedad** (formas que menciona la DGII: SRL, EIRL, SA y SAS)? El trámite único en línea «Formalízate» (formalizate.gob.do, del Ministerio de Industria, Comercio y MiPymes) solo aplica a personas físicas, EIRL y SRL.
Forma elegida: **SRL**, Gregory 90 % y Yan Hernández 10 % (D-0028, 2026-10-27). Estatutos y derechos del socio: revisar con el abogado.

## Lista de lo que no se puede olvidar (2026-10-29)
Documento completo: [Formalizar ALOIO STUDIOS, S.R.L.: lo que no se puede olvidar](https://claude.ai/artifact/3mc4yFGNmFspkrVsnPvUUh). Lo más importante:
- **Socios:** la SRL necesita al menos 2 (Gregory y Yan cumplen).
- **Capital:** mínimo RD$100.000, suscrito y pagado completo y depositado en un banco antes del Registro Mercantil; impuesto de constitución del 1 %.
- **Aporte de Yan:** la ley no permite aportar trabajo como capital (solo como prestaciones accesorias). Resolver el FALTA de D-0028 antes de firmar.
- **Objeto social amplio:** software y suscripciones, automatización e IA, proveedor de facturación electrónica, web y contenido, alojamiento y datos, capacitación. Pixel Fund: preguntar si va en esta SRL.
- **RNC:** una actividad principal y hasta cinco secundarias (CIIU); principal propuesta: desarrollo de software (requisito para ser PSFE, D-0078). Las obligaciones corren desde la fecha de inicio declarada.
- **Programas:** decidir con el abogado cómo pasan a la empresa (aporte, licencia o cesión): ByAloio, ADJUDICADO, Pixel Fund, Reels Studio y J-ROD.
- **Domicilio:** se usará en Twilio, Meta, la web del proveedor y las facturas.

| Orden | Trámite | Dónde | Qué pide (resumen) | Costo y tiempo que indica la guía |
| --- | --- | --- | --- | --- |
| 1 | Nombre comercial | ONAPI, portal E-SERPI | Nombre y actividades a proteger, datos y cédula del titular, pago con tarjeta | RD$4,775 · 1 día laborable (2 si hay objeción) |
| 2 | Registro mercantil | Cámara de Comercio y Producción | Formulario según el tipo de sociedad, estatutos, identificación de los socios, certificado de ONAPI, formulario RC-02 | Según tarifario de Fedocámaras · 24 horas desde el pago |
| 3 | RNC | DGII, Oficina Virtual | Persona responsable de impuestos, actividad económica (código CIIU), formulario RC-02 | 1 % del capital social autorizado · 6 días laborables |

Para una persona física, los requisitos cambian: FALTA verificar con la DGII.

## Facturación electrónica (e-CF)
- Según un artículo de Siempre al Día, las micro y pequeñas empresas y los «no clasificados» tenían como fecha límite el **15 de mayo de 2026**; ya pasó, así que un negocio nuevo debería **empezar facturando electrónicamente** (coincide con lo que investigó ADJUDICADO).
- Pasos que indica: solicitar la habilitación como emisor electrónico ante la DGII, tener un sistema que genere los archivos exigidos con firma digital y completar las pruebas y la certificación.
- Confirmar con la DGII o un contador qué aplica a una empresa nueva.
- **Ojo (2026-10-27):** la investigación de Gemini (`estudio/investigaciones/2026-10-27-guia-operativa-filtro.md`) dice que la fecha límite para micro y pequeñas pasó al **15 de noviembre de 2026** y que quien se inscribe nuevo tiene 120 días desde su inscripción. Las dos fuentes no coinciden: confirmar.
- **Resuelto (2026-10-29):** la fecha vigente es el **15 de noviembre de 2026** (Aviso 06-26 de la DGII, prórroga de seis meses; reiterada el 17 de agosto de 2026). Fuentes: Edicom, Alegra y Siempre al Día (ver el documento «El espectro completo de ALOIO»).
- Costos de referencia de esa investigación (por confirmar): SRL con capital de RD$100,000 ≈ RD$9,005 en tasas, nombre comercial incluido; cada marca denominativa ≈ RD$6,930 por clase (ByAloio y ADJUDICADO).

## Proveedor de facturación electrónica (Sterling García y la meta de ser PSFE)
- **Hoy (dicho por Gregory el 2026-10-29):** su amigo **Sterling García**, proveedor de facturación electrónica, le ofreció ser el proveedor de ALOIO. Todavía no se conecta su API porque no hay clientes.
- **Meta a futuro (D-0078):** que ALOIO sea **Proveedor de Servicios de Facturación Electrónica (PSFE)** autorizado por la DGII. Dos razones de Gregory: quedarse con el margen que hoy sería del proveedor y vender ese servicio a clientes. No está en planes inmediatos.
- **Lo que pide la DGII** (Guía básica del PSFE, DGII): RNC inscrito y activo; clave de la Oficina Virtual; **ser antes emisor electrónico autorizado y certificado**; certificado digital de persona física para procedimientos tributarios; **actividad económica de venta o desarrollo de aplicaciones informáticas**; estar al día con las obligaciones formales y sustantivas; cumplir las exigencias técnicas y presentar la documentación de soporte. La guía **no pide antigüedad ni un mínimo de clientes**.
- **Documentos de soporte** (DGII, junio de 2025): política de seguridad, política de contingencia, política pública de protección de datos (Ley 172-13) en la web, vías de asistencia con tiempos de respuesta, contacto para la DGII, bitácora de eventos, respaldo y recuperación, página web activa y, si se tiene, una certificación de seguridad como ISO 27001.
- **El software** (Norma General 10-21): emitir, consultar y usar e-CF; intercambio en XML por API REST sobre HTTPS; pasar las pruebas de certificación de la DGII. Servicios mínimos: almacenamiento seguro de datos, comprobantes y certificados; disponibilidad comprometida; mesa de ayuda; firma de cada e-CF con el certificado del cliente.
- **Responsabilidad:** el PSFE responde según la Ley 32-23 por el uso indebido de la información a la que accede.
- **Para no cerrarse la puerta (importante al registrar):** al pedir el RNC de la SRL, incluir entre las actividades económicas el **desarrollo y venta de aplicaciones informáticas**.
- Ruta propuesta: 1) SRL y RNC con esa actividad; 2) ALOIO factura como emisor electrónico con Sterling García como proveedor; 3) construir la plataforma propia, reutilizando lo que ADJUDICADO ya hace con e-CF; 4) documentos de soporte y pruebas de la DGII; 5) pasar clientes a la plataforma propia. Sterling es amigo y sería competencia: conviene hablarlo con él a tiempo (por ejemplo, una alianza mientras tanto).

- [ ] Abrir una cuenta para cobrar diagnósticos y proyectos.
- [ ] Habilitarse como emisor electrónico.
- [ ] Registrar la marca y la firma «ByAloio» (confirmar con ONAPI si corresponde un registro distinto al nombre comercial).
- [ ] Definir el catálogo final de servicios y, solo entonces, los paquetes.

## Fuentes
- DGII, «Cómo formalizar tu negocio» (PDF): https://dgii.gov.do/publicacionesOficiales/bibliotecaVirtual/contribuyentes/rnc/Documents/Como-formalizar-tu-negocio.pdf
- Siempre al Día, facturación electrónica para micro y pequeñas empresas: https://siemprealdia.co/republica-dominicana/impuestos/facturacion-electronica-para-micro-y-pequenas-empresas/

## Cobrar con enlace de pago (D-0099, 2026-10-30)
Sin Stripe (no abre cuentas a empresas de RD). Candidatos: Link de Pagos de AZUL (Banco Popular) para clientes de RD y PayPal para clientes de afuera; botón de pago de CardNET si hay página web. Requisitos y comisiones: FALTA, preguntar al abrir la cuenta para cobrar.

## Investigación legal y tributaria del 2026-10-30
Informe de Gemini y su filtro: `estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`. Lo principal para formalizar:
- **Aporte de Yan:** la ley no admite trabajo como capital. Camino propuesto: Yan paga su 10 % del capital, su trabajo va en los estatutos como prestaciones accesorias (Ley 479-08, art. 22) y un pacto de socios dice qué pasa si sale antes de tiempo. Lo redacta el abogado.
- **Pasos:** nombre comercial en ONAPI, estatutos, impuesto de constitución (se deroga desde 2027 por la Ley 30-26), registro mercantil, RNC, certificado digital y alta como emisor electrónico, marca «ByAloio», cuenta bancaria y certificación MIPYME. **Costos: FALTA** (en el informe salieron dañados o se contradicen).
- **Factura electrónica:** las empresas nuevas tienen 120 días desde su inscripción; el informe recomienda emitir e-CF desde la primera factura, y con la Norma General 02-2026 (vigente desde el 16-sep-2026) los clientes empresas ya no retienen el 30 % del ITBIS.
- **Régimen:** decidir con el contador el régimen simplificado o el ordinario para 2027 antes de finales de diciembre de 2026.
