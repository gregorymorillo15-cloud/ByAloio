---
description: Cierra la sesión guardando memoria, errores, decisiones y estado (método ALOIO)
---
Sigue el cierre de sesión del método ALOIO. No digas que la sesión está cerrada hasta completar todos los pasos:

1. **Verificar:** corre las pruebas y la revisión de código del proyecto. Anota el resultado real, aunque falle.
2. **Errores:** cada error de la sesión está en `docs/bitacora/ERRORES.md` (resueltos con causa raíz; los no resueltos como `abierto`). Si una causa ya se repitió 2 veces, súbela a «Lecciones activas».
3. **Decisiones:** añade a `docs/bitacora/DECISIONES.md` las tomadas en la sesión.
4. **Plan:** marca `[x]` solo las tareas cuya prueba pasó. Si se cerró una fase, comprueba su «Terminado significa» y dilo explícitamente. Actualiza también el plan maestro (`estudio/plan-sistema-aloio.md`: casillas y «Lo próximo») y la hoja de ruta de `docs/PLAN.md` si cambió algo; si cambiaron las cuentas, rehaz su vista para el celular.
5. **Diario:** crea `docs/bitacora/sesiones/AAAA-MM-DD-HHMM.md` desde `_PLANTILLA.md` (si ya existe por los cierres ligeros, complétalo: usa sus bloques `### Tema N` para «Hecho», «Verificación» y «Pendiente»). Llena «Herramienta» y «Contexto al cerrar» (D-0192 (WEB)). Llena la línea «Agentes» con cada agente que revisó trabajo en la sesión y su resultado (APROBADO, o DEVUELTO con el número de hallazgos), en el formato de la plantilla; si no participó ninguno, `ninguno`. Ego la lee para el resumen diario (D-0054).
6. **Historia:** si se cerró una fase, agrega su resumen a `docs/bitacora/historia.md`.
7. **Estado (D-0192 (WEB)):** reescribe solo el `docs/bitacora/ESTADO.md` corto (unas 40 líneas): la cabecera con sus nombres exactos (Ego lee «Esperando del cliente» y «Próximo cobro»), **Lo próximo** (máximo 3, en orden), **En espera** (con su motivo), Bloqueos, Decisiones pendientes de Gregory, Errores abiertos y **Ramas abiertas** (cada `trabajo/…` o `gemini/…` sin unir, qué contiene y qué falta). **Mover, nunca borrar:** lo que deja de estar vigente pasa a `docs/bitacora/estado-detalle.md` (o a `historia.md` si se cerró una fase). Comprueba con `node scripts/comprobar-estado.js` (con `--correcciones` apuntando al diario si corregiste algo) que dice «0 perdidas»; si no, no guardes. Antes de guardar, revisa que el ESTADO no contradiga el diario de la sesión.
8. **Documentación:** si cambió un comportamiento, actualiza los documentos que correspondan.
8b. **Índice y páginas del cerebro (D-0083):** `node scripts/indice-cerebro.js`, `node central/oficina/cerebro/construir.js` y `node central/oficina/cerebro/construir-operable.js`.
9. **Guardar y subir:** commit `cierre de sesión AAAA-MM-DD` en la rama de trabajo. **Unir a `main` solo si todo está bien (D-0159):** las pruebas del paso 1 pasan y `bash scripts/verificar-cerebro.sh` no da avisos de código; entonces trae lo nuevo de `main`, une la rama a `main`, vuelve a correr las pruebas en `main`, sube `main` a GitHub y borra la rama de trabajo. Si algo falla, no se une: la rama se sube tal cual a GitHub, `main` queda como estaba y se le dice a Gregory qué falló.
9a. **Verificar:** `bash scripts/verificar-cerebro.sh` debe decir que todo está al día.
9b. **Historial (D-0080):** si pasó una semana desde la última copia de las conversaciones del cerebro en `aloio-historial/byaloio/`, recuérdale a Gregory pedir la exportación de datos de claude.ai para limpiarla con `scripts/historial-cerebro.py`.
10. **Resumen para Gregory:** 3 a 5 líneas en español llano: qué se hizo, qué falta y qué necesita decidir.

$ARGUMENTS
