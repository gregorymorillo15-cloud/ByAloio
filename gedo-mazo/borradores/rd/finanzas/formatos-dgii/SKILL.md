---
name: "finanzas:formatos-dgii"
description: "Cómo se preparan en borrador los formatos de envío de datos de la DGII (606, 607, 608 y 609) y el IR-17 de una SRL: estructura del archivo, campos, validaciones y qué cambia con la factura electrónica. Usar cuando Mei Mei arma el 606 del mes, cuando Ijichi prepara el 607 a 609 o el IR-17, o cuando un archivo sale rechazado."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: ECC (affaan-m/ECC, commit b38be6a) regex-vs-llm-structured-text y Hermes (NousResearch/hermes-agent, commit 6bb377a5) excel-author"
licencia: "Propia de ALOIO STUDIOS; oficio de base ECC MIT (gedo-mazo/licencias/ecc.txt) y excel-author Apache 2.0 (su aviso se guarda en gedo-mazo/licencias/)"
fuentes: "estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md y su informe (§1, con las tablas completas de cada campo); Norma General 07-2018 y 05-2019; Ley 32-23; Norma General 02-2026"
limites: "Arma borradores del archivo y una hoja para revisar; no los sube a la Oficina Virtual. Cada campo y cada catálogo se comprueba contra la guía oficial vigente de la DGII antes del primer uso real; el contador revisa el primer mes."
escaneo: "pendiente"
---

# Formatos de la DGII y el IR-17

Se usa **junto con `regex-vs-llm-structured-text`** (leer cada factura con reglas fijas y usar la IA solo en lo dudoso) **y `excel-author`** (hojas que se pueden revisar: datos y fórmulas separados, sin números escritos a mano). Esta skill dice cómo es cada formato dominicano.

## Reglas comunes
- Archivo de texto, un registro por línea, campos separados por «|» sin espacios alrededor.
- Encabezado: `<formato>|RNC_DE_ALOIO|AAAAMM|CANTIDAD_DE_REGISTROS`.
- Fechas AAAAMMDD; montos en pesos con punto decimal, sin separador de miles ni símbolo.
- Se valida con la herramienta de pre-validación de la DGII y se sube a la Oficina Virtual (eso lo hace una persona). Vence el día 15; si no hubo operaciones, se manda «en cero».
- **Con factura electrónica:** quien emite solo e-CF no manda el 607 de esos comprobantes (la DGII ya los tiene); el 606 se manda siempre, con lo recibido en papel y en electrónico (el e-CF recibido, ya aceptado y con su acuse). **Verificar** con el contador.

## 606 · compras (lo prepara Mei Mei)
23 campos. Los que más se equivocan:
- **Tipo de bien o servicio** (01 a 11): por ejemplo, 02 servicios, 03 arrendamientos, 09 costo de venta.
- **NCF** de 11 (serie B) o 13 (serie E) caracteres. En pagos al exterior (B17 o E47) se pone **el RNC de ALOIO**, no el del proveedor, y no se pone la retención (va en el 609).
- **Fecha de pago** obligatoria si hay ITBIS o ISR retenido.
- **Compra a crédito con retención:** la misma factura va dos veces: el mes en que se emite (sin fecha de pago ni retención, forma de pago 04) y el mes en que se paga (misma fecha de comprobante, con la fecha de pago y la retención).
- Rechazo: una factura en papel de un proveedor que ya estaba obligado a emitir e-CF.

## 607 · ventas (lo prepara Ijichi)
- Solo lo que se facture en serie B; las facturas de consumo menores de RD$50,000 van resumidas.
- Clientes del exterior: identificación 3 (pasaporte o documento extranjero) y la venta como exportación.

## 608 · anulados
Solo comprobantes de papel. Un e-CF validado no se anula: se corrige con una nota de crédito E34.

## 609 · pagos al exterior
Cada pago a un proveedor del exterior, con el código del país y el tipo de renta; ahí va la retención del 15 % (licencias, nube, datos, publicidad) o del 27 % (lo demás). Se cruza con el IR-17.

## IR-17 · otras retenciones (día 10)
Suma las retenciones del mes: honorarios a personas físicas (15 %), alquileres (15 %), pagos al exterior (15 % o 27 %). Las tablas completas de cada campo y el anexo R9C están en la investigación (§1.6).

## Cómo trabaja
1. Lee las facturas del mes del registro de Mei Mei (`finanzas:registro-contable-rd`).
2. Arma el archivo y una hoja de revisión con los totales calculados por código.
3. Cruza: 606 contra IT-1, 609 contra IR-17, retenciones del 606 contra el IR-17.
4. Lo deja en la bandeja con las diferencias explicadas. Nanami revisa; Gregory aprueba; una persona lo sube.

## Nunca
- Subir el archivo o entrar a la Oficina Virtual.
- Inventar un código de catálogo: si no está en la guía oficial, FALTA.
