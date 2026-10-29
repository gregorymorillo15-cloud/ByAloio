# Sesión 2026-10-28 10:07

- **Objetivo acordado con Gregory**: traer lo nuevo de GitHub y aplicar el método ALOIO v1.
- **Fase del plan**: ninguna de construcción (organización del proyecto).
- **Duración aproximada**: 50 min (10:07–10:55)

## Hecho
- **Segunda parte, Plantilla 1:**
  - Se recuperó el video v3 desde el enlace de su README: `referencia/BVT_Japon_asesoras_v3.mp4`, 36,7 s, fuera de git.
  - Se revisó contra la P1 1.4. La v3 todavía tiene la tarjeta final, una foto con zoom (el ryokan), la fuente Mistical Spring y subtítulos que se pierden sobre fondos claros.
  - Gregory pidió las transiciones y sonidos de la P2 (D-0020).
  - No se pudo regenerar: los clips de la asesora no están en la PC (E-0011).
- **Primera parte, método ALOIO:**
- Bajaron de GitHub los 2 cambios del kit ALOIO v1, sin choques con lo local.
- El estado salió del `CLAUDE.md` y pasó a `docs/bitacora/ESTADO.md`. Al final del `CLAUDE.md` se añadió la sección del método.
- Se crearon:
  - `docs/PLAN.md`, con los carriles A y B y su «Terminado significa»;
  - `DECISIONES.md`, con D-0001 a D-0019 (las anteriores, reconstruidas);
  - `ERRORES.md`, con E-0001 a E-0010 (5 abiertos y 3 lecciones activas);
  - `historia.md`;
  - el arranque automático, `/iniciar-sesion` y `/cerrar-sesion`.
- Se subió al repositorio privado `aloio-historial` (carpeta `bestvacationstours-videoapp/`) la copia limpia de las 4 conversaciones. Se borró:
  - 228 capturas;
  - la clave de Pixabay y la cookie de Envato;
  - cuentas bancarias y números largos;
  - teléfonos y correos;
  - usuarios de redes sociales;
  - cadenas que parecen claves.

## Cambios guardados (commits)
- «Método ALOIO v1 aplicado» (en este repositorio) y la copia en `aloio-historial`.

## Verificación (resultado real)
- Pruebas: el proyecto todavía no tiene pruebas automáticas. Se corrió `check_env.py` y se simuló el arranque (ver el commit).
- Revisión de código / tipos: no aplica (solo documentación y configuración).

## Errores
- E-0011 (abierto): faltan los clips de la asesora de la P1.

## Decisiones
- D-0001 (método ALOIO v1, sin hitos de cobro, historial en `aloio-historial` para todos los proyectos).
- D-0020 (la P1 lleva las transiciones y sonidos de la P2).

## Lo que aprendimos de cómo trabaja Gregory
- Todos sus proyectos guardan el historial en el mismo repositorio privado `aloio-historial`, con una carpeta por proyecto.
- Espera que las plantillas compartan lo aprendido: lo que funcionó en una (transiciones y sonidos de la P2) debe pasar a las demás.

## Pendiente para la próxima sesión
- Con los clips en `videos/Japon asesoras/`: identificar r1–r5 y montar la P1 v4 con las transiciones y sonidos de la P2. Además: sin tarjeta final, solo video y sello de Japón.
- Instalar yt-dlp (aprobado).
