---
name: "finanzas:calendario-fiscal-rd"
description: "Cuándo vence cada declaración y pago de una SRL en República Dominicana (DGII y TSS), con la regla de días hábiles y los feriados de la Ley 139-97. Usar cuando Ijichi arma el calendario del mes, cuando Ego avisa de un vencimiento o cuando hay que saber si un plazo se corre por fin de semana o feriado."
origen: "Capa propia de ALOIO (D-0111). Oficio de base: headcount (cbrock84/headcount, commit 7d3ddf1), finance:tax («el calendario es la disciplina») y people:payroll-operations («el calendario es el control»)"
licencia: "Propia de ALOIO STUDIOS; el oficio de base es MIT (gedo-mazo/licencias/headcount.txt)"
fuentes: "estudio/investigaciones/2026-10-30-formatos-dgii-tss-filtro.md y su informe (§3); Ley 11-92; Ley 139-97; Ley 87-01"
limites: "Calcula fechas y prepara avisos; no presenta nada. Cuando la DGII publica un calendario oficial o un aviso de prórroga, manda sobre el cálculo."
escaneo: "pendiente"
---

# Calendario fiscal de República Dominicana

Se usa **junto con `finanzas:tax` y `people:payroll-operations`**, que enseñan a llevar el calendario como control. Esta skill pone las fechas dominicanas.

## Las fechas fijas de cada mes (del mes anterior)
| Qué | Vence | Para quién |
| --- | --- | --- |
| TSS (seguridad social) | dentro de los 3 primeros días hábiles | desde el primer empleado |
| IR-17 (retenciones) e IR-3 (asalariados), INFOTEP | día 10 | cuando haya retenciones o nómina |
| Formatos 606, 607, 608 y 609, y anticipos del ISR | día 15 | régimen ordinario (en el RST solo el 609 si hay pagos al exterior) |
| IT-1 (ITBIS) | día 20 | régimen ordinario |

**Anuales:** IR-2 hasta 120 días después del cierre (cierre al 31 de diciembre: finales de abril); RS2 del régimen simplificado, el último día hábil de febrero; pedir el régimen simplificado, 60 días antes de ese día.

## La regla del día hábil
Si el día 10, 15 o 20 cae sábado, domingo o feriado, el plazo pasa al siguiente día hábil (Código Tributario). Un aviso de prórroga de la DGII manda sobre esta regla.

## Feriados (Ley 139-97)
- Los que caen martes o miércoles pasan al lunes anterior; los de jueves o viernes, al lunes siguiente.
- No se mueven: Año Nuevo, Altagracia (21 de enero), Independencia (27 de febrero), Viernes Santo, Corpus Christi, Las Mercedes (24 de septiembre) y Navidad.

| Feriado | 2026 | 2027 |
| --- | --- | --- |
| Año Nuevo | jueves 1-ene | viernes 1-ene |
| Santos Reyes | lunes 5-ene (del martes 6) | lunes 4-ene (del miércoles 6) |
| Altagracia | miércoles 21-ene | jueves 21-ene |
| Duarte | lunes 26-ene | lunes 25-ene (del martes 26) |
| Independencia | viernes 27-feb | sábado 27-feb |
| Viernes Santo | 3-abr | 26-mar |
| Día del Trabajo | lunes 4-may (del viernes 1) | lunes 3-may según el informe (cae sábado; **verificar**: la Ley 139-97 no mueve los sábados) |
| Corpus Christi | jueves 4-jun | jueves 27-may |
| Restauración | domingo 16-ago | lunes 16-ago |
| Las Mercedes | jueves 24-sep | viernes 24-sep |
| Constitución | lunes 9-nov (del viernes 6) | sábado 6-nov |
| Navidad | viernes 25-dic | sábado 25-dic |

Cada año, comprobar los feriados con el calendario oficial del Ministerio de Trabajo.

## Fechas que tocan a ALOIO ahora
- **Lunes 16-nov-2026:** plazo de la factura electrónica para pequeños y micro (el 15 cae domingo; **verificar** que la DGII aplique el corrimiento a este plazo).
- **Jueves 31-dic-2026:** cierra la amnistía fiscal de la Ley 30-26.
- **Finales de diciembre de 2026:** pedir el régimen simplificado para 2027, si se decide.
- **Viernes 26-feb-2027:** RS2, si ALOIO está en el régimen simplificado.
- **Abril de 2027:** IR-2 de 2026, si la empresa ya existía al cierre.

El calendario completo de 2026 y 2027, mes por mes y con cada corrimiento, está en la investigación (§3.3). Ijichi lo recalcula con la regla y los feriados; la tabla sirve para comprobar.

## Nunca
- Avisar una fecha sin decir de qué norma sale.
- Dejar que un vencimiento pase sin aviso: Ego lo recibe con tres días hábiles de anticipación (propuesta).
