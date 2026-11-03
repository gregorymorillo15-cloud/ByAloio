# Estado del proyecto

_Última actualización: 2026-10-28 10:55 · por: cierre de sesión de Claude Code_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primer cliente: Best Vacations Tours (BVT).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas. La etapa cero se hizo en claude.ai y en las primeras sesiones de Claude Code.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): la Plantilla 2 está cerrada, oficial en su v1.5. Faltan la P1 con colores de marca (B3) y la P3 (B5).
  - Carril A (la app): la fase 0 no ha empezado (0 %).
- **Semáforo:** verde. La última tarea comprobada fue el 2026-10-25 (Euro Disney v4, aceptado como referencia de la P2 1.5).
- **Esperando del cliente:** los clips r1–r5 de la asesora para la P1 v4 · desde 2026-10-28 10:55
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Plantilla 2 oficial v1.5**, aprobada con 5 tours: Monumentos v5, Euro Disney v4, Círculo Imperial v2, Inglaterra y Escocia v6 y Japón v6.
  - El método está en `templates/plantilla-2/template.json → metodo_1_5`.
  - La referencia está en `referencia/plantilla-2-v1.5/`.
- **Sello de destino:** catálogo `header.title_styles` de la P2 (japon, reino_unido, europa, paris, disney, imperial). El EDL lo elige con `tour.estilo_titulo`.
- **Plantilla 1 validada:** su referencia y su EDL están en `referencia/plantilla-1-v3/` y son la base del test golden. **Plantilla 3** en borrador.
- **Herramientas manuales** en `tools/`:
  - `transcribir.py`;
  - `revisar_voz.py`, `revisar_voz_trozos.py` y `recortar_voz.py` (errores de la locutora);
  - `footage_buscar.py`, `footage_pixabay.py`, `footage_envato.py` y `footage_pexels.py`;
  - `recetas/p2_graficos.py`;
  - `check_env.py`.
- **Entorno sin permisos de administrador:** Python con uv en `.venv` y ffmpeg portátil en `bin/win`.
- **Lo que vive fuera de git:**
  - el material del cliente: `documentos/` (fichas con cuentas bancarias), `videos/` y `EFECTOS DE SONIDO/`;
  - las pruebas: `pruebas/`.

## Qué se hizo desde la última revisión
- 2026-10-28: se aplicó el método ALOIO v1 (bitácora, plan, arranque automático, comandos de sesión, historia y copia limpia de las conversaciones en `aloio-historial`).
- 2026-10-28: Gregory eligió seguir con la P1.
  - Se recuperó el video v3 de la P1 en `referencia/BVT_Japon_asesoras_v3.mp4`, fuera de git.
  - Gregory pidió que la P1 lleve las transiciones y sonidos de la P2 (D-0020).
  - Los clips de la asesora no están en la PC (E-0011).

## Próximos pasos
1. **P1 v4 (B3), elegida por Gregory el 2026-10-28:** Japón con asesoras con las transiciones y sonidos de la P2 (D-0020), sin tarjeta final, solo video y con sello de destino. **Esperando los clips r1–r5 de la asesora**, que no están en la PC (la v3 se hizo en claude.ai).
2. Instalar yt-dlp para footage difícil (aprobado; plan y protecciones en `docs/PLAN_IMPLEMENTACION.md` §5).
3. Cuando Gregory conecte la clave de Anthropic: fase 2 (la app decide con Claude lo que hoy se hace a mano en el carril B).

## Bloqueos
- **P1 v4:** faltan los clips r1–r5 de la asesora (E-0011). Candidatos en Google Drive: `copy_….mov` (26 sep) y `0903(…).mp4` (3 sep). Gregory debe confirmarlos y descargarlos a `videos/Japon asesoras/`.
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): conseguir licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- ¿App solo para ALOIO o para vender a agencias? ¿Windows, Mac o ambos?
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0001 a E-0005 y E-0011 de `ERRORES.md`.

## Pruebas
- Todavía no hay pruebas automáticas: el motor no existe. El test golden nace en la fase 1.
- Comprobación del entorno: `.venv/Scripts/python tools/check_env.py`. El 2026-10-28 está todo en verde salvo el CLI de Hypit (bajado sin dependencias; no frena nada).

## Gasto en IA del mes
- FALTA: no se mide. El registro de costo por video llega en la fase 2.

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle por fase: `docs/PLAN_IMPLEMENTACION.md`)
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md`
- Historia: `docs/bitacora/historia.md`
- Conversaciones (copia limpia): repositorio privado `aloio-historial`, carpeta `bestvacationstours-videoapp/`
