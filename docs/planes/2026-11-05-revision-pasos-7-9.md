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

## Segunda ronda (sesión 2026-11-05 15:18, rama `trabajo/2026-11-05-1518`)
- Pruebas de ANBU 4 primero (`4f8f554`, 46 en rojo) y arreglo (`b7b8955`): 792 pruebas pasan, ruff, formato y mypy limpios, cobertura 97 % (metrics, traffic y report 100 %). Reglas nuevas: D-0185 y D-0186.
- Revisiones del arreglo: segundo revisor con Sonnet **APROBADO** con observaciones; ANBU 9 **APROBADO** con 3 medios; ANBU 5 **DEVUELTO** (alto A4); ANBU 10: 1 crítico, 2 altos, 8 medios y 7 bajos.
- Comprobado: el bloque `TYPE_CHECKING` de `db.py` es necesario (si no, importación circular db → traffic → metrics → projects → db); dejarle un comentario.

### Para la próxima sesión (pruebas de ANBU 4 primero, luego arreglo, vuelta corta de ANBU 5 y ANBU 9, y Kakashi)
1. D-0186 punto 1: fecha aproximada nunca verde (amarillo «fecha aproximada»); actualizar `fechas-raras` en `esperados.py`; quitar la suma de una tarea cerrada por cierre aproximado.
2. D-0186 (a): casillas mixtas sin fecha de cambio del plan → `UNDATED_WITHOUT_PLAN_CHANGE` (`metrics.py:90`).
3. D-0186 (b): en propio, ignorar solo la constante de «no está la línea» (crearla en `status_file.py`).
4. D-0186 punto 2: en el motivo del semáforo, solo motivos fijos de la espera (sin línea copiada); el detalle va a las notas del proyecto; prueba que guarde el semáforo y compruebe que no está el texto.
5. Metas: fila sin cliente = no se cuenta y nota; nombres normalizados (NFKC, sin `*`/`_`, espacios juntados, sin tildes, minúsculas); quitar el truco `notes_on` de `test_goals.py`; misma firma en `paid_clients` y `paid_notes`.
6. ANBU 9 medio 1: `last_change` acepta solo partes `[A-Za-z0-9._-]+` (no «.» ni «..»); casos « », «. », salto de línea, barra invertida; la prueba debe comprobar que no se llamó a GitHub.
7. ANBU 10 medios: error al leer las pruebas → «no se pudo ver» (`projects.py:125-130`); `workflow_runs` ausente o no lista → error (`github.py:186`); diagnósticos: contar solo filas con fecha válida; cambios con fecha futura → nota; casillas fuera de `### Fase` → nota. Posible: la última corrida puede ser de otro flujo (M3).
8. ANBU 10 bajos: segunda línea «Meta:» → FALTA; fila de guiones; fechas sin zona horaria; corrida «completed» sin resultado → «sin resultado claro»; si fallan metas y tabla a la vez, decir los dos motivos. Para el paso 10: el informe no antepone «FALTA: » al texto de D-0158 punto 7 y marca el cobro vencido.
9. Docstrings de las funciones privadas de `metrics.py`.

## Tercera ronda (sesión 2026-12-18 13:58, rama `trabajo/2026-12-18-1358`)
- El código de la segunda ronda se trajo de `trabajo/2026-11-05-1518` (commit `2807929`; los documentos de la bitácora quedaron como en `main`, que ya tenía lo suyo).
- Pruebas de ANBU 4 primero (`dc2c092`): 78 en rojo, 811 en verde, 889 en total; seis pruebas viejas cambiaron lo que esperan por una regla nueva (D-0186 o la lista de ANBU 10), cada una con su nota del 2026-12-18.
- Arreglo (`a2a4a51`, solo `central/ego/`, sin tocar pruebas): 889 pasan; ruff, formato y mypy limpios; cobertura 97 %.
- Elecciones de la IA (provisionales, D-0157): una sola nota por plan con el número de casillas fuera de `### Fase`; constante `NO_WAIT_LINE` y frase fija `WAIT_NOT_UNDERSTOOD`; el detalle de la espera va a las notas de las métricas, nunca a la base.
- Revisiones (criterio de corte: solo un alto o crítico abre vuelta): **ANBU 5 APROBADO** (A4 resuelto; puntos 1 a 9 cumplen; M3 sigue como posible); **ANBU 9 APROBADO** (sin críticos, altos ni medios).
- Pregunta para Gregory (ANBU 5): `_client_key` (`goals.py:158-164`) quita todas las marcas y la «ñ» pasa a «n»: «Peña» y «Pena» contarían como el mismo cliente. Recomendación de la IA: conservar la «ñ».

