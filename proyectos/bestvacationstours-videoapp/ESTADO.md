# Estado del proyecto

_Última actualización: 2026-12-04 16:30 · por: Claude Code, cierre de la sesión del video de pizarra «Tu viaje, sin estrés»_

## Lo vigente (2026-12-04)
- **Hoy (2026-12-04, D-0080 y D-0081):** idea nueva del cliente: pasar a **video de pizarra blanca** el carrusel de WhatsApp del «paso a paso» después de reservar (etapa de nutrición). Hecha la **v1**: `pruebas/carrusel/v1/BVT_Pizarra_TuViajeSinEstres_v1.mp4` (horizontal, 60,6 s, 7,9 MB) con **voz clonada de la asesora** (Voicebox, excepción solo para videos de pizarra) y dibujos de líneas hechos con código en colores de BVT. Recetas: `tools/recetas/pizarra.py` y `tools/recetas/voz_voicebox.py`. **Esperando la aprobación de Gregory y del cliente**; cuando se apruebe, se vuelve plantilla (P5 «Pizarra»).
- **Ayer (2026-12-03, D-0078 y D-0079):** Monumentos de Europa v2 y Turquía Icónica v2 (solo cambios de texto del cliente).
- **Dónde vamos:** fase 4 del plan (interfaz), paso 9 (el panel de edición). **Tramo 6 unido a `main`** (Kakashi APROBADO, D-0076). Paso 9: 11 de 18 tramos, más la limpieza 4L.
- **Siguiente:** tramo 7 (estado, tiempo y avisos sin pantalla), con pruebas de ANBU 4 primero y los revisores que diga el plan. Quedan los grupos 7 · 8+9 · 10a+10b · 11 · 12 (D-0074; cómo se trabaja dentro del grupo: D-0077).
- **Pruebas (cierre 2026-12-04, 16:30):** motor 1459 y app 1838 en verde; typecheck bien; ruff limpio en `engine/` y en las recetas nuevas (28 avisos viejos en otras herramientas de `tools/`, sin tocar).
- **Esperando de Gregory:** ver la v1 de la pizarra y decir si está aprobada o qué cambia; confirmar la franja del inicio de Monumentos de Europa («3 FECHAS: MARZO, JULIO Y OCTUBRE») y si Turquía lleva «Desde $2,749 P/P»; si en los tramos de seguridad un medio abre otra vuelta o solo un alto (D-0076); borrar las copias de trabajo y ramas viejas (E-0069); las 6 preguntas de «P4 en la app»; música de Black Friday. El resto, en «Decisiones pendientes».
- **Esperando del cliente:** el guion ajustado del video de pizarra (dijo que lo ajustaría) y si acepta «te acompaña en todo el proceso» en lugar de «garantizar un proceso exitoso» del visado; clips de la asesora para la P3; si el gancho «sin visa» del video 3 de Black Friday es cierto; la clave de Anthropic para cerrar la fase 2.
- **Semáforo:** verde.

## Ficha y detalle por fase
- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primero para Cristian, de Best Vacations Tours (BVT); después se estandariza para venderla a otras agencias. Windows y Mac (D-0036).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Avance ponderado del plan (2026-11-10, sin recalcular):** unos 38 %. Fase 0: 5/5; fase 1: 19,5/20; fase 2: 2,5/25; fase 3: 0/15; fase 4: 10/20; fase 5: 0,4/7; fase 6: 0,8/8. Desde entonces solo avanzó la fase 4 (paso 8 terminado y 11 de 18 tramos del paso 9); el plan no reparte el peso de la fase 4 por pasos, así que no se recalcula.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5). **Videos nuevos del cliente con la P2 (2026-11-13, D-0057):** Turquía Icónica v1 terminada; Europa Soñada v1 en borrador, **parada mientras el cliente no pida arreglos (D-0060)**.
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~98 %, solo falta la P3.** Hechos:
      - P1 y P2 iguales a las aprobadas (test golden);
      - marca desde `brand.json` (D-0032) y **área de reserva del logo medida (unidad B = 137 px) y comprobada antes de renderizar (D3, 2026-11-10)**;
      - **recetas del carril B sin textos ni letras fijas, leídos de la plantilla (B3 de ANBU 5, 2026-11-10)**;
      - botón de render probado por Gregory con P1 y P2;
      - fallos que no avisan arreglados (E-0033) y **formato para lo nuevo en verde (D-0051, E-0037, 2026-11-10)**;
      - **prueba de Gregory con un render real detenido a mitad: 0 procesos vivos (2026-11-06)**;
      - **el video a medias ya no queda en `out/` con nombre de terminado (E-0035, aprobado el 2026-11-10)**.

      Falta:
      - la P3, que espera los clips de Cristian.
    - **Fase 2 (IA): reabierta** (E-0015). Es lo que más pesa de todo el plan. **En curso (2026-11-13, D-0052):** la conexión con la IA (NVIDIA provisional solo en la app de pruebas, Claude listo para cuando haya clave) está construida y **unida a `main` el 2026-11-13** (rama `trabajo/2026-11-13-0835`, con el «sí» de Gregory y Kakashi APROBADO). Segunda y tercera vuelta hechas el 2026-11-13 (sesión 09:53): ANBU 9, ANBU 7 y ANBU 10 APROBADO, Kakashi APROBADO para guardar en la rama; sección «IA» de Ajustes construida (D-0053, D-0054). **Prueba real de Gregory: «Funciona», NVIDIA respondió en 51,1 s.** La revisión doble la devolvió dos veces (la 2.ª por E-0044). **E-0044 y E-0045 arreglados (`b1cda1c`, `a42694a`) y 3.ª revisión doble con revisores nuevos: A (Opus) y B (Sonnet) APROBADO, 774 pruebas en verde (2026-11-13).** Compila (código 0) y Kakashi APROBADO para unir.
    - **Fase 4 (interfaz): en construcción** (D-0037, D-0040, D-0041; plan en 12 pasos en `docs/planes/2026-11-04-interfaz-react.md`). Pasos 1 a 8 completados y unidos a `main`. **Paso 8 (los cambios de la asesora): terminado y unido a `main` el 2026-11-23** (`bb69993`, con el «sí» de Gregory). La cuarta (`257ac86`) la devolvieron ANBU 9 y ANBU 10 (2026-11-23). La quinta (`c1b7aaa` motor, `9343439` app) deja guardar con tomas sin video, no deja vaciar una parte de voz en off, aplica la regla 11 al mover el precio, deja cambiar las salidas siempre (D-0062) y el motor revisa los textos del tour al empezar. 1059 pruebas de la app y 261 del motor en verde. ANBU 5, ANBU 9 y ANBU 10 APROBADO; Kakashi APROBADO (tras poner al día la documentación). **Paso 9 (el panel de edición): en construcción, 2 de 17 tramos unidos a `main`** (`docs/planes/2026-11-23-paso9-panel.md`; D-0064, D-0065). Tramo 1a (precio, fecha y cara de la asesora) unido el 2026-11-23 (`eeac434`); tramo 1b (tomas, cortes y topes; tope de 2000 tomas; deshacer igual que en `main` gracias a la copia de lo que hizo la app) unido el 2026-11-24 (`ddc581d`). Los dos con ANBU 9, ANBU 10 y Kakashi APROBADO. **Tramo 1c (el panel y el guardado coinciden) y tramo B (boceto de los añadidos) aprobados el 2026-11-24** en la rama `trabajo/2026-11-24-1012`: la prueba del 1c no encontró desacuerdos (ANBU 9, ANBU 10 y Kakashi APROBADO); Gregory aprobó el boceto (D-0066). Unidos a `main` el 2026-11-24 (`662773d`, con el «sí» de Gregory). **Tramo 2a (caracteres y textos) aprobado por ANBU 9 y ANBU 10 en la 2.ª vuelta** en la rama `trabajo/2026-11-24-1420` (lista compartida de caracteres prohibidos en `tests/fixtures/caracteres-prohibidos.json`, tope de 1000 con motivo verdadero, enlace con sitio, licencia y origen que no se borran con la misma canción o video); ANBU 9, ANBU 10 y Kakashi APROBADO; unido a `main` el 2026-11-24 (`6a589cd`). Sigue el tramo 2b. **(Historia: el párrafo de arriba es del 2026-11-24; lo vigente está en la línea siguiente.)**
    - **Paso 9 al 2026-12-03:** tramo 6 aprobado por Kakashi (D-0076; rama `trabajo/2026-12-03-tramo6`). Sigue el tramo 7. Lo que no abrió vuelta, en «Para el paso 10» del plan e informes enteros en `docs/planes/2026-12-03-tramo6-informes.md`.
    - **(Historia) Paso 9 al 2026-12-02 (tarde):** los tramos que quedan van por grupos (D-0074): 3b+4L · 6 · 7 · 8+9 · 10a+10b · 11 · 12. **Grupo 3b + 4L aprobado por los revisores** (ANBU 5, ANBU 9 y ANBU 10 APROBADO, ningún alto) en la rama `trabajo/2026-12-02-3b`: listas de formatos y protocolos delante de cada `-i` (A-2), subtítulos hablados limpiados con aviso (D-0075) y la limpieza del tramo 4. Motor 1458 y app 1795 pruebas en verde, golden idénticas. **Falta Kakashi y unir el grupo a `main`.** Siguiente grupo: tramo 6.
