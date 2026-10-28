# Regularizar Reels Studio (Best Vacations Tours) con el método ALOIO v1

Para el agente de este proyecto. Gregory te pidió «trae lo nuevo de GitHub» y llegó este archivo. **Antes de tocar nada**, lee el procedimiento general en `docs/metodo-aloio/README.md` (pasos 1 a 7) y sigue estas instrucciones particulares. Todo lo que le digas a Gregory, en español llano.

## Cómo está hoy (revisado desde la nube el 2026-10-27)
- Proyecto de **cliente** (Best Vacations Tours). 12 cambios desde el 2026-10-24; el último, el 2026-10-25 («P2 1.5: Euro Disney v4»). Gregory trabaja en él a diario, así que **es probable que haya cambios en la PC que no están en GitHub**: comprueba primero (paso 1 del README).
- El estado vive dentro de `CLAUDE.md`, en la sección «Estado actual».
- El plan es `docs/PLAN_IMPLEMENTACION.md` (fases 0 a 7 del carril A y carril B de videos de prueba). Ya está por fases.
- No tiene bitácora, comandos de sesión ni arranque automático. Tiene skills propias en `.claude/skills/` (hypit, desmontar-referencia, producir-video-prueba).

## Qué hacer
1. **Plan para Gregory:** qué se crea, qué se mueve y qué queda igual. Espera su «sí».
2. **Estado:** mueve el contenido de «Estado actual» de `CLAUDE.md` a `docs/bitacora/ESTADO.md` (plantilla del kit). En `CLAUDE.md` deja en su lugar una línea: «El estado vive en `docs/bitacora/ESTADO.md`». El resto de `CLAUDE.md` (stack, reglas de edición, gráficos, convenciones) **no se toca**.
3. **Plan:** crea `docs/PLAN.md` con las fases del carril A y el carril B, cada una con su «Terminado significa» (sácalo de las «condiciones de salida» de `PLAN_IMPLEMENTACION.md`) y las casillas de lo ya hecho. Agrúpalas por hitos de cobro **solo si Gregory te dice cómo se cobra este proyecto** (pregúntale). `PLAN_IMPLEMENTACION.md` se conserva como detalle (prompts por fase, estructura) y `PLAN.md` lo enlaza.
4. **Decisiones:** `DECISIONES.md` con D-0001 «método ALOIO v1 aplicado» y las decisiones que hoy están repartidas en `CLAUDE.md` y los documentos (plantilla 2 oficial v1.5, sello de destino, sin tarjeta final, nada con marca de agua, footage solo de video…), marcadas «reconstruido» con su fecha.
5. **Errores:** `ERRORES.md` con los problemas conocidos (errores de la locutora, licencias pendientes de Uni Neue y Mistical Spring, músicas con derechos no aptas para pauta) como abiertos.
6. **Arranque y comandos:** copia `scripts/session-start.sh`, los dos comandos y une el gancho a `.claude/settings.json` sin borrar lo que tenga.
7. **Historia:** `docs/bitacora/historia.md` desde la etapa cero (chat de claude.ai de hace unos días: Hypit, referencias, videos v1 a v5, voz y tipografía), las conversaciones guardadas de Claude Code de este proyecto y el historial de git. Sigue «Archivo de construcción» del README.
8. **Comprobar:** `python tools/check_env.py` sigue en verde; simula el arranque.
9. **Cerrar:** guarda, sube a GitHub, borra este archivo, escribe `v1` en `docs/metodo-aloio/VERSION` y dale el resumen a Gregory.

## Cuidados
- `documentos/`, `videos/` y `EFECTOS DE SONIDO/` están fuera de git a propósito (cuentas bancarias del cliente, material pesado). No los subas ni los copies a `aloio-historial`.
- Datos del cliente: en la copia de conversaciones, borra también cuentas bancarias y datos personales de la clienta y la asesora.
