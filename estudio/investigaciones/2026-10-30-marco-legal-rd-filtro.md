# Filtro de la investigación legal y tributaria de RD (2026-10-30)

Lectura del informe de Gemini (`2026-10-30-marco-legal-rd-gemini.md`), comparado con lo decidido en el cerebro y con una comprobación rápida en la web el mismo día. Sirve para las skills de Finanzas (Nanami, Mei Mei, Ijichi) y de Legal y registro (Kurapika, Beans, Cheadle). **Nada de esto reemplaza al contador ni al abogado:** lo marcado «verificar» se confirma con ellos o con la fuente oficial antes de usarlo.

## Lo que se comprobó el 2026-10-30
- **Ley 30-26**, promulgada el 18-jun-2026: la retención sobre pagos al exterior por licencias de software, publicidad en línea y almacenamiento de datos bajó del 27 % al 15 % (Presidencia y Ministerio de Hacienda). La DGII la aplica desde el 1-jul-2026.
- **Norma General 02-2026:** quita la retención del 30 % del ITBIS cuando el proveedor es una empresa emisora electrónica y factura con e-CF. **Vigente desde el 16-sep-2026** (el informe dice julio: está mal). No aplica a proveedores en el régimen simplificado (RST) ni a personas físicas.
- **Factura electrónica:** el plazo de pequeños, micro y no clasificados vence el **15-nov-2026** (Aviso 06-26) y la DGII dijo que no habrá otra prórroga. Las empresas nuevas tienen 120 días desde su inscripción. Coincide con D-0105.

## Lo que se usa
1. **Jerarquía de las normas en cinco niveles** (Constitución, leyes, decretos, normas generales, avisos y resoluciones) y la regla para los agentes: el sistema de la DGII obliga a seguir el aviso vigente, pero si un aviso o una norma contradice la ley, el agente avisa y decide un humano. Base para la skill de Ijichi y Beans.
2. **Rutina de vigilancia:** semanal los lunes (avisos, normas y resoluciones de la DGII, portal e-CF, Consultoría Jurídica) y mensual (consultas públicas de la DGII, Congreso, Tribunal Constitucional, Trabajo y TSS), con un registro de cada cambio y su nivel. Ningún cambio en las reglas de los agentes sin aprobación (nivel 1, D-0057).
3. **Calendario fiscal de una SRL** (TSS día 3, IR-17 y 609 día 10, 606 y 607 día 15, IT-1 día 20, IR-2 a los 120 días del cierre). Para Mei Mei e Ijichi.
4. **Tipos de e-CF** (E31 a E47) y su uso en ALOIO: E31 a empresas, E32 a consumidores, E46 a clientes del exterior con ITBIS 0 %, E47 para pagos al exterior.
5. **Exportación de servicios:** a clientes fuera de RD se factura con ITBIS 0 %, guardando el contrato con su domicilio y el comprobante del pago.
6. **ALOIO puede vender automatización de facturación conectándose a un proveedor autorizado sin ser PSFE** (coincide con D-0078). Verificar con el contador: el informe lo deduce porque la ley no lo exige, no cita una norma que lo diga.
7. **El socio del 10 %:** la ley no permite aportar trabajo como capital (coincide con `estudio/formalizacion.md`). Camino: Yan paga su 10 % del capital, los estatutos fijan su trabajo como «prestaciones accesorias» y un pacto de socios dice qué pasa si se va antes de tiempo. Hay un anteproyecto (junio de 2026) que permitiría aportar trabajo, pero no es ley.
8. **Nueve cláusulas para los contratos de servicio** (datos personales y transferencia a servidores del exterior, propiedad del código base de ALOIO, contenido hecho con IA, permiso escrito para entrar a los sistemas del cliente, mensajes con permiso del destinatario, impuestos y e-CF, suscripción y baja, límite de responsabilidad, aceptación electrónica). Para Cheadle; las redacta y revisa un abogado.
9. **Contratistas por proyecto:** sin horario fijo, sin exclusividad, con sus herramientas y por entregable; si no, un juez puede tratarlos como empleados. Retención del 15 % de ISR y del 100 % del ITBIS.
10. **Datos personales (Ley 172-13):** ALOIO es encargado del tratamiento de los datos de los clientes de sus clientes; hace falta un acuerdo de datos con cada cliente y consentimiento para enviarlos a servidores e IA fuera del país.
11. **Reforma laboral:** no es ley (reintroducida en el Senado el 27-ago-2026). No se aplica nada de ella.