- **Semáforo:** verde.
  - Bien: el paso 8 tiene los cambios de la asesora y un guardado que solo acepta lo que el panel sabe cambiar, con sus mismas reglas; quinta vuelta aprobada por ANBU 5, 9 y 10; 1059 pruebas de la app y 261 del motor en verde (2026-11-23); 1202 de la app con la prueba del tramo 1c (2026-11-24).
  - Falta: el resto del paso 9 (11 de 18 tramos con el 6, aprobado el 2026-12-03; quedan 7 · 8+9 · 10a+10b · 11 · 12); «P4 en la app»; la tarea pequeña de textos (para más tarde); la P3 (espera clips del cliente); subir Electron y Vite antes de entregar la app (D-0048).
- **Esperando de Gregory:** ver «Lo vigente» arriba y «Decisiones pendientes».
- **Esperando del cliente:**
  - los clips de una asesora entrevistada para la P3 (Cristian está de viaje; el mensaje ya está preparado).
  - **Black Friday (plantilla 4): OFICIAL, v1.0 (2026-11-30, D-0070).** Cristian la aprobó «por ahora»; planes en `referencia/plantilla-4-v1/`, videos en `NUEVA PLANTILLA/VIDEOS FINALES/` (fuera de git). Falta ponerla en la app («P4 en la app», fase 4 de `docs/PLAN.md`) y, antes de pautar, la licencia de la música (Hugel) y de las fuentes, y el gancho «sin visa» del video 3.
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI (motor, tipos y pruebas de la app). Compila sin errores. **Desde el 2026-11-06, `npm run dev` abre la ventana también desde la terminal de VS Code** (E-0034: lanzador `apps/desktop/scripts/sinRunAsNode.mjs`; ya no se usa `cross-env`).
- **Claves (D-0049, 2026-11-06):** la app solo guarda claves de una lista cerrada (Anthropic, NVIDIA, Pexels y Pixabay), cada una con un tope de tamaño; cualquier otra se rechaza con un aviso en español.
- **Fase 1, P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden la compara con `referencia/plantilla-1-v4/` (fotogramas, subtítulos idénticos, LUFS por pieza ±0,5, cortes ±1, logo igual al aprobado). Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan. Las golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **Fase 1, marca y reserva del logo (D-0032, D3, 2026-11-10):** colores, fuentes, textos y logo de BVT salen de `brand.json`; las plantillas los piden con «marca:<token>». El motor y la receta comprueban antes de renderizar que el sello (letra y sol), el bloque de precio, los subtítulos y los bordes respeten el área de reserva del logo (`unit_b_px = 137`).
- **Fase 1, recetas del carril B (B3, 2026-11-10):** `p1_render.py`, `p2_graficos.py` y `p2_render.py` leen textos fijos, letras y colores directo de la plantilla resuelta y delegan en las funciones del motor.
- **Video terminado solo cuando está completo (E-0035, D-0050, 2026-11-10):**
  - el motor escribe primero `work/<nombre>.creandose.mp4` y solo lo pasa a `out/` si terminó bien; al detener a mitad, en `out/` no queda nada a medias;
  - si el video anterior está abierto en un reproductor, reintenta y avisa en llano;
  - la pantalla «Videos listos» solo da un video por listo si el archivo está de verdad en `out/`; si no, dice «Falta el video»;
  - de la ruta guardada en `project.json` solo se usa el nombre del archivo, y `out/` no puede ser un enlace.
