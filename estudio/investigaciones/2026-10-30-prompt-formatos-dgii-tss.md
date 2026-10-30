# Prompt para Gemini Deep Research: formatos de la DGII, TSS, plazos y adaptación de headcount

Pedido de Gregory el 2026-10-30. Cubre lo que no trajo la investigación legal (`2026-10-30-marco-legal-rd-filtro.md`): el detalle técnico para que Mei Mei e Ijichi preparen los reportes solos, los números de salario y TSS, la regla de los plazos y qué hay que cambiar de las skills de headcount para República Dominicana. Se pega completo en una investigación nueva de Gemini.

```
Actúa como investigador contable y tributario de República Dominicana, con conocimiento técnico de sistemas. La fecha de hoy es 30 de octubre de 2026. Necesito datos VIGENTES y exactos, sacados de las fuentes oficiales.

CONTEXTO: ALOIO STUDIOS es una SRL pequeña en formación en República Dominicana que vende automatización, desarrollo web, agentes de IA y software por suscripción a pymes de RD y de Latinoamérica. Tendrá agentes de inteligencia artificial que preparan en borrador sus reportes y declaraciones a la DGII y a la TSS; un contador colegiado los revisa y un humano aprueba antes de presentar. Para programar esos agentes necesito el detalle técnico exacto, no explicaciones generales.

PARTE 1. FORMATOS DE ENVÍO DE DATOS DE LA DGII
Para cada uno de estos: Formato 606 (compras de bienes y servicios), 607 (ventas), 608 (comprobantes anulados), 609 (pagos al exterior) y el formulario IR-17 (otras retenciones):
1. La norma que lo regula y su versión vigente (número, fecha, y si hubo cambios en 2025 o 2026, incluidos los de la Ley 30-26 y la Norma General 02-2026).
2. La estructura completa: cada campo en orden, su nombre oficial, tipo de dato, largo, formato (fechas, montos, decimales), si es obligatorio y los valores permitidos (por ejemplo, tipos de bienes y servicios, tipos de retención, formas de pago, tipos de anulación, tipos de renta del 609).
3. Cómo se envía: la herramienta oficial (plantilla de Excel, archivo de texto, carga en la Oficina Virtual), el formato del archivo, el nombre que debe tener, y las validaciones que hace la DGII al recibirlo y los errores más comunes.
4. Cuándo vence, quién está obligado, si se envía aunque no haya movimientos (envío en cero) y cómo se corrige uno enviado con error.
5. Qué cambia con la facturación electrónica: si la DGII llena sola el 606 o el 607 con los e-CF recibidos y emitidos, desde cuándo, y qué tiene que seguir reportando el contribuyente a mano. Igual para el IT-1.
6. Los enlaces oficiales de las guías, instructivos, plantillas y esquemas para descargar.

PARTE 2. SALARIO MÍNIMO Y TSS, EN NÚMEROS
1. Salario mínimo vigente hoy para el sector privado no sectorizado, por tamaño de empresa (micro, pequeña, mediana, grande), con la resolución del Comité Nacional de Salarios que lo fija, su fecha y si hay un aumento ya aprobado con fecha futura.
2. Cuál salario mínimo se usa como base para multas tributarias y laborales (las que se cuentan en «salarios mínimos»), si es distinto del anterior.
3. TSS: porcentajes vigentes que paga el empleador y el trabajador para salud (SFS), pensiones (SVDS), riesgos laborales (SRL) e INFOTEP; los topes de salario cotizable de cada uno en pesos; la resolución del CNSS que los fija; y desde cuándo rigen.
4. El salario exento del ISR para asalariados hoy y desde 2027 con la Ley 30-26, con la escala completa en pesos.
5. Cómo se calcula y se paga la TSS: plazo exacto, recargos por pagar tarde, y qué pasa si un socio cobra sueldo.

PARTE 3. PLAZOS QUE CAEN EN FIN DE SEMANA O FERIADO
1. Qué dice la ley (Código Tributario, Ley 11-92, y cualquier norma de la DGII) cuando el último día para declarar o pagar cae sábado, domingo o feriado: ¿pasa al siguiente día hábil? Cita el artículo.
2. La misma regla para la TSS y para el Ministerio de Trabajo.
3. Los feriados oficiales de 2026 y 2027 en República Dominicana, con la regla de traslado de feriados (Ley 139-97) y cuáles se trasladan a lunes. Indica si la DGII publica un calendario fiscal anual oficial y dónde.
4. Si existe un calendario oficial de vencimientos de la DGII para 2027.

PARTE 4. ADAPTAR A REPÚBLICA DOMINICANA UNAS SKILLS PENSADAS PARA ESTADOS UNIDOS
Usaremos skills del repositorio público github.com/cbrock84/headcount (licencia MIT) sobre estos temas: economía por unidad (unit economics), modelos financieros, contabilidad de costos por proyecto y por cliente, controles internos y cumplimiento normativo. Revisa ese repositorio si puedes y, para cada tema:
1. Qué conceptos, normas o prácticas de Estados Unidos usa o da por supuestos (por ejemplo: US GAAP, IRS, formularios 1099 o W-2, sales tax por estado, Sarbanes-Oxley, leyes estatales, nómina de EE. UU.).
2. Cuál es el equivalente en República Dominicana: normas contables vigentes para una pyme (NIIF completas o NIIF para Pymes según el ICPARD y su fecha de adopción), DGII, ITBIS, retenciones, TSS, libros y registros que exige la Ley 479-08, y si una SRL de software tiene obligaciones de prevención de lavado de activos (Ley 155-17) o de otro regulador.
3. Qué se puede usar igual, qué hay que cambiar y qué hay que quitar.

REGLAS:
- Usa primero fuentes oficiales: dgii.gov.do (Formatos de Envío de Datos, normas, avisos, guías, Oficina Virtual), tss.gob.do, cnss.gob.do, mt.gob.do, el Comité Nacional de Salarios, consultoria.gov.do, icpard.org y el repositorio de GitHub indicado. Usa blogs o firmas contables solo como apoyo y dilo.
- Cada dato con su norma o fuente oficial, su fecha y su enlace. Copia los nombres de los campos tal como los escribe la DGII.
- Si no encuentras un dato, o hay fuentes que se contradicen, dilo claramente. No supongas ni redondees.
- Cuida que los montos en pesos queden completos y legibles (por ejemplo, RD$ 25,000.00), sin símbolos rotos.

ENTREGA:
- Parte 1: una tabla por formato con todos sus campos (orden, nombre oficial, tipo, largo, formato, obligatorio, valores permitidos) y un ejemplo de una fila llena para una empresa de software.
- Parte 2: una tabla de números vigentes con su resolución y fecha.
- Parte 3: la regla de los plazos con su artículo y la lista de feriados de 2026 y 2027.
- Parte 4: una tabla por tema con lo de EE. UU., su equivalente en RD y qué hacer (usar, cambiar o quitar).
- Al final, la lista de lo que conviene confirmar con un contador colegiado.
- Todo en español.
```
