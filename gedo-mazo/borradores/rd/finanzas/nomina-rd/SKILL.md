---
name: "finanzas:nomina-rd"
description: "Nómina y contratación en República Dominicana: salario mínimo, TSS con sus topes, INFOTEP, retención del ISR (IR-3), regalía, vacaciones, cesantía, el costo real de un empleado y la diferencia legal entre contratista y empleado. Usar antes de contratar a alguien, al calcular cuánto cuesta un puesto o cuando ALOIO tenga su primer empleado."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: headcount (commit 7d3ddf1) people:payroll-operations y people:employment-compliance"
licencia: "Propia de ALOIO STUDIOS; el oficio de base es MIT (gedo-mazo/licencias/headcount.txt)"
fuentes: "estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md y su informe (§2 y §4.3); Resolución CNS-01-2025; Resolución 01-2025 de la TSS; Ley 87-01; Ley 16-92; Ley 30-26"
limites: "Calcula y prepara; no contrata, no paga y no inscribe a nadie en la TSS. La clase de riesgo de ALOIO, los contratos de trabajo y cualquier despido los revisan el contador y el abogado. Hoy ALOIO no tiene empleados."
escaneo: "pendiente"
---

# Nómina y contratación en República Dominicana

Se usa **junto con `payroll-operations`** (el ciclo de pago, del bruto al neto, conciliar cada mes) **y `employment-compliance`** (la clasificación la decide el trabajo, no el título). Esta skill pone los números y las reglas dominicanas.

## Salario mínimo (sector privado no sectorizado, desde el 1-feb-2026)
| Empresa | Mensual |
| --- | --- |
| Micro (hasta 10 trabajadores) | RD$16,993.20 |
| Pequeña | RD$18,421.20 |
| Mediana | RD$27,489.60 |
| Grande | RD$29,988.00 |
Resolución CNS-01-2025. ALOIO hoy sería microempresa.

## TSS (desde el 1-feb-2026)
Salario mínimo nacional para los topes: **RD$23,223.00** (Resolución 01-2025 de la TSS).

| Seguro | Tope del salario | Empleado | Empleador |
| --- | --- | --- | --- |
| Salud (SFS) | RD$232,230 (10 veces) | 3.04 % | 7.09 % |
| Pensiones (AFP) | RD$464,460 (20 veces) | 2.87 % | 7.10 % |
| Riesgos laborales (SRL) | RD$92,892 (4 veces) | 0 % | según la clase de riesgo, alrededor de 1.10 % a 1.30 % (**FALTA** la de ALOIO) |
| INFOTEP | sin tope | 0 % (0.5 % de las bonificaciones) | 1 % |
Se paga dentro de los 3 primeros días hábiles del mes.

## ISR del asalariado (IR-3, día 10)
Se resta lo que el empleado paga a la TSS, se lleva a 12 meses y se aplica la escala:
- **2026:** exento hasta RD$416,220 al año; 15 % hasta RD$624,329; 20 % hasta RD$867,123; 25 % después.
- **Desde 2027 (Ley 30-26):** exento hasta RD$480,000 al año (RD$40,000 al mes); 15 % hasta RD$685,000; 20 % hasta RD$910,000; 25 % hasta RD$4,800,000; 27 % después.
- La regalía pascual (doble sueldo) está exenta hasta la doceava parte del salario del año, aunque pase de cinco salarios mínimos.

## Lo que se provisiona cada mes
Regalía (1/12 del salario), vacaciones (14 días al año; 18 después de 5 años), cesantía y preaviso (hasta 23 días por año después de 5 años) y, si hay ganancias, el 10 % de las utilidades para los trabajadores. **Costo real de un empleado: entre 1.36 y 1.39 veces su sueldo** (cálculo del informe, comprobado).

## Antes de contratar
- **¿Empleado o contratista?** Lo decide cómo se trabaja: con horario fijo, exclusividad, órdenes continuas y pago fijo por quincena o mes, un juez lo trata como empleado (Código de Trabajo, art. 15: se presume contrato de trabajo). Un contratista trabaja por entregable, con sus herramientas, sin horario y puede tener otros clientes; se le retiene 15 % de ISR y 100 % del ITBIS.
- **Regla 80/20:** al menos el 80 % de los empleados deben ser dominicanos (art. 135).
- Con el primer empleado: registrarse en el Ministerio de Trabajo (SIRLA), inscribirlo en la TSS, y si trabaja a distancia, un acuerdo de teletrabajo por escrito.
- **Reforma laboral:** no es ley; no se cambia ninguna provisión por ella.

## Nunca
- Contratar, despedir o cambiar un sueldo: eso es de Gregory (nivel 1).
- Guardar cédulas o cuentas de los empleados en un archivo del repositorio.
