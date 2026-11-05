# Revisión de Claude de los pasos 7, 8 y 9 de la fase 2 de Ego (hechos con Gemini)

Gregory construyó los pasos 7 (cálculos por proyecto), 8 (semáforo) y 9 (metas) con Gemini (Antigravity) en VS Code el 2026-11-05 y pidió que Claude revise que todo esté bien. Todo está en el commit `7655d7a`. Revisaron desde cero, sin dar por bueno lo que decían los documentos: ANBU 5 (Python), ANBU 9 (seguridad) y el segundo revisor con Sonnet (lógica). **Los tres: DEVUELTO.** Ninguno crítico; tres altos de ANBU 5.

Comprobaciones automáticas (corridas por Claude y por los tres): 714 pruebas pasan; ruff, formato y mypy limpios; `metrics.py`, `traffic.py` y `goals.py` al 100 % con ramas; `github.py` al 92 %.

## Registro de construcción
- El plan decía «Kakashi APROBADO» y «ANBU 4 escribió las pruebas primero» y «ANBU 9: `last_change` solo lectura». **No hay constancia en el repositorio**: código y pruebas llegaron en un solo commit, sin la fase en rojo, y no hay informe de Kakashi ni de ANBU 9. Puede que Gemini los haya llamado sin dejarlo escrito. Se corrige en el plan: pasos 7, 8 y 9 **devueltos en la revisión de Claude**, no aprobados (D-0145 (WEB): el registro tiene que decir lo que pasó).
- La casilla del paso 9 dice «Hecho el 2026-11-05» en vez de «· 2026-11-05»: el lector de Ego la toma como sin fecha.

## Altos (ANBU 5)
- **A1 · `traffic.py:80`:** la «fecha aproximada» solo se dice cuando sale verde; en rojo o amarillo con días aproximados no aparece (rompe D-0157 punto 2). Arreglo: «(fecha aproximada)» en todo motivo con días aproximados; pruebas en rojo y amarillo.
- **A2 · `metrics.py:94-98`, `traffic.py:61-68`:** casillas `[x]` sin fecha y sin fecha de cambio del plan → amarillo con «todavía no hay tareas cerradas», falso. Arreglo: motivo propio y FALTA sin color; prueba de ese caso.
- **A3 · `metrics.py:112-113`:** sin `ESTADO.md`, la espera queda «nada» (inventado); el cobro sí da FALTA. Arreglo: `Missing` «no hay ESTADO.md».

## Medios
- **Semáforo falso (segundo revisor):** (1) una espera FALTA (por ejemplo, fecha futura) no se ve: sale verde sin motivo; (2) plan con casillas fechadas y sin fecha: ignora las sin fecha y puede dar rojo falso (34 días) — decisión de Gregory abajo; (3) con cierre aproximado reciente y 6 cambios dice «ninguna tarea cerrada en la semana» (también M4 de ANBU 5).
- **Notas de pagos (ANBU 9 medio 1, ANBU 5 M5):** `goals.py:173-176` `paid_notes` copia la celda de fecha tal cual: con una fila corrida (columna Proyecto vacía) copia el monto o una cédula, sin tope ni la limpieza de D-0177 punto 4. Arreglo: no copiarla y decir el número de fila (o pasarla por `_cleaned` de `status_file.py` con tope); prueba con la fila corrida.
- **M1:** `metrics.py` mete «FALTA: » dentro del motivo (saldría «FALTA: FALTA: …»); quitar el prefijo.
- **M2:** el color depende de buscar una frase en el texto del motivo; usar una constante o un campo propio.
- **M3:** `action_required` pasó de «fallan» a «sin resultado claro» sin decisión; `FAILED` de `report.py` quedó muerto. Decidir y borrar uno.
- **M6:** si una meta de `CLAUDE.md` cambia de forma, se pierde en silencio; FALTA si queda un tramo sin entender.
- **M7:** la fecha de pago se lee siempre de la tercera columna; buscarla por su encabezado.
- **M8:** un pago con fecha futura cuenta para la meta (también el segundo revisor); propuesta: no válido, con nota.
- **M9 (ANBU 5; para ANBU 9):** `last_change` tiene defensas sin probar (ruta con `..`, respuesta que no es lista, sin fecha, JSON roto); su prueba de errores no mira el español ni el repositorio. ANBU 9: rechazar también la ruta vacía, «.» y «..» (si no, da el último cambio de toda la rama).
- **M10:** proyecto que no se pudo leer → «no tiene pruebas»; debería ser «no se pudo ver» (la regla no dice nada).
- **M11:** el semáforo puede salir verde con cambios o espera en FALTA (la regla no dice nada; Gregory).
- **M12:** pruebas que no prueban lo que dicen: `test_worst_color_wins_with_all_reasons` (texto y orden del ejemplo de D-0157), `save_light` con varios motivos, `test_thresholds_come_from_config` (solo días), `test_all_fixture_cases_match_expected` (notas de `fechas-raras`); falta una prueba de punta a punta con plan sin fechas, cambio del plan y 5 o más cambios.

## Menores
- La ventana de «7 días» cuenta 8 fechas (hoy y los 7 anteriores) — decisión abajo.
- La fecha de cambio del plan en el futuro da días negativos y verde.
- `db.py:9-12`: bloque `TYPE_CHECKING` que sobra; `traffic.py:29` y `:44` calculan dos veces el límite de rojo; faltan docstrings en `ProjectMetrics`, `Light` y privadas; `paid_clients` y `paid_notes` leen la tabla dos veces; `test_goals_from_claude_md` lee el `CLAUDE.md` real (anotar que es a propósito).

## Lo que está bien (confirmado con casos)
Días por calendario en hora de RD (medianoche UTC), umbrales de 5, 14 y 72, peor color con todos los motivos, «sin método», cambios FALTA si GitHub no se leyó, cobro sin cálculo del monto (D-0165 punto 2), metas con sus días, clientes pagados FALTA sin tabla. `GitHubClient` sigue de solo lectura, la llave solo va a api.github.com, la ruta y la rama van codificadas, `save_light` usa parámetros y no guarda texto copiado.

## Decisiones de Gregory que pide esta revisión
1. ¿La meta cuenta clientes o pagos? (hoy, un cliente con anticipo y saldo cuenta 2). Recomendación: clientes.
2. Plan con casillas fechadas y sin fecha: ¿tomar la más reciente de las dos y marcar «aproximada»? Recomendación: sí.
3. «Última semana»: ¿hoy y los 6 días anteriores (7 fechas)? Recomendación: sí.
4. Pagos con fecha futura: ¿no cuentan, con nota? Recomendación: sí.

## Para la próxima sesión
Arreglar todo lo de arriba con las pruebas de ANBU 4 primero (que se vea la fase en rojo en su propio commit), revisión de ANBU 5, ANBU 9 y el segundo revisor, y aprobación de Kakashi; recién entonces marcar los pasos 7, 8 y 9 como hechos.
