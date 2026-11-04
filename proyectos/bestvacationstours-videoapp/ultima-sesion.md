# Sesión 2026-11-04 11:46

- **Objetivo acordado con Gregory**:
  1. Corregir los tres fallos que hallaron los exámenes de los agentes del cerebro (proyecto que se pierde sin aviso, ventana sin protección, orden que reescribía el código), con pruebas primero.
  2. Empezar la interfaz tipo editor (D-0028): bocetos con la marca de BVT para elegir.
- **Fase del plan**: carril A, fase 1 (app sin fallas silenciosas) y fase 4 (interfaz).
- **Duración aproximada**: 3 h 45 min (11:46–15:30). 11:46–12:28 y 14:30–15:30 con Claude Code; 12:41–14:35 Gregory siguió con Antigravity / Gemini.

## Hecho
- **App sin fallas graves (E-0023):**
  - un `project.json` dañado ya no se pisa (error claro con la ruta); guardado atómico (`.tmp` + `fsync` + renombrado con reintentos);
  - ventana con `sandbox: true`, enlaces filtrados (`abrirEnlaceExterno`) y navegación fuera de la app bloqueada (`esNavegacionPropia`, hueco anterior hallado por ANBU 9);
  - `format` con `--check`; primeras 36 pruebas de la app con `node --test` (Node 24, sin instalar nada), también en CI;
  - Gregory abrió la app de verdad: abre normal y el botón de render sigue funcionando con la P1.
  - ANBU 10 auditó el resto de la app: 15 hallazgos anotados en `docs/PLAN.md` (dos críticos en `engineClient.ts`).
- **Interfaz (D-0028, D-0033, D-0034, D-0037):**
  - Ging aprobó el camino en limpio (sin código ni aspecto de Drift).
  - Datos reales de Japón P1 v4 para los bocetos (`datos.js`, fotogramas y onda de audio del video aprobado).
  - Gemini hizo 3 bocetos y dejó elegido el B; Gregory cambió al C («se nota a leguas que fue hecho con IA»).
  - Claude rehízo el C en tres rondas: la 1 (ANBU 7 DEVUELTO, 9 arreglos), la 2 con esos arreglos y la 3 a semejanza de la imagen de referencia de Gregory (`docs/referencias/interfaz/2026-11-04-editor-referencia.png`) con los colores de BVT. **Gregory la aprobó** (D-0037).
- **Mapa de la app (ANBU 2):** `docs/diagramas/mapa-de-la-app.html`, con el recorrido de la asesora y las pantallas con su estado; puesto al día con las respuestas de Gregory.
- **Respuestas de Gregory (D-0035, D-0036):** siempre video, nunca fotos; app para Cristian (BVT), luego para otras agencias, Windows y Mac; la clave de IA la pone y paga el cliente; carpeta de trabajo por destino y de música; la asesora puede hacer todo lo que no dañe la app; crear plantillas desde un video de referencia dentro de la app (sin Hypit).
- **Bitácora corregida:** Gemini había escrito que se eligió el B y había dado la sesión por cerrada; se corrigió al C.

## Cambios guardados (commits)
- `50ff437` App: el proyecto dañado ya no se pisa, guardado atómico, ventana con sandbox… (E-0023)
- `ac53efe` Interfaz: boceto C elegido por Gregory (D-0033) y rehecho en dos rondas con la revisión de ANBU 7
- `8e1a3e5` Bitácora: el boceto base es el C (Gemini había dejado el B)
- `733b133` Mapa de la app (ANBU 2) y referencia visual del editor guardada (D-0034)
- `77caf3b` Boceto C ronda 3 a semejanza de la referencia (D-0034); sin fotos (D-0035); respuestas de Gregory (D-0036)
- `ee27967` Aspecto de la interfaz aprobado por Gregory (D-0037)
- `2283d4d` cierre de sesión 2026-11-04 (revisado por Kakashi: APROBADO para unir a main)

## Verificación (resultado real)
- Pruebas: `pytest` 90 en verde, 0 saltadas (142,7 s, con las golden de P1 y P2); app 36 en verde. Sabotajes: deshacer los arreglos del proyecto y los enlaces hizo fallar 6 pruebas; deshacer el bloqueo de navegación y de credenciales, 3.
- Revisión de código / tipos: `ruff` sin avisos; `npm run typecheck` sin errores; `npm run build` falló al cerrar por una pieza de compilación borrada (E-0024) y pasó tras restaurarla.
- Bocetos: revisión de la skill de diseño en un navegador real; 0 fallos a tamaño de escritorio (quedan los de tableta y celular, anchos que la app no usa).
- **Agentes:** ANBU 4: pruebas primero (11 en rojo); ANBU 10: 15 hallazgos (solo reporta); ANBU 7: APROBADO (4 avisos, código); ANBU 9: APROBADO (4 hallazgos, 1 medio); Kakashi: APROBADO (3 avisos); Ging: APROBADO con condiciones; ANBU 7: DEVUELTO (9 hallazgos, boceto C ronda 1); ANBU 2: mapa de la app; Kakashi: APROBADO (unir a main, 3 avisos menores)

## Errores
- E-0023 (resuelto), E-0024 (resuelto)

## Decisiones
- D-0033 (cambiada del B al C), D-0034, D-0035, D-0036, D-0037

## Lo que aprendimos de cómo trabaja Gregory
- Elige mejor viendo: dijo B, luego C, y lo que de verdad quería se vio cuando trajo una imagen de referencia. Para lo visual, pedir pronto una imagen de lo que le gusta.
- Le molesta lo que «se nota hecho con IA»: emojis, palabras de programador, demasiados colores.
- Trabaja también con Gemini en la misma sesión; al volver, revisar lo que dejó escrito (estado, decisiones, diario) antes de seguir.
- La app es para personas que no saben editar: cada pantalla debe entenderse sin saber de video.

## Pendiente para la próxima sesión
- Arreglos críticos de ANBU 10 en `engineClient.ts` (motor que se cae o se cuelga sin aviso; motor ausente en una PC nueva).
- Plan de construcción en React de la pantalla aprobada (ANBU 1), con la carpeta de trabajo (D-0036); luego ANBU 7 y ANBU 13.
- Decidir con Gregory: música con licencia, si se juntan las pantallas del plan y si se rehace Japón P2 sin la foto de Arashiyama.
