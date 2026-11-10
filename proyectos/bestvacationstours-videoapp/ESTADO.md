# Estado del proyecto

_Última actualización: 2026-11-10 09:10 · por: cierre de sesión de Claude Code (ANBU 15)_

- **Proyecto:** Reels Studio · app que convierte el material de agencias de viajes en reels para pautar en Meta. Primero para Cristian, de Best Vacations Tours (BVT); después se estandariza para venderla a otras agencias. Windows y Mac (D-0036).
- **Repositorio:** github.com/gregorymorillo15-cloud/BestVacationsTours-VideoApp
- **Tipo:** cliente
- **Fase del ciclo ALOIO (0 a 8):** 6 · construcción con pruebas.
- **Avance ponderado del plan (2026-11-06):** unos 37 %. Fase 0: 5/5; fase 1: 19/20; fase 2: 2,5/25; fase 3: 0/15; fase 4: 10/20; fase 5: 0,4/7; fase 6: 0,8/8.
- **Fase del plan (`docs/PLAN.md`):**
  - Carril B (videos de prueba): P1 v1.5 (Japón v4) y P2 v1.5 oficiales. Falta la P3 (B5).
  - Carril A (la app): fase 0 terminada.
    - **Fase 1 (motor de render): ~95 %, sin cerrar.** Hechos:
      - P1 y P2 iguales a las aprobadas (test golden);
      - marca desde `brand.json` (D-0032);
      - botón de render probado por Gregory con P1 y P2;
      - fallos que no avisan arreglados (E-0033);
      - **prueba de Gregory con un render real detenido a mitad: 0 procesos vivos (2026-11-06)**;
      - **el video a medias ya no queda en `out/` con nombre de terminado (E-0035, aprobado el 2026-11-10)**.

      Faltan:
      - b) `npm run format` (espera la decisión de Gregory);
      - c) los textos fijos de las recetas (B3 de ANBU 5);
      - d) el área de reserva del logo (D3);
      - la P3, que espera los clips de Cristian.
    - **Fase 2 (IA): reabierta** (E-0015). Es lo que más pesa de todo el plan.
    - **Fase 4 (interfaz): en construcción** (D-0037, D-0040, D-0041; plan en 12 pasos en `docs/planes/2026-11-04-interfaz-react.md`). Pasos 1 a 7 completados y unidos a `main`.
- **Semáforo:** amarillo.
  - Bien: la fase 1 está casi cerrada, la prueba manual de Gregory pasó y el fallo que destapó quedó arreglado y aprobado por cuatro revisores. Motor 156 y app 367 pruebas en verde; la app compila y abre.
  - Falta: la IA (fase 2) sigue por rehacer (E-0015), y Electron y Vite tienen avisos de seguridad que hay que subir antes de entregar la app (D-0048).
- **Esperando del cliente:** clips de una asesora entrevistada para la P3 (Cristian está de viaje; se pedirán a su vuelta; el mensaje ya está preparado).
- **Próximo cobro (solo clientes):** no aplica

## Qué funciona hoy
- **Fase 0 (base):** monorepo, app Electron con marca BVT, motor Python por JSON-lines y CI (motor, tipos y pruebas de la app). Compila sin errores. **Desde el 2026-11-06, `npm run dev` abre la ventana también desde la terminal de VS Code** (E-0034: lanzador `apps/desktop/scripts/sinRunAsNode.mjs`; ya no se usa `cross-env`).
- **Claves (D-0049, 2026-11-06):** la app solo guarda claves de una lista cerrada (Anthropic, NVIDIA, Pexels y Pixabay), cada una con un tope de tamaño; cualquier otra se rechaza con un aviso en español.
- **Fase 1, P1:** el motor renderiza la P1 desde `edl.json` + `template.json`, sin datos del cliente en el código. El test golden la compara con `referencia/plantilla-1-v4/` (fotogramas, subtítulos idénticos, LUFS por pieza ±0,5, cortes ±1, logo igual al aprobado). Se comprobó que la prueba falla si algo se estropea.
- **Fase 1, P2 (D-0030):** Japón v6 sale idéntico al aprobado (`referencia/plantilla-2-v1.5/japon/`). El motor elige la plantilla según el plan. Las golden comparan además el audio restado del aprobado y las fuentes (E-0017).
- **Fase 1, marca (D-0032):** colores, fuentes, textos y logo de BVT salen de `brand.json`; las plantillas los piden con «marca:<token>».
- **Video terminado solo cuando está completo (E-0035, D-0050, 2026-11-10):**
  - el motor escribe primero `work/<nombre>.creandose.mp4` y solo lo pasa a `out/` si terminó bien; al detener a mitad, en `out/` no queda nada a medias;
  - si el video anterior está abierto en un reproductor, reintenta y avisa en llano;
  - la pantalla «Videos listos» solo da un video por listo si el archivo está de verdad en `out/`; si no, dice «Falta el video»;
  - de la ruta guardada en `project.json` solo se usa el nombre del archivo, y `out/` no puede ser un enlace.
