---
name: "finanzas:impuestos-rd"
description: "Las reglas de impuestos de República Dominicana para una SRL de software y servicios digitales: ISR, ITBIS, exportación de servicios, retenciones, pagos al exterior, régimen simplificado y recargos. Usar cuando Ijichi prepara una declaración, cuando hay que saber qué impuesto lleva una venta o un pago, o cuando se compara el régimen simplificado con el ordinario."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: headcount (cbrock84/headcount, commit 7d3ddf1), finance:tax y legal-risk:regulatory-compliance"
licencia: "Propia de ALOIO STUDIOS; el oficio de base es MIT (gedo-mazo/licencias/headcount.txt)"
fuentes: "estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md; estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md; Ley 11-92 y Ley 30-26; Reglamento 293-11; Decreto 265-19; Norma General 02-2026"
limites: "Prepara borradores y explica; no presenta, no paga y no entra a la Oficina Virtual de la DGII. El régimen, la deducibilidad y todo caso dudoso los confirma un contador colegiado antes de que Gregory apruebe."
escaneo: "pendiente"
---

# Impuestos en República Dominicana

Se usa **junto con `finanzas:tax`**, que enseña el oficio: qué crea una obligación, por qué el calendario es la mitad del trabajo y cómo se conecta con el resto de las finanzas. Esta skill reemplaza las reglas de Estados Unidos de esa skill por las dominicanas. Para las fechas, `finanzas:calendario-fiscal-rd`; para los reportes, `finanzas:formatos-dgii`.

## Antes de responder
1. ¿En qué régimen está ALOIO (ordinario o simplificado)? Hoy: **FALTA** (lo decide Gregory con el contador antes de finales de diciembre de 2026).
2. ¿El cliente o el proveedor es de RD o del exterior? ¿Es empresa o persona física? ¿Emite factura electrónica?
3. ¿Qué fecha tiene la operación? Varias reglas cambiaron el 18-jun-2026, el 1-jul-2026 y el 16-sep-2026, y otras cambian el 1-ene-2027.

## Impuesto sobre la renta (ISR) de la SRL
- Tasa general: **27 %** de la renta neta (Código Tributario, art. 297). La tasa transitoria del 30 % de la Ley 30-26 (2026 a 2028) es solo para ingresos desde RD$1,000 millones al año: no aplica a ALOIO.
- Se deducen los gastos necesarios para producir la renta con su comprobante válido y con las retenciones hechas y pagadas.
- Anticipos: el informe dice que las microempresas quedan exentas desde 2027 (Ley 30-26). **Verificar** con el contador.
- Declaración anual IR-2: hasta 120 días después del cierre (cierre recomendado: 31 de diciembre).

## ITBIS
- Tasa general **18 %**. Los servicios de automatización, web, agentes de IA y suscripciones vendidos en RD lo llevan.
- **Exportación de servicios: 0 %** (Reglamento 293-11, art. 14, literal j). Condiciones: se presta desde RD y se usa solo afuera, para alguien que no vive ni está domiciliado en RD. Pruebas: contrato o términos con el domicilio del cliente, comprobante del pago que entró, factura E46. Qué exige la DGII cuando se cobra por enlace de pago: **FALTA** (contador).

## Retenciones que hace ALOIO cuando paga
| A quién se paga | Qué se retiene | Desde | Norma |
| --- | --- | --- | --- |
| Persona física por honorarios o servicios | 15 % de ISR y 100 % del ITBIS | 1-jul-2026 (antes 10 %) | Código Tributario art. 309, Ley 30-26 |
| Persona física por alquiler | 15 % de ISR, pago único y definitivo | 1-jul-2026 | art. 309, Ley 30-26 |
| Empresa emisora electrónica que factura con e-CF | Nada del 30 % del ITBIS | 16-sep-2026 | Norma General 02-2026 |
| Empresa que factura en papel (serie B), por servicios profesionales | 30 % del ITBIS | — | Norma General 02-05 |
| Proveedor acogido al régimen simplificado | 100 % del ITBIS | — | Norma General 02-05 (la 02-2026 no lo cambia) |
| Proveedor del exterior por licencias de software, nube, almacenamiento de datos o publicidad en línea | 15 % de ISR, pago único y definitivo | 1-jul-2026 (antes 27 %) | art. 305-2, Ley 30-26 |
| Proveedor del exterior por otros servicios | 27 % | — | art. 305 |

- **Pagos a Anthropic, Hostinger y otros del exterior:** cobran completo por tarjeta, así que en la práctica el 15 % lo pone ALOIO y lo declara en el IR-17 (E47 y formato 609). Ejemplo: 50 USD de IA al mes son unos 7.50 USD más. Cómo registrarlo para que el gasto sea deducible: **FALTA** (contador).
- Si una factura del exterior mezcla licencia y consultoría sin separar, puede tocar el 27 % sobre todo: pedir que se separe.
- Compra de software con traspaso de propiedad: no lleva el 15 % solo si hay contrato de cesión; sin él se trata como licencia. El reglamento de la Ley 30-26 lo exige; **verificar** si ya está publicado.

## Retenciones que le hacen a ALOIO
- El Estado retiene el 5 % de ISR al pagar.
- Si ALOIO factura con e-CF y está en el régimen ordinario, sus clientes empresas ya no le retienen el 30 % del ITBIS (Norma General 02-2026).

## Régimen simplificado (RST) por ingresos
- Paga **7 % sobre lo facturado**, sin descontar gastos, en cuatro cuotas; no manda 606, 607 ni IT-1.
- Tope 2026: RD$12,068,181.09 (Resolución DDG-AR1-2026-00001). Desde 2027: RD$30,000,000 (Ley 30-26), pendiente de reglamento.
- Requisitos: todos los socios personas físicas y residentes, cierre al 31 de diciembre, al día con la DGII.
- **Frenos antes de recomendarlo:** el 7 % sobre ventas equivale al 27 % de ganancia cuando el margen es del 25.9 %; con margen menor conviene el ordinario. Los clientes empresas retienen el 100 % del ITBIS a un proveedor en el RST. Cómo se cruza eso con que el 7 % ya incluye el ITBIS: **FALTA** (contador).
- Se pide 60 días antes del último día hábil de febrero: para 2027, hacia finales de diciembre de 2026.

## Recargos y deudas (Ley 30-26)
- Mora: 3 % por mes o fracción, nunca más del 100 % del impuesto. Descuento del 90 % de los recargos si se corrige solo, del 70 % si ya empezó una auditoría.
- Acuerdos de pago de hasta 12 cuotas (24 si la deuda es de más de un año). Amnistía hasta el 31-dic-2026.

## Cuando una norma contradice a otra
Orden: Constitución, leyes, decretos y reglamentos, normas generales de la DGII, avisos y resoluciones. El sistema de la DGII obliga a seguir el aviso vigente para presentar, pero si un aviso o una norma contradice la ley, Ijichi lo marca y lo decide Gregory con el contador. Las respuestas del foro de ayuda de la DGII no obligan a nadie; una consulta formal solo obliga a la DGII con quien la hizo.

## Nunca
- Presentar, pagar o entrar a la Oficina Virtual.
- Dar por buena una regla sin su norma y su fecha.
- Calcular con la IA: los números los calcula el código.
