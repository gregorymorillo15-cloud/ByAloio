---
name: "legal-y-registro:contratos-rd"
description: "Las cláusulas que deben llevar en República Dominicana los contratos de servicio de ALOIO, sus términos de suscripción y los contratos con contratistas por proyecto: datos personales, propiedad del código, contenido hecho con IA, permiso de acceso, mensajes automáticos, impuestos, baja de suscripciones, responsabilidad y aceptación electrónica. Usar cuando Cheadle arma un contrato desde la plantilla o revisa uno ajeno."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: ECC (commit b38be6a) master-agreement-generator; headcount (commit 7d3ddf1) legal-risk:contract-review, legal-risk:privacy-and-data-protection y legal-risk:intellectual-property"
licencia: "Propia de ALOIO STUDIOS; los oficios de base son MIT (gedo-mazo/licencias/)"
fuentes: "estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md y su informe (§4); Ley 172-13; Ley 126-02; Ley 358-05; Ley 53-07; Ley 65-00; Ley 16-92; Ley 153-98"
limites: "Arma borradores desde la plantilla aprobada; no envía ni firma. La plantilla, cualquier cláusula nueva y todo contrato con un cliente los revisa un abogado antes de que Gregory apruebe (nivel 1). No da consejo legal sobre un caso concreto."
escaneo: "pendiente"
---

# Contratos de ALOIO en República Dominicana

Se usa **junto con `master-agreement-generator`** (el contrato sale de una plantilla más los datos, con cláusulas según el caso), **`contract-review`** (marcar lo que importa en un contrato ajeno), **`privacy-and-data-protection`** e **`intellectual-property`**. Esta skill dice qué exige la ley dominicana.

## Las nueve cláusulas del contrato de servicio (y de los términos de suscripción)
1. **Datos personales (Ley 172-13):** el cliente es el responsable de los datos de sus clientes y declara que tiene su consentimiento; ALOIO es el encargado; el cliente autoriza que los datos pasen a servidores y servicios de IA fuera del país (art. 80); los datos se usan solo para el servicio, se separan por cliente y se devuelven o borran al terminar. Derechos de acceso, corrección y borrado por un canal gratuito.
2. **Propiedad del código (Ley 65-00):** la tecnología base, las plantillas y los agentes son de ALOIO STUDIOS y el cliente recibe licencia de uso; lo hecho a la medida se cede o licencia solo con el pago completo.
3. **Contenido hecho con IA:** puede equivocarse; el cliente lo revisa antes de usarlo; lo que la IA produce sola no tiene derecho de autor exclusivo.
4. **Permiso de acceso (Ley 53-07):** permiso escrito para conectarse a los sistemas y cuentas del cliente, con el alcance de las pruebas. Sin él, entrar puede ser delito.
5. **Mensajes automáticos (Ley 153-98, Ley 172-13):** el cliente solo escribe a quien dio permiso y siempre ofrece darse de baja; responde ante sanciones o bloqueos.
6. **Impuestos y facturación:** en RD el precio lleva 18 % de ITBIS y se factura con e-CF; los clientes del exterior declaran que el servicio se usa fuera de RD (E46, ITBIS 0 %) y asumen las retenciones de su país.
7. **Suscripción y baja (Ley 358-05):** cobro recurrente informado antes (precio con ITBIS, cada cuánto se cobra), baja sencilla antes del siguiente cobro, qué se reembolsa y qué no; suspensión del servicio por falta de pago con aviso.
8. **Límite de responsabilidad:** el informe propone limitarla a lo pagado en los últimos tres meses y excluir daños indirectos. El monto: **FALTA** (abogado).
9. **Aceptación electrónica (Ley 126-02):** vale la firma digital, el correo verificado, WhatsApp o la aceptación junto al pago; se guarda la prueba (fecha, hora, dirección y pago). Tribunales de Santo Domingo.

## Contrato con contratistas por proyecto
Independencia técnica, sin horario fijo ni exclusividad (Código de Trabajo, art. 5 y 15); pago por entregable con retención del 15 % de ISR y del 100 % del ITBIS; confidencialidad (Ley 172-13); cesión a ALOIO de todo el código escrito en el encargo (Ley 65-00, art. 19).

## Pendientes que tocan los contratos
- Si los asistentes de ALOIO (Hinata y los de clientes) avisan al empezar que son una IA: el informe lo recomienda aunque ninguna ley lo exige; hoy D-0103 dice «solo si se pregunta». **FALTA** (abogado y Gregory).
- Anexo reforzado para clientes con datos de salud o financieros: **FALTA** (abogado).

## Nunca
- Enviar, firmar o cambiar una cláusula de la plantilla sin el abogado y sin Gregory.
- Prometer en un contrato algo que el diagnóstico no respalda.