- **App (E-0018, E-0023, E-0025, E-0033, D-0051):** el botón de render pide la carpeta del video. Un `project.json` dañado ya no se pisa; guardado atómico; ventana con `sandbox: true`, enlaces filtrados y navegación fuera de la app bloqueada. `engineClient.ts` rechaza caídas, cuelgues y motor ausente con mensajes claros en español, distingue «no está» de «lo bloquea el antivirus» y cierra también ffmpeg al detener el motor (comprobado por Gregory con un render real el 2026-11-06). Regla de formato para archivos nuevos o modificados (`scripts/formatoNuevo.mjs`).
- **Fase 4, pasos 1 a 7 (D-0042 a D-0046):** armazón de los bocetos con la marca desde `brand.json`; carpeta de trabajo en `Documentos/<NOMBRE_APP>`; ajustes atómicos con lista cerrada; lectura de videos en disco; cola nocturna con `cola.json` que retoma tras cortes y mantiene la PC despierta; etapas reales con el hueco honesto de la IA (`creadorNoDisponible`); pantallas Nuevo video, Cola y Videos listos; lectura del plan del video, vista de tomas y revisiones de calidad de las reglas 2, 3, 11 y 12. **Probado por Gregory con la app abierta:** P2 (2026-11-03), P1 (2026-11-04), el armazón (2026-11-05) y el render detenido (2026-11-06).
- **Interfaz aprobada (D-0033, D-0034, D-0037, D-0040, D-0041):** `docs/bocetos/2026-11-04-interfaz/boceto-c.html` y los bocetos de las demás pantallas. Plan en 12 pasos: `docs/planes/2026-11-04-interfaz-react.md`.
- **Mapa de la app (ANBU 2):** `docs/diagramas/mapa-de-la-app.html`.
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión; 15 aprobados en esta PC.
- **Fase 2:** en `main`, solo la normalización de audio y video y el VAD, con pruebas. Unida a `main` el 2026-11-13: la conexión con la IA (`apps/desktop/src/main/ai/`; diseño en `docs/planes/2026-11-13-conexion-ia.md`). Clasificación, guion y lectura del PDF, por hacer (E-0015); el texto del PDF se saca con herramientas y la IA solo interpreta (D-0052).
- **Plantillas oficiales:** P1 v1.5 (Japón v4; dos tomas provisionales: «hoteles top» y «guías») y P2 v1.5.
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-12-03 (Claude Code, Opus 5.5, con Gregory). **Tramo 6 del paso 9** (el puente del panel: `panel:abrir`, `panel:guardar`, `panel:probar`, `panel:miniaturas` y `window.api.panel`) construido y aprobado en dos vueltas; la 2.ª arregló M1 y M2 de ANBU 10 («Probar video» decía listo con el video viejo y escondía la causa del fallo). D-0076 (decisiones del 6 y pregunta para Gregory) y D-0077 (precisión de D-0074, de la conversación del 2026-12-02). Limpieza de atajos en copias de trabajo viejas (E-0069).
  Agentes: ANBU 4 ×2 (33 y 10 pruebas, vistas fallar); constructor de uso general ×2; ANBU 9: APROBADO (6 bajos, 5 notas); ANBU 10: DEVUELTO (2 medios), APROBADO 2.ª vuelta (3 bajos); Kakashi: APROBADO; ANBU 15: cierre. Diario: `docs/bitacora/sesiones/2026-12-03-tramo6.md`.
- 2026-12-02, tarde (Claude Code, Opus 5.5, con Gregory). **A-2 del 3b** cerrado en dos vueltas (E-0067); **D-0074** (tramos por grupos) y **D-0075** (lo de la voz se limpia y se avisa); **grupo 3b + 4L** construido y aprobado por los revisores, sin altos; lo que no abrió vuelta, entero en «Para el paso 10». Incidente de una prueba que escribió en `C:\video\work` (E-0068).
  Agentes: ANBU 4: 28 sabotajes del A-2 en rojo y pruebas del grupo; ANBU 5: DEVUELTO A-2 (A1), APROBADO A-2 2.ª, APROBADO grupo; ANBU 9: APROBADO A-2 (dos vueltas), APROBADO grupo; ANBU 10: APROBADO grupo; 2 constructores de uso general (motor y app); ANBU 15: cierre; Kakashi: pendiente. Diario: `docs/bitacora/sesiones/2026-12-02-grupo3b4l.md`.
- 2026-11-30, **tramo 5 del paso 9 unido a `main`**: la ventana ve el video, las miniaturas y la letra por `reels-media://`; ANBU 9, ANBU 10 (2.ª vuelta) y Kakashi APROBADO; 8 de 18 tramos; 1655 de 1655 pruebas de la app (E-0066, D-0072).
- 2026-11-30 (Claude Code, Opus 5.5, con Gregory). **P4 oficial** (D-0070) y **tramo 3** (ANBU 5, 9 y 10), unidos a `main`. 673 de 673 pruebas del motor y 1343 de 1343 de la app.
  Agentes: ANBU 5: APROBADO tramo 3; ANBU 10: APROBADO tramo 3; ANBU 4: `guardarPlan7` con la lista cerrada de la P4; ANBU 9: APROBADO tramo 3; Kakashi: DEVUELTO 1.ª vuelta, APROBADO 2.ª. Diario: `docs/bitacora/sesiones/2026-11-30-p4-tramo3.md`.
- 2026-11-27 (Claude Code, Opus 5.5, con Gregory). Fase 4, paso 9: **tramo 2b unido a `main`** (`92b2861`, 1343 de 1343 pruebas); **tramo 3** (motor) con pruebas y código en `trabajo/2026-11-27-tramo3`, falta revisión de ANBU 5 y ANBU 10; **tramo 5** con pruebas en `trabajo/2026-11-27-tramo5`, falta el código. Diario: `docs/bitacora/sesiones/2026-11-27-sesion.md`.
- 2026-11-25 09:58 a 13:30 (Claude Code, Opus 5.5, con Gregory). Carril B: **plantilla 4 Black Friday** y sus 3 videos (D-0068); skill «logo-design» instalada y fijada (D-0069); errores E-0060 a E-0063.
  Agentes: ninguno. Diario: `docs/bitacora/sesiones/2026-11-25-0958.md`.
- 2026-11-24 14:20 a 2026-11-25 (Claude Code, Opus 5.5; Gregory fuera, D-0067). Paso 9, tramo 2a unido (`6a589cd`) y tramo 2b empezado.
  Agentes: ANBU 4: pruebas del 2a en dos vueltas (30 y 21 en rojo) y pruebas del 2b a medias (cortado, E-0057); ANBU 9: DEVUELTO 2a
  (1 medio: marcas que tachan el precio), APROBADO en la 2.ª; ANBU 10: APROBADO 2a en las dos vueltas; Kakashi: APROBADO 2a tras
  cuatro arreglos de documentación. Errores E-0057 a E-0059. Diario: `docs/bitacora/sesiones/2026-11-24-1012.md` («Segunda parte»).