## Lo que está mal o incompleto en el informe
- **Montos dañados:** varias cifras salieron rotas en el documento (aparecen como «RD[]»): el mínimo exento del ISR de personas físicas, el reparto del capital, la tarifa de la Cámara, la contribución de salida. Además, el costo de ONAPI se contradice (RD$4,755 en un lugar, RD$5,735 y RD$9,500 en otro). **Todos los costos de constitución: FALTA, confirmar en las fuentes oficiales.**
- **Fecha de la Norma General 02-2026:** dice julio; es el 16-sep-2026.
- **Reglamento de la Ley 30-26:** el informe lo da por vigente; una fuente de octubre lo trata como borrador en consulta. Verificar si ya se publicó.
- **Códigos de actividad del RNC (729201 y 722001):** salen de la Comunidad de Ayuda de la DGII, que según el propio informe no es vinculante. Confirmar en el catálogo oficial al registrar.
- **Sentencias del Tribunal Constitucional** (TC/0271/21, TC/1003/23, TC/1197/24, TC/0495/26): no se comprobaron. Verificar antes de citarlas.
- **Fuentes:** muchas son blogs de software contable (Alegra, Siempre Al Día) y el foro de ayuda de la DGII. Sirven de pista; la regla de los agentes es ir al texto oficial.
- **Aviso de asistente virtual:** el informe lo llama «estándar obligatorio», pero también dice que ninguna ley lo exige. Es una recomendación, no una obligación.
- **Pasarelas:** menciona Stripe, que no está disponible para empresas de RD (D-0099).

## Lo que cambia o hay que decidir
1. **Recepción y la IA (toca D-0103).** Decidimos que Hinata dice que es asistente virtual solo si se lo preguntan. El informe recomienda decirlo al empezar, por la ley de protección al consumidor y la de datos personales, aunque ninguna ley lo exige expresamente. Preguntar al abogado; la decisión es de Gregory.
2. **Régimen simplificado (RST) o régimen ordinario.** El RST cobra 7 % sobre lo facturado, sin descontar gastos, y hace que los clientes empresas le retengan todo el ITBIS; el ordinario, con e-CF, evita la retención del 30 %. Según el informe, el RST se pide 60 días antes del último día hábil de febrero: para 2027 sería hacia finales de diciembre de 2026. Decidir con el contador antes de esa fecha.
3. **Costo de la IA y los servidores del exterior.** Al pagar a Anthropic, a Hostinger o a otros proveedores de fuera, la ley pide retener el 15 %; como ellos cobran completo por tarjeta, en la práctica ese 15 % lo pone ALOIO y lo declara en el IR-17. Ejemplo: con el tope de 50 USD al mes de Ego, serían unos 7.50 USD más al mes. Confirmar con el contador y, si aplica, sumarlo a `estudio/costos-fijos.md`.
4. **Cierre fiscal al 31 de diciembre** y **e-CF desde la primera factura**: el informe lo recomienda por los beneficios de microempresa y la Norma 02-2026. Confirmar con el contador al redactar los estatutos.
5. **Certificación MIPYME** (gratis en el MICM): da acceso a compras del Estado y respalda la exención de anticipos de 2027. Agregar a los pasos de formalización.

## Preguntas para el contador (resumen)
- ¿RST u ordinario para 2027, con la mezcla de clientes de RD y del exterior?
- ¿Cómo se registra el 15 % de los pagos a proveedores de IA y servidores del exterior para que el gasto sea deducible?
- ¿Cierre al 31 de diciembre y emisor electrónico desde la inscripción?
- ¿Qué pide la DGII para probar una exportación de servicios cobrada por enlace de pago?
- Al automatizar la facturación de un cliente, ¿quién guarda su certificado digital para que la responsabilidad sea suya y del proveedor autorizado, no de ALOIO?

## Preguntas para el abogado (resumen)
- Cómo redactar las prestaciones accesorias de Yan y el pacto de socios.
- Mayorías de los estatutos y quién es dueño de la marca «ByAloio».
- Si hay que avisar al inicio que atiende un asistente virtual.
- Modelo de contrato con contratistas y acuerdo de datos con clientes que manejan datos de salud o financieros.
