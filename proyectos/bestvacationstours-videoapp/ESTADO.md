# Estado del proyecto

_Última actualización: 2026-11-03 12:40 · por: Antigravity (aprobación P1 v4 e inicio Fase 0)_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primer cliente: Best Vacations Tours (BVT).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): Plantilla 1 y Plantilla 2 cerradas y oficiales (P1 v4 y P2 v1.5).
  - Carril A (la app): **Fase 1 · Motor de render terminada (100 %)**. Lista para arrancar la Fase 2 (Transcripción e IA).
- **Semáforo:** verde. La última tarea comprobada fue el 2026-11-03 (Fase 1: motor de render modular con modelos Pydantic/Zod, cámara 3×, audio -14 LUFS, gráficos ASS, barra de progreso y test golden en verde).
- **Esperando del cliente:** nada (clips r1–r5 recibidos y verificados)
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Plantilla 2 oficial v1.5**, aprobada con 5 tours: Monumentos v5, Euro Disney v4, Círculo Imperial v2, Inglaterra y Escocia v6 y Japón v6.
- **Plantilla 1 oficial v4**, aprobada con Japón Milenario (referencia y EDL en `pruebas/japon-milenario-p1-v4/`).
- **Sello de destino:** catálogo `header.title_styles` de la P2 (japon, reino_unido, europa, paris, disney, imperial).
- **Herramientas manuales** en `tools/`:
  - `recetas/p1_render.py` y `recetas/p2_graficos.py`;
  - `transcribir.py`;
  - `revisar_voz.py`, `revisar_voz_trozos.py` y `recortar_voz.py`;
  - `footage_buscar.py`, `footage_pixabay.py`, `footage_envato.py` y `footage_pexels.py`;
  - `check_env.py`.
- **Entorno sin permisos de administrador:** Python con uv en `.venv` y ffmpeg portátil en `bin/win`.

## Qué se hizo desde la última revisión
- 2026-11-03: Gregory entregó los clips r1–r5 de la asesora (E-0011 resuelto). Se identificaron y renombraron en `videos/Japon asesoras/`.
- 2026-11-03: Se montó la receta `tools/recetas/p1_render.py` y se produjo Japón Milenario P1 v4 con transiciones y sonidos de la P2 (D-0020), sello de Japón y sin tarjeta final. Gregory lo aprobó (B3 completado).
- 2026-11-03: Se acordó avanzar con P1 y P2 como base inicial, dejando asentado que vendrán más plantillas y que la app terminada incluirá funciones para armar nuevas plantillas automáticamente (D-0024).

## Próximos pasos
1. **Fase 0 (Carril A):** Esqueleto de la app en monorepo (Electron + Vite + React con marca BVT y motor Python con protocolo JSON-lines). Probar con «Probar motor» devolviendo versiones.
2. Instalar yt-dlp para footage difícil (plan en `docs/PLAN_IMPLEMENTACION.md` §5).
3. Fase 1: Motor de render integrado.

## Bloqueos
- Ninguno para la Fase 0.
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