- **App (E-0018, E-0023, E-0025, E-0033):** el botón de render pide la carpeta del video. Un `project.json` dañado ya no se pisa; guardado atómico; ventana con `sandbox: true`, enlaces filtrados y navegación fuera de la app bloqueada. `engineClient.ts` rechaza caídas, cuelgues y motor ausente con mensajes claros en español, distingue «no está» de «lo bloquea el antivirus» y cierra también ffmpeg al detener el motor (comprobado por Gregory con un render real el 2026-11-06).
- **Fase 4, pasos 1 a 7 (D-0042 a D-0046):** armazón de los bocetos con la marca desde `brand.json`; carpeta de trabajo en `Documentos/<NOMBRE_APP>`; ajustes atómicos con lista cerrada; lectura de videos en disco; cola nocturna con `cola.json` que retoma tras cortes y mantiene la PC despierta; etapas reales con el hueco honesto de la IA (`creadorNoDisponible`); pantallas Nuevo video, Cola y Videos listos; lectura del plan del video, vista de tomas y revisiones de calidad de las reglas 2, 3, 11 y 12. **Probado por Gregory con la app abierta:** P2 (2026-11-03), P1 (2026-11-04), el armazón (2026-11-05) y el render detenido (2026-11-06).
- **Interfaz aprobada (D-0033, D-0034, D-0037, D-0040, D-0041):** `docs/bocetos/2026-11-04-interfaz/boceto-c.html` y los bocetos de las demás pantallas. Plan en 12 pasos: `docs/planes/2026-11-04-interfaz-react.md`.
- **Mapa de la app (ANBU 2):** `docs/diagramas/mapa-de-la-app.html`.
- **Agentes de ALOIO (D-0031):** se instalan solos desde el cerebro al abrir cualquier sesión; 15 aprobados en esta PC.
- **Fase 2:** solo la normalización de audio y video y el VAD, con pruebas. Clasificación, guion, lectura del PDF y `AIEngine` por rehacer (E-0015).
- **Plantillas oficiales:** P1 v1.5 (Japón v4; dos tomas provisionales: «hoteles top» y «guías») y P2 v1.5.
- **Herramientas manuales** en `tools/` (carril B), incluidas `tools/recetas/p1_render.py` y `p2_render.py`.
- **IA para pruebas:** clave de NVIDIA en `~/.aloio/nvidia.key`, solo para pruebas (D-0027).

## Qué se hizo desde la última revisión
- 2026-11-06, 12:08–13:20, y 2026-11-10, 09:00–09:10 (Claude Code; pausa por el límite de uso de la cuenta). Agentes: ANBU 9 APROBADO (claves); revisión doble de dos revisores nuevos, ambos APROBADO; ANBU 5 APROBADO y APROBADO; ANBU 10 DEVUELTO (5) y APROBADO; ANBU 7 DEVUELTO (2) y APROBADO; ANBU 9 DEVUELTO (3) y APROBADO (E-0035); Kakashi APROBADO (`be77fdb`) y APROBADO (rama entera, unión condicionada a que compile; ya compila); ANBU 4 escribió las pruebas de la 2.ª a la 4.ª vuelta.
  - E-0034: `npm run dev` vuelve a abrir la ventana desde la terminal de VS Code.
  - D-0049: lista cerrada de claves con tope de tamaño.
  - Prueba manual de Gregory: render detenido sin procesos vivos. Destapó E-0035 (video a medias en `out/`), arreglado en cuatro vueltas (D-0050).
  - E-0036: volvió a faltar la pieza nativa de rollup; `npm ci` y compila.
  - A Gregory: avance ponderado (~37 %), qué falta para la fase 1 y qué agentes construyen y cuáles revisan.
- 2026-11-06, 10:29–11:58 (Claude Code). Agentes: ANBU 7, 9 y 10 y Kakashi (paso 7 y fase 1; detalle en su diario).
  - Paso 7 revisado, arreglado (E-0032, D-0046) y unido a `main`.
  - Método ALOIO v5 aplicado (D-0047). E-0030 resuelto (D-0048).
  - Fase 1: fallos que no avisan arreglados en tres vueltas (E-0033); unido a `main`.

## Próximos pasos
1. **Cerrar la fase 1 (motor de render):**
   - **b)** `npm run format`: según lo que decida Gregory, reformatear los 66 archivos de la app de una vez o solo escribir la regla (`.prettierrc`, `.gitattributes` con un único salto de línea y `.prettierignore` con `out/` y `node_modules/`);
   - **c)** las recetas de `tools/recetas/` leen de la plantilla los textos fijos y las letras de respaldo (B3 de ANBU 5);
   - **d)** el área de reserva del logo (unidad B del brandbook): medirla, guardarla en `brand.json` y que el motor la compruebe (D3).

   Con cada uno: pruebas primero (las escribe ANBU 4), sabotaje, revisión de ANBU 5, 7, 9 o 10 según el caso y el «sí» de Kakashi. La P3 espera los clips de Cristian.
