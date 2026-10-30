# Filtro de la segunda investigación: formatos de la DGII, TSS, plazos y headcount (2026-10-30)

Lectura del informe de Gemini (`2026-10-30-formatos-dgii-tss-gemini.md`), comparado con el filtro legal del mismo día (`2026-10-30-marco-legal-rd-filtro.md`) y con una comprobación rápida en la web. Sirve para las skills de Mei Mei, Ijichi, Beans y Cheadle y para adaptar headcount en Gedo Mazo. **Nada reemplaza al contador:** lo marcado «verificar» se confirma con él o con la fuente oficial antes de usarlo.

## Lo que se comprobó el 2026-10-30
- **Salario mínimo nacional de la TSS: RD$23,223.00 desde el 1-feb-2026** (Resolución 01-2025 de la TSS; aviso en presidencia.gob.do). Con él, los topes: riesgos laborales RD$92,892, salud RD$232,230 y pensiones RD$464,460.
- **Salario mínimo por tamaño de empresa desde el 1-feb-2026:** de RD$16,993.20 (microempresa) a RD$29,988.00 (grande) (Resolución CNS-01-2025).
- **Escala del ISR de asalariados 2027 (Ley 30-26, art. 10):** exento hasta RD$480,000 al año (RD$40,000 al mes), cinco tramos con uno nuevo del 27 %. En 2026 sigue la de RD$416,220. La DGII dijo que no es retroactiva.
- **La regalía pascual (salario de Navidad)** queda exenta del ISR aunque pase de cinco salarios mínimos (Ley 30-26, art. 33).
- Las cuotas fijas de los tramos y el costo completo de un empleado (tablas del informe) se recalcularon y cuadran.

## Lo que se usa
1. **Estructura campo por campo de los formatos 606 (23 campos), 607, 608 y 609 y del IR-17 con su anexo R9C:** archivos de texto con campos separados por «|», periodos AAAAMM, fechas AAAAMMDD, montos con punto decimal y sin separador de miles; se validan con la herramienta de pre-validación de la DGII y se suben a la Oficina Virtual. Base de las skills de Mei Mei (606) e Ijichi (607 a 609 e IR-17). Verificar cada campo contra la guía oficial de la DGII al escribir la skill.
2. **Con factura electrónica, menos trabajo:** quien emite solo e-CF no manda el 607 (la DGII ya tiene cada factura); el 606 sí se manda siempre, con las facturas recibidas en papel y electrónicas. Refuerza la recomendación de emitir e-CF desde la primera factura. Verificar con el contador.
3. **Pagos al exterior (Anthropic, Hostinger y otros):** comprobante E47 (o B17), se registran en el 606 con el propio RNC de ALOIO y sin retención, y la retención del 15 % va en el 609 (con el código del país) y en el IR-17.
4. **Compras a crédito con retención:** la misma factura se manda dos veces en el 606: el mes en que se emite (sin retención) y el mes en que se paga (con la retención).
5. **Regla de los plazos:** si el día 10, 15 o 20 cae sábado, domingo o feriado, pasa al siguiente día hábil (Código Tributario). La TSS se paga dentro de los tres primeros días hábiles. Los feriados se mueven según la Ley 139-97 (los de martes y miércoles al lunes anterior; los de jueves y viernes al lunes siguiente; los religiosos y la Independencia no se mueven).
6. **Calendario de vencimientos 2026 y 2027 ya calculado mes por mes**, con feriados. Fechas que tocan a ALOIO:
   - **Lunes 16-nov-2026:** el plazo de la factura electrónica de pequeños y micro (el 15 cae domingo; verificar si la DGII aplica el corrimiento a este plazo).
   - **Jueves 31-dic-2026:** cierra la amnistía fiscal de la Ley 30-26.
   - **Viernes 26-feb-2027:** último día hábil de febrero; el régimen simplificado (RST) para 2027 se pide 60 días antes, hacia finales de diciembre de 2026.
   - **Abril de 2027:** la declaración anual IR-2 de 2026, si la empresa ya existe al cierre.
   Base de la skill de calendario fiscal de Ijichi; Ego puede usarla para avisos.
7. **Costo real de un empleado:** entre 1.36 y 1.39 veces el sueldo (TSS, INFOTEP, regalía, vacaciones y cesantía), más el 10 % de las utilidades si hay ganancias. Base para Nanami y para cualquier decisión de contratar. Con contratistas por proyecto: retención del 15 % de ISR y del 100 % del ITBIS, sin cargas de TSS.
8. **Reforma laboral:** no es ley; la cesantía sigue igual. No se cambian provisiones.
9. **Adaptar headcount a RD:**
   - **Finanzas:** NIIF para Pymes (ICPARD) en vez de las normas contables de EE. UU.; antes de recomendar el RST, tres frenos: que ningún socio sea empresa ni viva fuera, el punto de equilibrio (el 7 % sobre lo facturado equivale al 27 % de ganancia cuando el margen es del 25.9 %) y la retención del ITBIS que harían los clientes; en el costo de la IA y la nube, sumar el 15 % de retención.
   - **Personas:** reemplazar los costos de nómina de EE. UU. por la fórmula dominicana del punto 7; la regla de que al menos el 80 % de los empleados sean dominicanos; el cuidado con los contratistas que en la práctica son empleados.
   - **Legal:** una SRL no puede dar cuotas a cambio de trabajo futuro (nada de «sweat equity»); para Yan, prestaciones accesorias y pacto de socios (coincide con el filtro legal). Hasta 50 socios; para vender cuotas a alguien de fuera hace falta el 75 %.
   - **Tecnología y datos:** las reglas de la factura electrónica para el software y la Ley 172-13 para enviar datos a servidores fuera del país.
   - La skill `tax` de headcount queda fuera (es de EE. UU.), como ya estaba decidido.

## Lo que está mal o incompleto en el informe
- **Marcas sueltas** en varias tablas (`[span_..]`, fórmulas a medio convertir). Al copiar a una skill, se limpian.
- **Fuentes:** la mayoría son Siempre Al Día, Alegra y el foro de ayuda de la DGII; las oficiales (dgii.gov.do) son menos. Cada campo y cada fecha se confirma en la guía oficial antes de usarlo.
- **Tamaño de headcount:** el informe dice «más de 125 skills»; nuestra revisión contó 172. No cambia nada; se usa nuestro conteo.
- **Día del Trabajo 2027:** cae sábado y el informe lo pasa al lunes 3 por una «Ordenanza 02-2026» que no se comprobó; la Ley 139-97 no mueve los sábados. Verificar.
- **Riesgos laborales:** la tasa del empleador depende de la clase de riesgo (el informe usa 1.10 % a 1.30 %); confirmar la de ALOIO al inscribirse en la TSS.
- **RST e ITBIS:** el informe repite que en el RST los clientes empresas retienen todo el ITBIS, mientras que el 7 % del RST incluye el ITBIS. Es justo la pregunta para el contador del filtro legal.

## Qué falta para las skills de República Dominicana
Con las dos investigaciones, el contenido está casi completo. Falta:
1. Comprobar en las guías oficiales de la DGII los campos de cada formato y los catálogos de códigos (se hace al escribir cada skill).
2. Las respuestas del contador: régimen simplificado u ordinario, el 15 % de los pagos al exterior, la exportación de servicios cobrada por enlace de pago y el 607 con factura electrónica.
3. Los datos de ALOIO que todavía no existen: domicilio, RNC, clase de riesgo en la TSS y proveedor de factura electrónica.
4. Los costos de constitución (FALTA desde el filtro legal).