### Avisos para el paso 10 (copiados enteros; ninguno abre vuelta)
**ANBU 5:**
- B1, bajo: `tests/test_plan.py:474,485`: la prueba usa la palabra común «fuera» como texto de la casilla y la busca en la nota; usar un texto único (por ejemplo `casillaXq7`). El código no se toca.
- B2, bajo: `ego/projects.py:56`: `tests_seen` con valor por omisión `True`; quitarlo y pasarlo siempre, también en `_unreadable` (línea 183).
- B3, bajo: `ego/metrics.py:147`: falta una prueba con 2 o más cambios con fecha futura (frase en plural).
- B4, bajo: `ego/goals.py:284`: falta una prueba de la tabla de diagnósticos sin la columna «Fecha de pago».
- Recordatorio: la protección de `copied` en `Missing` depende de que quien llame lo mire (hoy solo `_calc_wait`); si otra falta copia texto, filtrarla igual.
- Ya pendientes: M3 (la última corrida puede ser de otro flujo); el informe no antepone «FALTA: » al texto de D-0158 punto 7; marcar el cobro vencido; línea sin cubrir `ego/projects.py:154` (nota «tiene cambios que el cerebro no tiene, pero no se sabe desde cuándo»: falta una prueba con el sha de `vivo.md` fuera de los cambios de 30 días).

**ANBU 9:**
1. Bajo: `ego/github.py:236` (y `:328`): el error repite la ruta rechazada tal cual, con saltos de línea o caracteres de control. Hoy no se aprovecha (la ruta la pone Ego y `last_change` no se llama desde ningún sitio); si en el paso 10 llega al informe o a Telegram podría romper el formato. Arreglo: mensaje fijo («la ruta pedida no es válida») o pasarla por `_cleaned`.
2. Bajo: `ego/db.py:281`: `save_light` todavía solo se llama desde las pruebas. Al conectarlo en el paso 10, guardar solo el semáforo, nunca las notas (`metrics.py:220`, donde está la línea copiada); la prueba `test_traffic.py:527` sigue como guardia.
3. Informativo: `metrics.py:164`: las notas llevan la línea copiada con la limpieza de D-0177 punto 4 (riesgo aceptado en D-0177). Cuando el paso 10 mande el informe a la IA, esas notas van marcadas como datos externos (regla 2 de `central/CLAUDE.md`).
4. Informativo: `github.py:118`: la revisión de rutas acepta «...» y «.git/config»; no hace daño (GitHub toma la ruta al pie de la letra, solo lectura).

**Kakashi (primera llamada): DEVUELTO** solo porque faltaba el segundo revisor de otro modelo (E-0052); código comprobado por él (889 pruebas, 78 en rojo en `dc2c092`, `a2a4a51` sin pruebas, dos sabotajes atrapados). Pidió llevar a `DECISIONES.md` al cerrar las tres elecciones provisionales de esta ronda.

**Segundo revisor (Sonnet, sin ver las otras revisiones): APROBADO.** Observaciones:
1. Media-baja: `goals.py:216-220`, `_client_key` (línea 180): el mismo cliente con una variante no normalizada cuenta dos veces: «Acme S.A.» y «ACME, S.A.» (puntuación), «Acme» y «[Acme](x)» (enlace de markdown), «acme» con un espacio de ancho cero. Puede dar «meta cumplida» de más. Arreglo: en `_client_key` quitar caracteres de categoría `Cf` y `Zs`, la puntuación (`.`, `,`) y los enlaces `[txt](url)`; y que `paid_notes` avise con frase fija, sin copiar el nombre, cuando dos filas se parecen mucho.
2. Baja: `goals.py:216-220`: un cliente escrito solo con una raya o «n/a», con fecha válida, cuenta como cliente. Arreglo: celda sin ninguna letra ni cifra (o solo guiones) = «sin cliente».
3. Baja: `goals.py:diagnostics_count` (~258): no quita duplicados ni descarta fechas futuras; una fila corta no cuenta y no deja nota. Arreglo: recibir `today` y dejar nota con el número de fila.
4. Informativa: notas de `_strange` (`plan.py:~150`) copian el nombre de la tarea y la fecha; solo van al informe del momento (D-0186). `goals.py`, `traffic.py` y `metrics.py` aún no están conectados al programa principal; al conectarlos (paso 10), una prueba que confirme que `notes` nunca llega a la base.