- 2026-11-24 10:12 (Claude Code, Opus 5.5). Paso 9: tramo 1c aprobado (prueba de 52 casos, sin cambios en la app) y tramo B aprobado por Gregory (D-0066). Agentes: ANBU 4: prueba del 1c, vista en rojo contra el código anterior al 1a y con 3 desacuerdos sembrados; ANBU 7: DEVUELTO el boceto (3 altos, 9 medios), APROBADO en la 2.ª vuelta; ANBU 9: APROBADO 1c (M-1 medio, al tramo 2a); ANBU 10: APROBADO 1c; Kakashi: APROBADO 1c, la rama tras poner al día la documentación. ANBU 9 y ANBU 10 se cortaron por el límite de 5 horas y se retomaron con SendMessage (E-0054, E-0055). Diario: `docs/bitacora/sesiones/2026-11-24-1012.md`.
- 2026-11-23 12:57 a 2026-11-24 (Claude Code, Opus 5.5). Paso 9, tramos 1a y 1b unidos a `main` (D-0065). Agentes:
  - ANBU 4: pruebas primero de los dos tramos (31 y 59 nuevas) y 28 sabotajes vistos en rojo;
  - ANBU 9: DEVUELTO 1a (1 medio, M-1: la asesora tapada un fotograma), APROBADO 1a; APROBADO 1b (dos vueltas);
  - ANBU 10: APROBADO 1a (2.ª vuelta); DEVUELTO 1b tres veces (M1 y M2: provisional y deshacer; G1: mover un corte; M3: deshacer tras cortar y cambiar), APROBADO 1b (4.ª vuelta);
  - Kakashi: decidió las dudas del 1b; APROBADO 1a; APROBADO 1b.
  Corte por el límite de 5 horas a mitad del 1b (E-0056). Diario: `docs/bitacora/sesiones/2026-11-23-1257.md`.
- 2026-11-23 09:23 (Claude Code, Opus 5.5). Agentes:
  - ANBU 9: DEVUELTO, cuarta vuelta (2 medios con criterio y 12 bajos); APROBADO, quinta vuelta (4 bajos);
  - ANBU 10: DEVUELTO, cuarta vuelta (1 medio con criterio, 1 medio sin criterio y 10 bajos); APROBADO, quinta vuelta (8 bajos);
  - ANBU 4 escribió las pruebas de la quinta vuelta (motor y app);
  - ANBU 5: APROBADO con avisos, motor de la quinta vuelta;
  - Kakashi: DEVUELTO solo por la documentación (código bien) y APROBADO para unir.

  Diario: `docs/bitacora/sesiones/2026-11-23-0923.md`.
  - D-0063: con segunda franja, cambiar las salidas se guarda y el panel avisa (paso 9).
  - D-0062: Gregory acepta el criterio de corte, deja cambiar las salidas con segunda franja y confirma que el largo cuenta los espacios.
  - Paso 8, quinta vuelta: con tomas sin video se guarda el resto; ninguna parte de voz en off se vacía; la regla 11 en `revisarMomentoPrecio`; salidas siempre cambiables; el motor revisa los textos del tour al empezar el render y el aviso concuerda.
  - Todo lo que no abre vuelta, copiado entero al diario y al plan del paso 8 (sección «Para el paso 9»).
  - Con el «sí» de Gregory, paso 8 unido a `main` (`bb69993`) y subido a GitHub. La rama `trabajo/2026-11-16-1146` sigue en GitHub (borrarla lo bloqueó el modo automático); ya está unida entera.
  - Paso 9: plan por tramos de ANBU 1 (`docs/planes/2026-11-23-paso9-panel.md`); Kakashi DEVUELTO (14 correcciones) y APROBADO en la 2.ª revisión. D-0063 (aviso de las salidas) y D-0064 (nueve respuestas de Gregory). E-0055 (otro corte por el límite de 5 horas; subido a «Lecciones activas»).
- 2026-11-20 12:30 a 15:30, cierre el 2026-11-23 (Claude Code, Opus 5.5). Agentes:
  - ANBU 4 escribió las pruebas de la tercera y la cuarta vuelta;
  - ANBU 9: DEVUELTO, tercera vuelta (1 alto, 4 medios y 5 bajos);
  - ANBU 10: DEVUELTO, tercera vuelta (2 medios y 4 bajos);
  - ANBU 5: APROBADO con avisos, barrera del motor (2 medios);
  - ANBU 9 y ANBU 10, cuarta vuelta: cortados por el límite de uso (E-0054).

  Diario: `docs/bitacora/sesiones/2026-11-20-1230.md`.
  - D-0060: Europa Soñada queda parada.
  - Paso 8, tercera y cuarta vuelta: el guardado solo acepta lo que el panel sabe cambiar y con sus mismas reglas. Cubre textos sin saltos ni invisibles, el momento del precio (`revisarMomentoPrecio`), las tomas de la asesora intactas, topes, licencias, cortes con destello, sello, fecha o precio, y errores en llano. Segunda barrera en el motor para los textos del tour.
  - D-0061 (a confirmar por Gregory): las salidas con segunda franja, el largo medido con los espacios, B1 aceptado y el riesgo E aceptado.
  - E-0053 (agentes rechazados la primera vez con el modo automático; subida a «Lecciones activas») y E-0054.
- 2026-11-18 14:05 a 2026-11-19 11:55 (Claude Code, Opus 5.5). Agentes: ANBU 4 escribió las pruebas de la segunda vuelta; ANBU 7 APROBADO con avisos; ANBU 9 DEVUELTO (3 medios); ANBU 10 DEVUELTO (4 medios); en la primera vuelta ANBU 9, 7 y 10 revisaron y ANBU 4 auditó las pruebas; Kakashi, pendiente. Diarios: `docs/bitacora/sesiones/2026-11-18-1405.md` y `2026-11-19-0900.md`.
  - Paso 8, partes 2 y 3: `cambios.ts` (cambiar, cortar y quitar tomas; datos del tour; precio; música) y `guardarPlan.ts` (solo en `work/edl.json`, sin enlaces, con copia de lo que hizo la app), en dos vueltas. Planes cambiados por la app que el motor valida.
  - D-0058 (4 reglas de Gregory para los cambios) y D-0059 (permisos abiertos, modo automático apagado, los destellos de Japón no se tocan sin pedido del cliente).
  - E-0050 (`leerEdl` reordenaba los campos), E-0051 (agentes bloqueados por Context Mode con el modo automático) y E-0052 (separadores de línea escritos tal cual), resueltos.
- 2026-11-13, 15:20–17:20 (Claude Code, Opus 5.5). Agentes: ninguno. Diario: `docs/bitacora/sesiones/2026-11-13-1520.md`.
  - **Turquía Icónica P2 v1** (`pruebas/turquia-iconica-p2-v1/`, 57 s): 28 tomas del cliente y 4 de Envato; Gregory: «bien, procede con el otro video».
  - Sello nuevo `turquia` (Miskan, licencia solo personal) en `template.json` y `fonts/`.
  - **Europa Soñada P2 v1, borrador** (`pruebas/europa-sonada-p2-v1/`, 50 s): sello `europa`; faltan Heidelberg, Titlis y Niza.
  - E-0047 y E-0048 resueltos; E-0049 abierto (franjas sin medir). D-0057.
