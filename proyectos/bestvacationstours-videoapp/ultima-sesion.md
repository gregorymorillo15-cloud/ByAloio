# Sesión 2026-11-19 (sigue la del 2026-11-18 14:05)

- **Objetivo acordado con Gregory**: terminar la segunda vuelta del paso 8 (los cambios de la asesora y guardar el plan) con las
  revisiones de los agentes; al terminar las revisiones, cerrar la sesión («cuando termine cierra la sesión»).
- **Fase del plan**: fase 4 (interfaz), paso 8, partes 2 y 3 de 3. Rama `trabajo/2026-11-16-1146`.
- **Duración aproximada**: mañana del 2026-11-19, hasta las 11:50.

## Hecho
- **Permisos (D-0059):** Gregory autorizó todo («no quiero tener que estar diciendo que sí a cada rato»). Permisos abiertos en
  `.claude/settings.local.json` (archivo personal, fuera de git); siguen preguntando solo `git push --force`, `git push origin main` y
  `git reset --hard`. Para que los agentes arranquen, el modo automático va apagado (E-0051); Context Mode se queda.
- **Pruebas primero (ANBU 4):** 88 pruebas nuevas de la app y 2 del motor (`edlCambios2`, `guardarPlan2`, `planesDeMuestra`,
  `engine/tests/test_planes_de_la_app.py`); 59 fallaban por lo que corrige el diseño (`991bec2`).
- **Código de la segunda vuelta** (`da3ca58`), puntos 1 a 16 del diseño: datos del tour por plantilla; precio y fechas
  obligatorios en la P1; textos sin separadores, invisibles ni marcas de subtítulo; enlace `https://`; `revisarNombreArchivo`
  publicada; descripción nueva en `why`; clips más cortos que la toma; red de seguridad por tipo de problema; precio al menos 2 s y
  regla 11 siempre; «Este video no muestra precio»; cortes del sello, la fecha y el precio protegidos al quitar; `seleccion`;
  `leerEdl` copia y valida la copia; `escribirAtomico` borra el temporal y lo crea con `wx`; `guardarPlan` compara con el plan del
  disco, revisa archivos nuevos y no muestra rutas.
- **Planes de muestra:** dos planes cambiados por la app (P1 y P2, seis cambios cada uno) que el motor valida.
- Gregory pidió el plan completo de la app; se le explicó (paso 8 de 12 de la fase 4 y las fases 1 a 7).
- Gregory: los destellos de Japón P2 no se tocan mientras el cliente no pida cambios en ese video (D-0059).

## Verificación (resultado real)
- App: `npm test` **927 en verde, 0 saltadas**. `npm run typecheck`: código 0. `npm run format`: sin avisos. `npm run build`: código 0.
- Motor: `pytest engine/tests` **182 en verde** (180 + las 2 de los planes de muestra).
- **Sabotajes: 26 de 26 detectados** (temporal con «w», sin comparar con el disco, sin revisar archivos nuevos, sin código en la
  consola, nombre corto, `leerEdl` devolviendo el original, precio sin mínimo, sin regla 11, P2 sin precio, pieza sin ajustar al
  fotograma, sello/fecha/precio en el corte, clips cortos, margen de un fotograma, voz sin imagen, kicker en la P1, precio P2 no
  obligatorio, marcas de subtítulo, enlace sin https, nombres reservados, tramo que acaba en punto, why viejo, sin `seleccion`,
  toma nueva nula).
- No se renderizó ningún video.

## Agentes
- ANBU 4: escribió las pruebas de la segunda vuelta antes del código.
- ANBU 7: **APROBADO con avisos** (3 medios, 12 bajos).
- ANBU 9: **DEVUELTO** (3 medios: archivo de una toma «escena» sin revisar, textos del tour sin revisar al guardar, datos que el
  panel no cambia se pueden cambiar; 2 bajos). Cerrados de verdad: temporal con enlace duro, errores con rutas, `leerEdl`, nombres.
- ANBU 10: **DEVUELTO** (4 medios: clips cortos que se cuelan si otro desaparece, fecha sin precio al quitar una toma, guardar sin
  las reglas del panel, datos que el video no muestra; 2 bajos). Cerrados: A1, A2, M1–M4.
- Kakashi: no se llamó (va después de la tercera vuelta).
- Lista completa de arreglos: `docs/planes/2026-11-16-paso8-cambios.md`, «Tercera vuelta (pendiente, 2026-11-19)».

## Errores
- E-0050: `leerEdl` reordenaba los campos (del 2026-11-18, ya arreglado).
- E-0051: los agentes no arrancan con el modo automático encendido porque Context Mode modifica la llamada.
- E-0052: escribir los separadores de línea de Unicode tal cual en un patrón rompe el archivo.

## Decisiones
- D-0058: las 4 decisiones de Gregory del 2026-11-18 (quitar con destello se rechaza; precio y fechas obligatorios en la P1; precio
  al menos 2 s; P2 sin precio se avisa).
- D-0059: permisos abiertos y modo automático apagado; Context Mode se queda; los destellos de Japón no se tocan sin pedido del cliente.

## Lo que aprendimos de cómo trabaja Gregory
- No quiere aprobar cada paso: autoriza todo el trabajo, salvo instalar algo nuevo y unir a `main`.
- Quiere ver el plan completo de la app cuando pregunta «cómo sigue», no solo el paso actual.
- Lo que el cliente no ha pedido no se toca (destellos de Japón).

## Pendiente para la próxima sesión
1. **Tercera vuelta del paso 8** (lista en el diseño): pruebas primero (ANBU 4), arreglos, batería completa y sabotajes; después
   ANBU 9 y ANBU 10 otra vez, y Kakashi.
2. Unir la rama a `main` con el «sí» de Gregory.
3. Paso 9 (el panel en React).
