# Regularizar J-ROD con el método ALOIO v1

Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. **Antes de tocar nada**, lee el procedimiento general en `docs/metodo-aloio/README.md` (pasos 1 a 7) y sigue estas instrucciones particulares. Todo lo que le digas a Gregory, en español llano.

## Cómo está hoy (revisado desde la nube el 2026-10-27)
- Versión 2.3.0, «J-ROD by Aloio». 14 cambios en GitHub desde el 2026-04-18; el último, el 2026-10-20.
- No tiene `CLAUDE.md`, plan, bitácora, comandos de sesión ni pruebas automáticas. Su única memoria es `CAMBIOS-2026-09-15.md`.
- En el cerebro de ALOIO hay un borrador ya preparado (`ByAloio/proyectos/j-rod-kit/`): `CLAUDE.md`, `ESTADO.md` y `PLAN.md` reconstruidos del historial, con FALTA donde no hay datos. Copia incluida en `docs/metodo-aloio/j-rod-kit/`.

## Qué hacer
1. **Plan para Gregory:** muéstrale la lista de archivos nuevos (todos son nuevos, aquí no se mueve nada) y espera su «sí».
2. **`CLAUDE.md`:** parte de `docs/metodo-aloio/j-rod-kit/CLAUDE.md`, revísalo contra el código actual y agrega al final la sección `docs/metodo-aloio/plantillas/seccion-claude.md`.
3. **Bitácora:** crea `docs/bitacora/` con las plantillas. `ESTADO.md` parte del borrador del kit, comprobado contra el código. **Pregúntale a Gregory, una cosa a la vez**, lo que está FALTA: en qué fase está, qué está a medias, qué sigue, si hay bloqueos, y si J-ROD es proyecto de cliente o producto propio (decide si lleva hitos de cobro y si tendrá su «Ego J-ROD»).
4. **Plan:** `docs/PLAN.md` desde el `PLAN.md` del kit: lo hecho como fases cerradas (marcadas `[x]`) y lo que sigue con su «Terminado significa». Como no hay pruebas automáticas, propón como primera fase nueva una red mínima de pruebas.
5. **Decisiones:** `DECISIONES.md` con D-0001 «método ALOIO v1 aplicado» y lo que se pueda reconstruir del historial (marcando «reconstruido»).
6. **Arranque y comandos:** copia `scripts/session-start.sh`, los dos comandos a `.claude/commands/` y crea `.claude/settings.json` con el gancho.
7. **Historia:** `docs/bitacora/historia.md` desde las conversaciones guardadas de Claude Code de este proyecto en la PC y el historial de git (abril a octubre de 2026). Sigue «Archivo de construcción» del README, incluida la copia a `aloio-historial` con claves borradas.
8. **Comprobar:** `npm run lint` y `npm run build` siguen pasando; simula el arranque.
9. **Cerrar:** guarda, sube a GitHub, borra este archivo, escribe `v1` en `docs/metodo-aloio/VERSION` y dale el resumen a Gregory.

## Cuidados
- El certificado de firma (`cert.pfx`) está fuera de git: no lo toques ni lo menciones con su ruta.
- No cambies código de la app en esta sesión: solo el método.