- 2026-11-13, 11:20–12:09 y 12:50–13:45 (Claude Code, Opus 5.5; corte a las 12:09 porque el editor reinició el complemento, sin pérdida de trabajo). Agentes: ANBU 4 escribió las pruebas; revisión doble 3.ª ronda con revisores nuevos: B (Sonnet) APROBADO y A (Opus) APROBADO (relanzado tras el corte); Kakashi APROBADO (unir a `main`). Con el «sí» de Gregory, rama unida a `main`. Diario: `docs/bitacora/sesiones/2026-11-13-1120.md`.
  - E-0044 (aviso fijo al fallar el guardado de una clave, detalle saneado a la consola) y E-0045 (los avisos de las claves llegan a Ajustes sin nombre técnico delante), resueltos: 774 pruebas de la app.
  - Interfaz, paso 8 (1 de 3): historial de deshacer y rehacer (`src/shared/edl/historial.ts`, 8 pruebas; 782 en total). D-0056 (unir, textos para más tarde, seguir con el paso 8). E-0046 (corte del editor).
- 2026-11-13, 09:53–12:45 (Claude Code, Opus 5.5). Agentes: ANBU 9 APROBADO; ANBU 7 APROBADO (con avisos, arreglados); ANBU 10 DEVUELTO (1 medio) y APROBADO; Kakashi APROBADO (guardar en la rama); revisión doble: 1.ª ronda A DEVUELTO (1 medio) y B APROBADO; 2.ª ronda A APROBADO y B DEVUELTO (1 medio, E-0044); ANBU 4 escribió 116 pruebas en 4 vueltas.
  - Conexión con la IA, 2.ª a 4.ª vuelta, y sección «IA» de Ajustes (D-0053, D-0054): 710 pruebas de la app.
  - **Prueba real de Gregory: «Funciona. Respondió NVIDIA (modelo mistralai/mistral-large-4-1t-a52b) en 51,1 s.»**
  - D-0054 (tope de 90 s, texto de «falta la clave», «Guardada», NVIDIA no se guarda en la app instalada) y D-0055 (no unir hasta arreglar E-0044).
  - E-0040 a E-0043 resueltos; E-0044 abierto.
- 2026-11-13, 08:17–09:50 (Claude Code, Opus 5.5). Agentes: Kakashi DEVUELTO (6, diseño) y APROBADO (diseño, 2.ª vuelta); ANBU 9 APROBADO (con avisos); ANBU 9 en 2.ª revisión aparte APROBADO (con avisos); ANBU 7 APROBADO (con avisos); ANBU 10 DEVUELTO (1 alto, 3 medios, 6 bajos); ANBU 2 escribió el diseño y ANBU 4 las pruebas.
  - Subidos a GitHub los 9 commits del 10 de noviembre; borrada la rama ya unida del día 10.
  - D-0052: conexión con la IA con NVIDIA provisional solo en la app de pruebas, botón «Probar la conexión», herramientas antes que IA. Construida con 226 pruebas nuevas (594 en total).
  - D-0053: sección pequeña de IA en Ajustes para la prueba real; mensaje «falta la clave» sin «video en pausa»; antivirus más tarde.
  - E-0038: tercera vez que falta la pieza nativa de rollup (otra vez a las 14:20). E-0039: prueba colgada por un fallo propio, corregida por ANBU 4.
- 2026-11-10, 09:16–14:45 (Claude Code + cierre en Antigravity/Gemini). Agentes: ANBU 5 APROBADO (recetas y reserva del logo, 1.ª vuelta, con avisos) y APROBADO (reserva del logo, 2.ª vuelta, con avisos); Kakashi DEVUELTO (1 hallazgo, E-0037) y APROBADO (2.ª vuelta); ANBU 4 escribió las pruebas y sabotajes de recetas, reserva del logo y formato.
  - 1c: las recetas del carril B leen de la plantilla textos fijos, letras y colores (`test_recetas.py`, 8 pruebas).
  - 1d: área de reserva del logo medida (`unit_b_px = 137` en `brand.json`) y comprobada antes de renderizar (`test_reserva_logo.py`, 16 pruebas).
  - 1b (D-0051): regla de formato para lo nuevo (`scripts/formatoNuevo.mjs`), `.gitignore` actualizado para archivos de instalación del motor y prueba adaptada (E-0037). Unido a `main`.
- 2026-11-06, 12:08–13:20, y 2026-11-10, 09:00–09:10 (Claude Code; pausa por el límite de uso de la cuenta). Agentes: ANBU 9 APROBADO (claves); revisión doble de dos revisores nuevos, ambos APROBADO; ANBU 5 APROBADO y APROBADO; ANBU 10 DEVUELTO (5) y APROBADO; ANBU 7 DEVUELTO (2) y APROBADO; ANBU 9 DEVUELTO (3) y APROBADO (E-0035); Kakashi APROBADO (`be77fdb`) y APROBADO (rama entera, unión condicionada a que compile; ya compila); ANBU 4 escribió las pruebas de la 2.ª a la 4.ª vuelta.
  - E-0034: `npm run dev` vuelve a abrir la ventana desde la terminal de VS Code.
  - D-0049: lista cerrada de claves con tope de tamaño.
  - Prueba manual de Gregory: render detenido sin procesos vivos. Destapó E-0035 (video a medias en `out/`), arreglado en cuatro vueltas (D-0050).
  - E-0036: volvió a faltar la pieza nativa de rollup; `npm ci` y compila.

## Próximos pasos
0a. **Cierre de la tarde del 2026-12-03:** Monumentos de Europa v2 y Turquía Icónica v2 hechas (solo textos). Esperan el visto bueno de Gregory y del cliente; si piden más textos, se repite lo mismo (copiar `base.mp4` y `mezcla.wav` de la versión anterior y rehacer solo los gráficos). Diario: `docs/bitacora/sesiones/2026-12-03-1534.md`.
0. **Retomar (cierre del 2026-12-03):** comprobar que el tramo 6 quedó unido a `main` (si no, unirlo: Kakashi APROBADO). **Sigue el tramo 7** (estado, tiempo y avisos sin pantalla), con pruebas de ANBU 4 primero y los revisores del plan; trabajo dentro del grupo según D-0077. Al tramo 8 le toca además lo que salió del 6 (medidas de la plantilla, palabras de la transcripción y nombres de piezas), revisado también por ANBU 9 (D-0076); al 11, exigir que la pantalla muestre `aviso` y `anteriorALosCambios` de «Probar» (B-c). Al terminar la sesión, quitar los atajos de las copias de trabajo (E-0069). Diario: `docs/bitacora/sesiones/2026-12-03-tramo6.md`.
   - (Historia) **Cierre del 2026-12-02, tarde:** el **grupo 3b + 4L está unido a `main`** (ANBU 5, 9 y 10 APROBADO; Kakashi APROBADO: motor 1458 y app 1795 en verde, golden idénticas). El aviso provisional de los videos descargados queda quitado: el render ya no abre nada de fuera sin su lista de formatos. **Sigue el grupo del tramo 6** (puente del panel; D-0074), con pruebas de ANBU 4 primero. Pendientes del grupo en «Para el paso 10» del plan (el aviso de subtítulos limpiados va al grupo 8 + 9). Diario: `docs/bitacora/sesiones/2026-12-02-grupo3b4l.md`.
   - «P4 en la app» (D-0070): plan escrito (`docs/planes/2026-12-02-p4-en-la-app.md`, 13 tramos); espera las 6 respuestas de Gregory (abajo) y luego el diseño de ANBU 2.
   - Criterio de revisión: D-0073 y grupos de D-0074. Se trabaja con el modo automático encendido (D-0071).
