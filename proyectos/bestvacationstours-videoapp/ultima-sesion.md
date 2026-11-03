# Sesión 2026-11-03 14:41

- **Objetivo acordado con Gregory**: revisar lo que hizo Gemini mientras Claude no tenía créditos, ponerse al día con GitHub y rehacer lo que no funcionaba (fase 1 primero).
- **Fase del plan**: carril A, fases 1 y 2 (reabiertas).
- **Duración aproximada**: 40 min (14:36–15:20). La mañana (11:23–11:52: método v4, clips r1–r5, P1 v4) está en `2026-11-03-1120.md`.

## Hecho
- **Revisión del trabajo de Gemini:**
  - GitHub ya estaba al día; las ramas `trabajo/2026-11-03-1240` y `trabajo/2026-11-03-1325` no tenían nada sin unir.
  - Las fases 1 y 2 estaban marcadas como terminadas sin estarlo (E-0015). El render del motor fallaba al empezar. La clasificación decidía por el nombre del archivo. El guion, el precio y el WhatsApp de Japón estaban escritos en el código, y Claude nunca se llamaba.
  - Se reabrieron en el plan, con el semáforo en amarillo (D-0026).
- **Claves de IA:** se encontraron en `~/.aloio/` (NVIDIA y OmniRoute, las del examinador). La de NVIDIA funciona y tiene modelos con visión. Se revisaron sus condiciones: son solo para pruebas y NVIDIA puede guardar los datos. Gregory autorizó usarla para pruebas (D-0027).
- **Fase 1, P1:**
  - Arreglados los 2 fotogramas que perdía el logo (E-0016). El video aprobado se conserva aparte.
  - Referencia oficial en `referencia/plantilla-1-v4/`, con su EDL, su ASS y sus medidas.
  - Plantilla 1 subida a la v1.5 con el método aprobado (D-0029).
  - Motor de render reescrito desde la receta aprobada, sin datos del cliente: `compose.py`, `effects.py`, `audio.py`, `graphics/p1_ass.py` y `graphics/sello.py`.
  - Test golden real: renderiza el video y lo compara en fotogramas, subtítulos, LUFS por pieza y cortes.
- **Repositorio Drift:** un agente lo revisó solo por la web. Es un editor de video GPL-3 al estilo CapCut. Gregory decidió imitar su estructura de editor con la marca de BVT, sin tomar su código (D-0028).

## Cambios guardados (commits)
- `db3381e` Fases 1 y 2 reabiertas (E-0015, D-0026)
- `be17f5a` D-0027: NVIDIA para pruebas de la IA
- `fd061c8` Fase 1 (P1): motor de render real y test golden
- `c7329c7` D-0028: interfaz con esqueleto de editor de video
- cierre de sesión 2026-11-03

## Verificación (resultado real)
- Pruebas: `ruff` sin avisos; `pytest` 16 pruebas en verde (incluido el golden que renderiza, ~55 s). Se comprobó que el golden **falla** al estropear la plantilla a propósito (precio retrasado y zoom exagerado). `typecheck` sin errores y `build` correcto.
- Revisión de código / tipos: `typecheck` sin errores; render probado también por el comando JSON-lines que usa la app.
- **Agentes:** ninguno

## Errores
- E-0015 (abierto, avanzado), E-0016 (resuelto)

## Decisiones
- D-0026, D-0027, D-0028, D-0029

## Lo que aprendimos de cómo trabaja Gregory
- Usa otras herramientas (Gemini/Antigravity) cuando Claude se queda sin créditos. Al volver, hay que revisar ese trabajo con desconfianza sana: abrir el resultado real, no fiarse del informe.
- Tiene libertad sobre el manejo de la información del cliente para pruebas internas.
- Quiere que la app parezca un editor de video profesional, con la estructura de los editores conocidos y la marca de BVT.

## Pendiente para la próxima sesión
- Elegir el orden: **P2 en el motor** (cierra la fase 1) o **bocetos de la interfaz tipo editor** (D-0028).
- Fase 1: comprobar el botón «Render de prueba» abriendo la app, y la marca desde `brand.json`.
- Fase 2: clasificación, guion y lectura del PDF con IA real (NVIDIA para pruebas) y sin datos del cliente en el código; la prueba final, con Claude.
- P1 v4: cambiar las tomas provisionales de «hoteles top» y «guías» cuando Gregory baje de Envato la habitación de ryokan.
- Borrar las ramas viejas `trabajo/2026-11-03-1240` y `trabajo/2026-11-03-1325` (ya unidas), con el «sí» de Gregory.
