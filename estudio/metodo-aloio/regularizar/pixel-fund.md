# Regularizar Pixel Fund con el método ALOIO v1

Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. **Antes de tocar nada**, lee el procedimiento general en `docs/metodo-aloio/README.md` (pasos 1 a 7) y sigue estas instrucciones particulares. Todo lo que le digas a Gregory, en español llano.

## Cómo está hoy (revisado desde la nube el 2026-10-27)
- Producto propio. **Es el modelo del método ALOIO**: ya tiene bitácora, arranque automático, `/iniciar-sesion` y `/cerrar-sesion`, roadmap por fases con «Terminado significa» y planes por fase.
- En este repositorio **«Ego» significa hoy el dueño y operador, es decir, Gregory** (unas 380 menciones en documentos, código, pruebas y textos de la interfaz).

## Decisión del cerebro que aplicas aquí (D-0035)
- «Ego» a secas es solo el agente central de ALOIO. El agente de este fondo será **Ego Pixel Fund** (por construir; **nunca** podrá aprobar el paso a dinero real ni nada de dinero).
- Por eso, **donde «Ego» significa la persona que decide, pasa a decir «Gregory»**: quien aprueba el paso a `live`, quien confirma el objetivo de la sesión, quien escribe `/cerrar-sesion`, el dueño de la única cuenta del panel, a quien le llegan los avisos.

## Qué hacer
1. **Plan para Gregory:** la lista de cambios por tipo (documentos, textos de la interfaz y avisos de Telegram, comentarios de código, nombres internos). Espera su «sí».
2. **Documentos y reglas:** cambia «Ego» por «Gregory» donde se refiera a la persona (`CLAUDE.md`, `docs/`, comandos, `session-start.sh`, plantillas de la bitácora). Las entradas viejas de `DECISIONES.md`, `ERRORES.md` y los diarios **no se reescriben**: son historia. Agrega al inicio de cada uno: «Hasta el AAAA-MM-DD, "Ego" en este archivo significa Gregory».
3. **Textos que ve Gregory** (panel, Telegram): «Ego» → «Gregory» donde sea la persona.
4. **El guardián de la bóveda** (`web/src/oficina/guardian.ts`) está inspirado en Gregory y sus frases juegan con la palabra «ego». **Pregúntale a Gregory** si se quedan como están.
5. **Código:** **no** cambies nombres de usuario, cuentas, claves de configuración, tablas ni datos guardados (por ejemplo, la cuenta del panel en `api/auth.py`), porque puede romper el acceso. Si conviene cambiar alguno, muéstrale la lista y que decida.
6. **Estado:** agrega a `docs/bitacora/ESTADO.md` los campos del kit que faltan: tipo (producto propio), agente del proyecto (Ego Pixel Fund, por construir), fase del ciclo ALOIO, semáforo y gasto en IA del mes.
6b. **Quitar GSD** (D-0045 del cerebro): si GSD Core está instalado en este proyecto (comandos o archivos `gsd-*` en `.claude/`), quítalo sin tocar las demás skills. Anótalo en `DECISIONES.md`.
7. **Kit:** copia `docs/metodo-aloio/` (ya viene en este cambio). Une la sección `seccion-claude.md` al final de `CLAUDE.md` solo en lo que no esté ya cubierto.
8. **Historia:** `docs/bitacora/historia.md` desde la etapa cero, los 16 diarios de `sesiones/` (ya están en GitHub), las conversaciones guardadas de Claude Code y el historial de git. Sigue «Archivo de construcción» del README.
9. **Comprobar:** `bash scripts/check.sh` en verde (motor y web). Simula el arranque.
10. **Cerrar:** guarda, sube a GitHub, borra este archivo, escribe `v1` en `docs/metodo-aloio/VERSION` y dale el resumen a Gregory.

## Cuidados
- **Seguridad del dinero primero:** nada de esto toca `TRADING_MODE`, `LIVE_TRADING_CONFIRMED` ni `LIVE_MAX_CAPITAL_USD`.
- Despliegue: no hace falta desplegar. Si Gregory quiere ver los textos nuevos en el panel, se despliega en otra sesión, fuera de las horas de ciclo.
