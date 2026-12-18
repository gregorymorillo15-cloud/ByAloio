# Por qué da lo que da · fechas-raras

Ahora fijo de las pruebas: miércoles 2026-11-04, 19:00, hora de RD.

- Cliente. Fase 1 con 4 de 5 casillas marcadas: 80 %.
- Ninguna casilla marcada tiene una fecha que sirva. Las tres fechas raras cuentan como sin fecha y cada una deja su nota:
  - `2026-02-30`: ese día no existe;
  - `30-10-2026`: no tiene la forma AAAA-MM-DD;
  - `2026-12-25`: está en el futuro respecto de hoy.
  La cuarta casilla marcada no lleva fecha (casilla vieja): cuenta como sin fecha, sin nota.
- Como no hay fecha de cierre, Ego pide a GitHub la fecha del último cambio de `docs/PLAN.md` y la marca «aproximada» (D-0157, punto 2). Es el único de los siete casos que hace ese pedido. Dato de entrada de la prueba (en `tests/esperados.py`): 2026-11-01 a las 11:00, hora de RD, 3 días por calendario: amarillo, con «fecha aproximada» (D-0186, punto 1: una fecha aproximada nunca da verde; antes de esa decisión salía verde).
- Próximo cobro: «FALTA», como lo escriben hoy algunos proyectos reales; sale FALTA, no un error.