1. (El tramo 2b ya está hecho y unido desde el 2026-11-27.)
2. **Tarea pequeña de textos** (Gregory la deja para más tarde, 2026-11-13): B1 y B2 de la revisión (nombres de archivo internos en dos avisos) y el mensaje fijo de la clave («no se pudo guardar la clave»). Lista en `docs/bitacora/sesiones/2026-11-13-1120.md`. La conexión con la IA ya está en `main` (2026-11-13).
3. **Formatos para Meta** (4:5, 1:1 y cortos) de Turquía y Europa Soñada, si Gregory los pide; y E-0049 (que el motor mida el ancho de las franjas).
4. **Pendientes bajos de la conexión** (lista en `docs/bitacora/sesiones/2026-11-13-0953.md`); el archivo de registro de la IA (B5) va antes de la etapa de clasificar.
5. **Fase 2, después de la conexión:** leer el PDF (texto con herramientas, la IA solo interpreta), clasificar clips (visión), guion; quitar los datos de Japón de `pipeline/` y de los `prompts/*.md`; probar con otro tour y la prueba final con Claude.
6. **Fase 1:** solo queda la P3, que espera los clips de Cristian.
7. **Subir Electron (33 → 45) y Vite (5 → 8)** antes del instalador (D-0048). Aviso de ANBU 9 sobre `salida.py` (rutas con el usuario de Windows).
8. **Después:** footage (fase 3).

