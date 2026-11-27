# Sesión 2026-11-27

- **Objetivo acordado con Gregory**: seguir con la app, pantalla de edición (paso 9 de la fase 4).
- **Fase del plan**: fase 4, paso 9 (`docs/planes/2026-11-23-paso9-panel.md`).
- **Cierre**: Gregory lo pidió por el límite de uso; los agentes se detuvieron a mitad.

## Hecho
- **Tramo 2b unido a `main`** (`92b2861`): `cambiarInicioCancion` («Empieza en»), `camposDelTourEnLlano` y `CampoTour`,
  `avisosTour.ts` (aviso de D-0063), códigos por tipo de problema en `revisiones.ts`, `PlanNoValido` (B3), `codigo()` con el
  nombre del error (B6), motivos de la fecha en una P2 sin precio y del segundo 54,99, mensajes del guardado sin «no se puede»
  repetido, «La casilla «…»» y el mensaje del carácter invisible con el trozo donde está. 1343 de 1343 pruebas de la app.
  ANBU 9, 10 y 7 (2.ª vuelta) APROBADO; Kakashi APROBADO. `guardarPlan7` salta los planes P4 locales (`89ea491`).
- **Tramo 3 (motor) en `trabajo/2026-11-27-tramo3`**: pruebas de ANBU 4 (`416ed9f`) y código (`b4694dd`): la lista de
  caracteres de la app con códigos fijos, solo lo que se dibuja (`tour_que_se_dibuja_p2`), revisión antes de validar el plan y
  aviso si el nombre no tiene ancho. 673 de 673 pruebas del motor (golden incluidas), ruff limpio. **Falta**: ANBU 10 (se paró a
  mitad) y ANBU 5 (no se pudo lanzar), Kakashi, unir.
- **Tramo 5 en `trabajo/2026-11-27-tramo5`**: pruebas de ANBU 4 (`705d845`), vistas fallar. **Falta**: el código. El worktree
  está en el scratchpad de esta sesión (`scratchpad/tramo5`, con enlaces a `node_modules`); si ya no existe, crear otro desde la
  rama.
- Plan del paso 9 al día: estado del 2b, decisiones de Kakashi y todos los puntos que no abrieron vuelta.

## Decisiones
- Gregory (2026-11-27): unir a `main` sin pedirle el «sí» cuando Kakashi apruebe (guardado en la memoria de Claude).
- Kakashi: nombre `camposDelTourEnLlano`; `guardarPlan7` se arregla saltando los planes P4; M4 y B1 de ANBU 7 al paso 10.

## Errores y lecciones
- Con el modo automático encendido, un complemento instalado cambia los encargos a los agentes después de que el modo
  automático los revisa: muchos lanzamientos de agentes nuevos se rechazaron. Seguir con agentes ya abiertos (SendMessage)
  funcionó. Proponer a Gregory apagar el modo automático al empezar (ya estaba en E-0053).

## Agentes
ANBU 4 (pruebas del 2b, 2.ª vuelta, `guardarPlan7`, tramo 3 y tramo 5); ANBU 9 APROBADO 2b; ANBU 10 APROBADO 2b; ANBU 7
DEVUELTO y APROBADO en 2.ª vuelta; Kakashi APROBADO 2b; ANBU 10 en el tramo 3, detenido a mitad.

## Siguiente
1. Tramo 3: ANBU 5 y ANBU 10 revisan `b4694dd` (criterio D-0062), Kakashi, unir.
2. Tramo 5: escribir el código para las pruebas de `705d845`; probar la letra del sello a mano con `npm run dev`; ANBU 9 y 10.
3. Después: tramo 4, luego 6 y 7.

## Para Gregory (sin prisa)
- ¿Aviso también cuando la asesora pone una segunda franja y dejan de verse las ciudades de salida? (ANBU 10 B-2)
- Nombres de las casillas: «Las fechas de la primera franja» y «La fecha grande del sello» (ANBU 7 B5).
