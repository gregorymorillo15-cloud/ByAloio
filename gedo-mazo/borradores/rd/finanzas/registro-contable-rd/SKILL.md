---
name: "finanzas:registro-contable-rd"
description: "Cómo registra Mei Mei en República Dominicana los gastos, las facturas y los pagos de ALOIO: tipos de comprobante fiscal, factura electrónica, retenciones, pagos al exterior, validación del RNC y las normas contables para pymes. Usar cuando llega una factura, cuando hay que registrar un pago o cuando se arma el cierre del mes."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: headcount (commit 7d3ddf1) finance:cost-accounting, finance:financial-reporting-and-close y finance:internal-controls-and-audit; ECC (commit b38be6a) regex-vs-llm-structured-text; Hermes (commit 6bb377a5) excel-author. Validación del RNC tomada de ADJUDICADO (2026-09-22)"
licencia: "Propia de ALOIO STUDIOS; headcount y ECC MIT, excel-author Apache 2.0 (avisos en gedo-mazo/licencias/)"
fuentes: "estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md; estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md; Norma General 01-2020; Decreto 587-24; repositorio adjudicado (validación del RNC)"
limites: "Registra en borrador; no paga, no cobra y no toca la banca. No guarda números de cuentas ni de tarjetas. El catálogo de cuentas y el tratamiento contable los confirma el contador."
escaneo: "pendiente"
---

# Registro contable en República Dominicana

Se usa **junto con `cost-accounting`, `financial-reporting-and-close` e `internal-controls-and-audit`** (el oficio del contador: costos, cierre, conciliaciones y controles), **`regex-vs-llm-structured-text`** (leer facturas) **y `excel-author`** (hojas revisables). Esta skill pone las reglas dominicanas.

## Normas contables
Las pymes dominicanas llevan NIIF para las Pymes, adoptadas por el ICPARD (según el informe; **verificar** la resolución vigente con el contador). El catálogo de cuentas de ALOIO se arma con el contador: **FALTA**.

## Qué comprobante es cada cosa
| Comprobante | Cuándo |
| --- | --- |
| E31 crédito fiscal | venta o compra entre empresas o profesionales de RD |
| E32 consumo | venta a un consumidor final en RD |
| E33 nota de débito / E34 nota de crédito | ajustar o corregir un e-CF ya validado (un e-CF no se anula) |
| E41 compras | pago a una persona física sin comprobante propio: retener 15 % de ISR y 100 % del ITBIS |
| E43 gastos menores | gastos pequeños del día a día |
| E44 regímenes especiales | venta a zonas francas y otros regímenes con exención vigente |
| E45 gubernamental | venta al Estado (retiene 5 % de ISR) |
| E46 exportación | venta a un cliente del exterior, ITBIS 0 % |
| E47 pagos al exterior | pago a un proveedor del exterior (IA, servidores, programas, publicidad) |

## Al llegar una factura
1. Leerla con reglas fijas; usar la IA solo en lo dudoso y marcar la confianza.
2. **Validar el RNC** con su dígito verificador (la regla ya programada en ADJUDICADO) y, si hace falta, en la consulta pública de la DGII.
3. Comprobar que el comprobante sea válido: si el proveedor ya estaba obligado a emitir e-CF, una factura en papel no sirve para deducir.
4. Decidir la retención con `finanzas:impuestos-rd` (y si el proveedor emite e-CF, la Norma General 02-2026).
5. Registrar el gasto con su tipo del 606 (`finanzas:formatos-dgii`).

## Pagos al exterior
Cada pago a Anthropic, Hostinger u otro proveedor de afuera lleva su E47, va al 606 con el RNC de ALOIO y al 609, y su 15 % se provisiona en la caja del mes para el IR-17 (del día 10). Cómo queda el asiento para que el gasto sea deducible: **FALTA** (contador).

## Cierre del mes
Conciliar banco, ingresos (cada uno con su e-CF) y gastos (cada uno con su comprobante y su RNC), explicar cada diferencia y pasar a Ijichi los datos de los formatos. El código suma; la IA solo redacta.

## Nunca
- Guardar números de cuentas bancarias o de tarjetas.
- Registrar un gasto sin comprobante válido sin marcarlo como no deducible.
- Pagar, cobrar o mover dinero.