## Bloqueos
- Para cerrar la fase 1 (P3): los clips de la asesora entrevistada que debe enviar Cristian.
- Para cerrar la fase 2: la clave de Anthropic del cliente (D-0036; las pruebas intermedias van con NVIDIA).
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- **Nueva (Kakashi, 2026-12-03, D-0076):** en los tramos de seguridad (puente, guardado), ¿un medio abre otra vuelta o solo un alto (D-0073)? En el tramo 6 se abrió con un medio.
- **Limpieza (E-0069):** el modo automático no dejó borrar las 4 copias de trabajo viejas del scratchpad (ya sin atajos) ni las ramas ya unidas `trabajo/2026-11-25-blackfriday`, `-11-27-2b`, `-11-27-tramo3`, `-11-27-tramo5` y `-12-02-3b`. Además: `trabajo/2026-11-24-1535` tiene 1 commit sin unir (no se toca sin Gregory) y la carpeta vacía `C:ideo`.
- **«P4 en la app», 6 preguntas (ANBU 1, 2026-12-02; recomendación entre paréntesis):** 1) cómo se arma un Black Friday en la app (llega preparado, como los P1 y P2; el formulario de ofertas sería un paso aparte); 2) si la asesora puede cambiar algo en el panel (solo verlo, por ahora); 3) dónde van las tomas de una campaña con varios países (carpeta propia de la campaña); 4) de dónde sale el golpe de la música (en el plan; si no, los segundos fijos de la plantilla); 5) títulos dibujados por la app con 1 o 2 píxeles de diferencia (medirlos y que Gregory los compare lado a lado); 6) destino sin título diseñado, como Perú (el nombre con la letra del bloque y aviso). Uni Neue: cubierta por D-0072 («olvida las licencias»).
- **Tramo 4L** (limpieza antes del 6): lo propuso Kakashi y se anotó con D-0073; Gregory no lo objetó al contárselo.
- **Black Friday, música:** pautar con Hugel o cambiarla por una de Artlist. **Gancho «sin visa»** del video 3: preguntar a Cristian si es cierto para todos los destinos y sus clientes.
- **Avisos y nombres del panel:** ¿avisar cuando la segunda franja oculta las salidas? (recomendado: sí) y los nombres «Las fechas de la primera franja» y «La fecha grande del sello».
- **Nombre de cada video en «Cambiar toma» (D-0066):** el nombre del archivo (recomendado por ahora; sin trabajo extra) o uno en palabras de la agencia («Mezquita Azul»), que hoy la app no guarda. Hace falta antes del tramo 10a.
- **Miskan (sello de Turquía):** licencia solo personal; comprar la comercial a Wildan Type antes de pautar, o elegir otra fuente (D-0057).
- **Turquía:** el kicker ya lo resolvió el cliente (D-0079: «VIAJE GRUPAL 2027»). Queda si se busca toma de Kusadasi y si el precio lleva «Desde».
- **Antivirus (E-0038):** revisar con Gregory el historial de amenazas de Seguridad de Windows a las 14:20 del 6 y del 11 de noviembre (dejado para más tarde, D-0053).
- **Al recrear un video:** ¿mover el anterior a `out/anterior/` en lugar de reemplazarlo? (Recomendado: sí; nota de ANBU 10).
- **Claves viejas:** ¿borrar algún día de `secrets.enc` las entradas que quedaron fuera de la lista cerrada?
- **mypy en el `.venv`:** instalarlo para que la revisión de tipos del motor se pueda comprobar (pasa antes por la regla de oro).
- Carpeta `.vscode/`: ¿fuera de GitHub para siempre?
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0049: el motor no mide el ancho de las franjas del header; un texto largo sale cortado sin aviso.
- E-0015 (fases 1 y 2): falta toda la IA real.
- La fase 2 de la app sigue fijada a Japón P1 en `src/main/pipeline/` y en los `src/main/ai/prompts/*.md`; se rehacen en la fase 2 (los `.ts` de `ai/` ya no tienen datos de Japón en la rama de hoy).
- La conexión con la IA: pendientes bajos anotados en `docs/bitacora/sesiones/2026-11-13-0953.md` y `docs/bitacora/sesiones/2026-11-13-1120.md`. **Antes de la etapa de clasificar debe existir el archivo de registro de la IA** (B5 de ANBU 10): hoy la causa técnica solo va a la consola y a un registro en memoria.
- E-0027: fallo suelto sin reproducir en `test_marca.py`.
- D-0048: Electron 33 y Vite 5 tienen 5 avisos de seguridad (3 altos). Son de desarrollo; no se entrega la app hasta subirlos.
- La pieza nativa de rollup ya desapareció tres veces (E-0030, E-0036 y E-0038; las dos últimas a las 14:20); lo probable es un análisis programado del antivirus. Se repone con `npm ci`; falta revisarlo con Gregory.
- Aviso de ANBU 9: `salida.py` relanza el error original de ffmpeg, que puede llevar rutas con el usuario de Windows (anterior a este cambio).
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- **Lo último (2026-12-03, rama `trabajo/2026-12-03-tramo6`, batería completa de Kakashi sobre el código final):** ruff limpio, motor 1458 en verde, app 1838 en verde (`puentePanel` 43/43), typecheck y build bien. ANBU 15 no las volvió a correr.
- **(Historia) 2026-12-02, tarde, rama `trabajo/2026-12-02-3b`:** motor 1458 en verde con las golden idénticas; app 1795 en verde (según los informes de la sesión; ANBU 15 no las volvió a correr). `limpieza4L.test.ts` se corre con `node --test`, no con vitest. Las cifras de abajo son anteriores.
- `pytest engine/tests`: 261 en verde (2026-11-24, `main` tras unir el tramo 1b), con las golden de P1 y P2, `test_planes_de_la_app.py`, `test_recetas.py` (8), `test_reserva_logo.py` (16) y `test_textos_tour_motor.py` (79, la barrera de los textos del tour, también al empezar el render).
- `node --test` (`apps/desktop`): 1266 en verde, 0 saltadas (2026-11-24, rama `trabajo/2026-11-24-1420` con el tramo 2a); 1202 en verde, 0 saltadas (2026-11-24, rama `trabajo/2026-11-24-1012` con la prueba del tramo 1c; 1150 en `main` tras el 1b). Cada prueba nueva de los tramos 1a y 1b se vio fallar antes del arreglo, y cada arreglo con su sabotaje.
- `ruff check engine`, `npm run typecheck` y `npm --workspace apps/desktop run format`: sin errores. `npm run build`: código 0 (2026-11-24).
- **Hecha (2026-11-13):** la prueba real de la conexión con NVIDIA, por Gregory en Ajustes: bien, 51,1 s.
- **No comprobado:** mypy, porque no está instalado en el `.venv`.
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan pero no comprueban la IA (E-0015).

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle: `docs/PLAN_IMPLEMENTACION.md`; planes de tarea: `docs/planes/`)
- Interfaz aprobada: `docs/bocetos/2026-11-04-interfaz/boceto-c.html` · referencia: `docs/referencias/interfaz/` · mapa: `docs/diagramas/mapa-de-la-app.html`
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md` y `templates/_marca/bvt/brand.json`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
- **Lección de seguridad del método (2026-12-03, E-0069):** las copias de trabajo (`git worktree`) con atajos (junctions) a carpetas reales (videos, `node_modules`) son peligrosas al borrarlas: una orden que sigue el atajo borra lo real. Al terminar cada sesión, quitar primero los atajos y después la copia. Conviene sumarlo a `/cerrar-sesion`.
- **Para el método (2026-12-03, D-0077):** lo que Gregory decide de palabra sobre cómo se trabaja (quién corre qué pruebas, qué va a la vez) no quedó apuntado el 2026-12-02 y hubo que sacarlo de la conversación grabada. Apuntarlo en `DECISIONES.md` en la misma sesión.
- **Para el método (2026-12-03, D-0076):** el criterio «solo un alto abre vuelta» (D-0073) choca con los tramos de seguridad: en el 6, dos medios que vería la asesora (un «listo» falso y un error escondido) se arreglaron en una 2.ª vuelta corta con un solo revisor. Pendiente de Gregory si eso pasa a regla.
- **Propuesta de método (2026-12-02, lección del A1 de ANBU 5, E-0067):** medir las listas cerradas contra lo que la app deja elegir (filtros de archivos, extensiones aceptadas), no solo contra los archivos que hay en el repositorio. La lista de audio del A-2 pasó las pruebas con los archivos del repo y aun así dejaba fuera `aac`, `flac`, `matroska` y `webm`.
- **Propuesta de método (2026-12-02, D-0074):** agrupar tramos de bajo riesgo para revisarlos en una sola ronda (revisores, Kakashi y un merge por grupo), manteniendo dentro de cada grupo las pruebas vistas fallar y un commit por tema. En el grupo 3b + 4L, tres revisores aprobaron en una ronda sin altos. Encaja con D-0073 (solo un alto abre vuelta).
- **Para el método (2026-12-02, E-0068):** una prueba escribió en una carpeta fija del disco (`C:\video\work`). Toda prueba que escribe usa su propia carpeta temporal, y la revisión mira que no quede nada fuera.
- **Aviso para Gojo (2026-12-02, ANBU 9 A-1 y A-2 del tramo 4, altos):** un `.mp4` (o `.jpg`) que por dentro es una lista DASH hace que ffprobe y ffmpeg abran archivos de fuera de su carpeta o conecten con otro equipo por una ruta de red de Windows (posible entrega de la huella de la contraseña por SMB). La lista de protocolos sola no lo para: hace falta `-format_whitelist` por tipo (video `mov,matroska,webm`; foto `jpeg_pipe,png_pipe,webp_pipe`; `image2` no sirve) **antes de `-i`**. Revisar cualquier otro proyecto de ALOIO que abra con ffmpeg videos que no hizo él.
- **Uso real de D-0073 (2026-12-02):** la 2.ª vuelta del tramo 4 la revisaron solo ANBU 5 y ANBU 9 (los del riesgo) y cerró en una ronda; los bajos fueron a una lista de limpieza con destino (tramo 4L) en vez de abrir vuelta.
- **Uso real de agentes (2026-11-30, tramo 5):** probar en un Electron de verdad con el motor real encontró lo que 1514 pruebas en verde no veían: el video en pausa quedaba abierto y el motor no podía reemplazarlo (E-0066). La revisión de Kakashi repitió los sabotajes sobre el código final y no solo sobre el prototipo de ANBU 4.
- **Para el método (2026-11-30):** los revisores comparten la carpeta temporal y uno borró dos carpetas sin mirar de quién eran; cada revisor debe crear la suya con nombre único y borrar solo esa.
- **Lección (2026-11-30, P4):** al oficializar una plantilla del carril B, revisar las licencias y las letras sin uso antes de subirlas (las encontró Kakashi).
- **Uso real del criterio de corte (2026-11-23, D-0062):** con el criterio aceptado por Gregory, la quinta vuelta del paso 8 cerró en una sola ronda: de unos 35 hallazgos de ANBU 9 y ANBU 10, solo 4 abrieron vuelta y el resto se copió entero al plan del paso siguiente. Kakashi lo exige además desde el plan (ANBU 1 lo pone al principio y marca qué tramos pueden abrir vuelta). Proponerlo como regla del método para toda revisión por vueltas.
- **Lección para el método (2026-11-23):** cuatro hallazgos de ANBU 10 del 18 de noviembre se habían resumido y no copiado (como E-0040); Kakashi los recuperó de la conversación grabada (`~/.claude/projects/.../*.jsonl`). Confirma la regla de copiar enteras las listas de hallazgos, y que la conversación grabada sirve de respaldo.
- **Lección para el método (2026-11-20, paso 8):** el guardado se diseñó primero como «comparar con el disco» y las reglas del panel se le fueron añadiendo vuelta a vuelta: cuatro vueltas, y en cada una ANBU 9 y ANBU 10 encontraron otra regla que faltaba (el precio, la cara de la asesora, un salto de línea que metía un subtítulo inventado). Toda puerta que recibe datos de la ventana se diseña desde el principio como «lista cerrada, con las mismas reglas que la pantalla».
- **Para el método (2026-11-20):** Gregory preguntó «¿por qué tantas vueltas?». Proponer desde el principio un criterio de corte para las revisiones: qué gravedad abre otra vuelta y qué se anota para el paso siguiente.
- **Lección para el método (2026-11-13, E-0048):** una toma «aprobada» en un video anterior no se reutiliza por su ficha o sus etiquetas; se mira su fotograma. La de «Cannes» de Monumentos v5 era solo mar y sol.
- **Uso real de agentes (2026-11-13, tarde):** la revisión doble de `santa-method` (dos ANBU 9 nuevos, uno Opus y otro Sonnet, sin verse) encontró en dos rondas dos fallos que cinco revisiones anteriores dejaron pasar o rebajaron: la pausa del botón que se saltaba tras errores del servicio y una ruta con el usuario de Windows en un aviso (E-0044). En las dos rondas devolvió el modelo que no había devuelto en la otra: vale la pena en todo lo que toca claves.
- **Lección para el método (2026-11-13, E-0040):** un diario que resume «5–10 bajos» pierde los hallazgos; los agentes no guardan memoria entre corridas. Toda lista de hallazgos que no se arregla en la sesión se copia entera al diario.
- **Lección para el método (2026-11-13, E-0042):** antes de prometer un porcentaje de avance, leer las condiciones de la tarea en el plan (la de la IA no cuenta hasta probar con Claude).
- **Lección para el método (2026-11-13):** una prueba escrita antes del código puede estar mal (E-0039, como E-0033): si se cuelga o pasa antes del arreglo, se devuelve a ANBU 4 en vez de tocar la prueba en la sesión principal. Toda prueba con promesas manejadas a mano lleva su propio límite de tiempo.
- **Uso real de agentes (2026-11-13):** el diseño de ANBU 2 con un ensayo real contra el servicio (cuatro llamadas pequeñas) evitó tiempos límite irreales: los modelos de texto de NVIDIA tardan de 56 a 92 s y «razonan» antes de contestar. Kakashi devolvió el diseño en papel antes de escribir código, y eso ahorró una vuelta. En la revisión, ANBU 10 encontró lo que los otros tres no vieron (la causa técnica no se registra en ningún sitio).
- **Para el método (2026-11-13):** el cierre del 10 de noviembre en Antigravity/Gemini no subió los commits a GitHub (9 pendientes); conviene que `/cerrar-sesion` compruebe al final que no queda nada sin subir.
- **Lección para el método (2026-11-10):** al tocar cualquier archivo de `apps/desktop/` (también `package.json` o configuración), correr `npm test` de la app antes de pedir la revisión de Kakashi, no solo las pruebas del motor (E-0037).
- **Lección para el método (2026-11-06):** la prueba manual de Gregory con la app abierta destapó un fallo que ninguna prueba automática veía: al detener un render, quedaba en `out/` un video a medias con nombre de terminado (E-0035). Las pruebas miraban los procesos, no lo que la asesora vería en la carpeta. Toda fase con algo que toca al usuario debe cerrar con una prueba manual de ese tipo.
- **Lección de seguridad (2026-11-10, ANBU 9):** un dato leído de un archivo que puede venir de fuera (como `project.json`) nunca se usa como ruta para tocar el disco. En Windows, una ruta de red (`\\otra-maquina\...`) hace que el equipo entregue la huella de la contraseña sin que nadie haga clic (como CVE-2023-23397). Solo se toma el nombre y se busca dentro de la carpeta propia (D-0050).
- **Uso real de agentes (2026-11-06):** la revisión doble que pidió Kakashi (dos revisores nuevos, con modelos distintos, sin verse) sirvió: cada uno trajo 4 notas menores distintas sobre la lista de claves. Vale la pena en cambios de seguridad pequeños.
- **Lección para el método (2026-11-10):** hasta la 1.ª vuelta de E-0035, las pruebas las escribió la sesión principal, cuando le tocaban a ANBU 4. Desde la 2.ª vuelta las escribe ANBU 4. Al repartir el trabajo, las pruebas se piden a ANBU 4 desde el principio.
- **Lección para el método (2026-11-10):** la pieza nativa de rollup desapareció de `node_modules` dos veces sin que nadie la tocara (E-0030 y E-0036); compilar siempre antes de unir una rama, y en un informe mirar el código de salida del programa, no el del filtro que corta la salida.
- **D-0031 (método):** los agentes del cerebro se instalan solos en `~/.claude/agents/`; falta llevarlo al kit del método y a `/iniciar-sesion`.
- **Lecciones anteriores (se mantienen):**
  - 2026-11-04: `/iniciar-sesion` debe traer el cerebro de GitHub **antes** de mirar el estado de los agentes; en la mañana casi se propuso construir agentes que ya existían (E-0022).
  - 2026-11-04, tarde: cuando Gregory alterna Claude y Gemini en la misma sesión, la otra herramienta puede dar la sesión por «cerrada» y escribir decisiones que luego cambian. Al retomar, revisar `git status` y lo que cambió en la bitácora antes de seguir.
  - 2026-11-05: en los pasos 3 y 4, ANBU 9 y Kakashi encontraron fallos de guardado y de reanudación de la cola que las pruebas no cubrían; todos se corrigieron con pruebas antes de aprobar.
  - 2026-11-06: si una prueba pasa antes de hacer el arreglo, la sospechosa es la prueba (E-0033: el motor falso era Node y el real es Python).
  - 2026-11-06: en el paso 7 y en la fase 1, ANBU 10 y ANBU 9 encontraron revisiones que daban «bien» sin comprobar, un arreglo que podía dejar la app sin ventana y un `taskkill` buscado por nombre (E-0032 y E-0033).
- Historia: `docs/bitacora/historia.md`