2. **Aviso de ANBU 9:** que `salida.py` no relance el error original de ffmpeg con rutas que llevan el usuario de Windows (tarea aparte; puede ir a Maki).
3. **Subir Electron (33 → 45) y Vite (5 → 8)** antes del instalador (D-0048), con revisión de fallos y pruebas.
4. **Después de la fase 1:** footage (fase 3) e interfaz (pasos 8 a 12), según lo dijo Gregory el 2026-11-06. Lo pendiente para los pasos 8 y 9 está en D-0046.
5. **Fase 2 (IA):**
   - adaptador de NVIDIA en `AIEngine`;
   - clasificación, guion y lectura del PDF por la IA;
   - quitar del código los datos de Japón;
   - probar con otro tour y hacer la prueba final con Claude.

## Bloqueos
- Para cerrar la fase 2: la clave de Anthropic del cliente (D-0036; las pruebas intermedias van con NVIDIA).
- Para **pautar** faltan: música con licencia, la licencia de las fuentes y confirmar el origen de dos clips de Disney (ver `ERRORES.md`).

## Decisiones pendientes de Gregory
- **Formato (1b):** ¿reformatear de una vez los 66 archivos de la app o solo escribir la regla para lo nuevo?
- **Al recrear un video:** ¿mover el anterior a `out/anterior/` en lugar de reemplazarlo? (Recomendado: sí; nota de ANBU 10).
- **Git:** ¿ignorar `engine/reels_engine.egg-info/` y `engine/uv.lock`? (Recomendado: sí).
- **Claves viejas:** ¿borrar algún día de `secrets.enc` las entradas que quedaron fuera de la lista cerrada?
- **mypy en el `.venv`:** instalarlo para que la revisión de tipos del motor se pueda comprobar (pasa antes por la regla de oro).
- Carpeta `.vscode/`: ¿fuera de GitHub para siempre?
- Ciudades de salida de Círculo Imperial (la ficha solo dice «Salida América»).
- Waltograph (Disney): licencia comercial o volver a Parisienne antes de pautar.
- ¿La P1 mantiene Mistical Spring (demo) o pasa a una fuente de marca?
- Sitio web vigente: bestvacationstours.com o bestvacationstoursrd.com (lo decide el cliente).
- Clave de Pexels; cerrar la sesión de Envato y borrar `ENVATO_COOKIE` de `.env`.

## Riesgos y errores abiertos
- E-0015 (fases 1 y 2): falta toda la IA real.
- La fase 2 de la app sigue fijada a Japón P1 en `src/main/pipeline/` y `src/main/ai/`; se rehacen en la fase 2.
- E-0027: fallo suelto sin reproducir en `test_marca.py`.
- D-0048: Electron 33 y Vite 5 tienen 5 avisos de seguridad (3 altos). Son de desarrollo; no se entrega la app hasta subirlos.
- La pieza nativa de rollup ya desapareció dos veces (E-0030 y E-0036); lo probable es el antivirus. Si pasa una tercera, revisarlo con Gregory.
- Aviso de ANBU 9: `salida.py` relanza el error original de ffmpeg, que puede llevar rutas con el usuario de Windows (anterior a este cambio).
- E-0001 a E-0005 de `ERRORES.md`.

## Pruebas
- `pytest engine/tests`: 156 en verde (2026-11-10), con las golden de P1 y P2.
- `node --test` (`apps/desktop`): 367 en verde, 0 saltadas (2026-11-10).
- `ruff check engine` y `npm run typecheck`: sin errores. `npm run build`: código 0 y la app abre (2026-11-10, tras E-0036).
- **No comprobado:** mypy, porque no está instalado en el `.venv`.
- **Ojo:** las 2 pruebas de la fase 2 (`test_phase2_golden.py`) pasan pero no comprueban la IA (E-0015).
- `npm run format`: sigue fallando (pendiente 1b).

## Dónde está todo
- Plan: `docs/PLAN.md` (detalle: `docs/PLAN_IMPLEMENTACION.md`; planes de tarea: `docs/planes/`)
- Interfaz aprobada: `docs/bocetos/2026-11-04-interfaz/boceto-c.html` · referencia: `docs/referencias/interfaz/` · mapa: `docs/diagramas/mapa-de-la-app.html`
- Especificación: `docs/APP_SPEC.md` · Plantillas: `docs/PLANTILLAS.md` y `templates/` · Marca: `docs/BRANDBOOK.md` y `templates/_marca/bvt/brand.json`
- Referencias del test golden: `referencia/plantilla-1-v4/` y `referencia/plantilla-2-v1.5/japon/`

## Para el cerebro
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
