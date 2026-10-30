---
name: "legal-y-registro:formalizar-srl-rd"
description: "Los pasos para constituir y poner en regla una SRL en República Dominicana: nombre comercial y marca en ONAPI, estatutos, registro mercantil, RNC, certificado digital y alta como emisor electrónico, y certificación MIPYME. Usar cuando Beans prepara la formalización de ALOIO STUDIOS, cuando hay que saber qué sigue o qué documento falta."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: headcount (commit 7d3ddf1) legal-risk:regulatory-compliance y legal-risk:intellectual-property; ECC (commit b38be6a) scientific-db-uspto-database, solo como método de búsqueda en un registro oficial de marcas"
licencia: "Propia de ALOIO STUDIOS; los oficios de base son MIT (gedo-mazo/licencias/)"
fuentes: "estudio/formalizacion.md; estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md y su informe (§3); Ley 479-08 y Ley 31-11; Ley 3-02; Ley 20-00; Ley 488-08; Decreto 587-24"
limites: "Prepara la lista de pasos, los borradores y los documentos que faltan; no presenta ni firma nada. No guarda cédulas ni datos de identidad de los socios: se piden en el momento del trámite. Los estatutos y el pacto de socios los redacta o revisa un abogado."
escaneo: "pendiente"
---

# Formalizar una SRL en República Dominicana

Se usa **junto con `regulatory-compliance`** (qué obligaciones nacen de cada paso), **`intellectual-property`** (proteger el nombre y la marca) y el método de **`scientific-db-uspto-database`** (buscar antes en el registro oficial y dejar constancia de la búsqueda), aplicado a ONAPI. Esta skill pone los pasos dominicanos.

## Los pasos, en orden (todos se pueden hacer por formalizate.gob.do)
1. **Nombre comercial en ONAPI:** buscar que «ALOIO STUDIOS» esté libre y pedirlo. Costo: **FALTA** (el informe se contradice).
2. **Estatutos y lista de socios**, en documento privado en dos originales (Ley 479-08 con la Ley 31-11):
   - SRL de 2 a 50 socios; capital en cuotas pagadas completas al constituir; gerente; cierre fiscal al 31 de diciembre (recomendado).
   - Objeto social amplio (software, automatización e IA, proveedor de facturación electrónica, web y contenido, alojamiento, capacitación), con la actividad que exige ser PSFE más adelante (D-0078).
   - **Socio del 10 % (Yan):** la ley no permite aportar trabajo como capital. Yan paga su 10 % y su trabajo se fija como **prestaciones accesorias** (art. 22: contenido, duración, pago y sanciones; distintas del capital; no en dinero) y un **pacto de socios** dice qué pasa si sale antes de tiempo. Lo redacta el abogado.
   - Para que un socio venda sus cuotas a alguien de fuera hace falta el 75 % de las cuotas. Mayorías y derechos de Yan: con el abogado.
3. **Impuesto de constitución (1 % del capital)** en la DGII. La Ley 30-26 lo elimina desde 2027: si se registra en 2026, se paga.
4. **Registro mercantil** en la Cámara de Comercio del domicilio (Distrito Nacional o provincia Santo Domingo: **FALTA** el domicilio). Se renueva cada dos años. Costo: **FALTA**.
5. **RNC en la DGII:** los dos socios tienen que estar inscritos antes como personas físicas. Actividad principal y secundaria: el informe propone 729201 (diseño y desarrollo de software) y 722001 (consultoría informática); **verificar** en el catálogo oficial. Clave de la Oficina Virtual.
6. **Certificado digital** (de una entidad autorizada por INDOTEL) y **alta como emisor electrónico.** Una empresa nueva tiene 120 días desde su inscripción (Decreto 587-24, art. 7); se recomienda emitir e-CF desde la primera factura. Proveedor autorizado: **FALTA** (Sterling García u otro con conexión para programas). La experiencia del motor de e-CF de ADJUDICADO sirve para la certificación.
7. **Marca «ByAloio» en ONAPI**, aparte del nombre comercial (el informe sugiere las clases 9 y 42; **verificar**). Quién es dueño de la marca, la SRL o Gregory: con el abogado. Tarda meses; no frena la operación.
8. **Cuenta bancaria** de la empresa y **certificación MIPYME** en el MICM (gratis): da acceso a la reserva de compras del Estado para mipymes y respalda la exención de anticipos de 2027.

## Después de constituir
Calendario fiscal (`finanzas:calendario-fiscal-rd`), decidir el régimen con el contador (`finanzas:impuestos-rd`), renovar el registro mercantil cada dos años y vigilar los cambios (`finanzas:vigilancia-normativa-rd`).

## Nunca
- Presentar, firmar o pagar un trámite.
- Guardar cédulas, pasaportes o datos de identidad de los socios.
- Dar un costo o un plazo sin su fuente oficial y su fecha.
