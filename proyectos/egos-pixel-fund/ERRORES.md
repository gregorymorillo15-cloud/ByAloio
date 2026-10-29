# Bitácora de errores (desarrollo)

> Hasta el 2026-10-28, «Ego» en este archivo significa Gregory (el dueño y operador). Desde esa fecha, «Ego» es solo el agente central de ALOIO (D-0035 del cerebro; D-0063 aquí).

Formato y reglas: `docs/10-entorno-de-desarrollo.md` §6.

## Lecciones activas
_Causas que se han repetido 2 o más veces. Leer al iniciar cada sesión._

- **Piezas gráficas colocadas a ojo** (E-0012; antes, el monitor mal orientado de la prueba del 2026-10-22): con un paquete de dibujos, usar primero las composiciones del autor (sus `.psd`) y copiar posiciones y orden de capas; nunca deducir la orientación de una pieza mirándola.
- **Código con comillas invertidas pasado por la consola** (E-0020, tres veces el 2026-10-23; E-0030 en la bitácora): Git Bash ejecuta lo que va entre `` ` `` aunque esté dentro de un `node -e "..."`, y las plantillas de TypeScript salen vacías. Para código con plantillas o `${...}`, usar Write/Edit, nunca un script dentro de la orden.
- **Procesos de prueba que siguen vivos** (E-0018, E-0026, E-0028, E-0032, E-0033; TaskStop no mata el `node` de `npx`): túneles, servidores Vite o Chrome de una sesión siguen abiertos y bloquean puertos, archivos de `node_modules` o carpetas de perfil. Al terminar una vista previa, pararlos en la misma sesión; antes de `check.sh`, comprobar que no queda ningún Vite de este repo (`Get-CimInstance Win32_Process`); cada tanda de capturas, con perfil y puerto propios.
- **Objetos largos y orden de dibujo** (E-0021): una pieza larga en diagonal (muro, cristal) ordenada por su punto más bajo tapa a quien pasa por delante. Exportar esas piezas en tramos de ≤ 1 m.

- **Capturas del panel con Chrome** (E-0025, E-0028, E-0051): Chrome sin ventana falla si lo abre Node, si reutiliza un perfil o si se le pide `--screenshot` sobre el 3D, que no para de dibujar. Lanzarlo desde Bash en segundo plano con perfil y puerto propios, pedir la foto por el protocolo de depuración y cerrarlo (y la web local) al acabar.

## Errores abiertos

- **E-0034**: 3 de las 4 órdenes del primer ciclo del laboratorio caducaron (TIP, VNQ y 1 de TLT). Mirar el ciclo de mañana.
- **E-0032**: motor local olvidado en el puerto 8000 desde el 2026-10-22. El 2026-10-26 Ego decidió dejarlo abierto; no tocarlo sin que lo pida.

## Historial

<!-- Añadir entradas nuevas arriba. Siguiente id: E-0053 -->

### E-0052 · 2026-10-28 · resuelto
- **Síntoma**: la copia de GSD antes de quitarlo falló: `tar (child): Cannot connect to C: resolve failed`.
- **Contexto**: Git Bash, `tar -czf "C:/…/gsd-respaldo.tgz"`.
- **Causa raíz**: `tar` lee `C:` como «otro ordenador:carpeta» (copia remota). No se borró nada porque la orden se cortó en ese punto (`&&`).
- **Solución**: `tar --force-local`. Copia de 817 archivos guardada en `Documents/GREGORY/respaldos/` de la PC.
- **Prevención**: en Windows, `tar --force-local` con rutas que empiezan por `C:`; borrar solo después de que la copia termine bien.
- **Intentos fallidos**: ninguno.

### E-0051 · 2026-10-28 · resuelto
- **Síntoma**: `chrome --headless=new --screenshot --virtual-time-budget=…` del panel no terminaba (más de 2 minutos colgado).
- **Contexto**: comprobar los seis personajes nuevos en el edificio 3D (D-0068).
- **Causa raíz**: el edificio dibuja sin parar (`requestAnimationFrame`) y Chrome nunca da la página por quieta, así que la captura directa no llega.
- **Solución**: Chrome sin ventana lanzado desde Bash con `--remote-debugging-port` y un guion de Node que pide la foto por el protocolo de depuración (`Page.captureScreenshot`, con `clip` y escala para ampliar zonas). Todo cerrado al terminar.
- **Prevención**: lección activa «Capturas del panel con Chrome».
- **Intentos fallidos**: `--screenshot` directo; recortar con PIL (no instalado; no se instaló nada).

### E-0050 · 2026-10-28 · resuelto
- **Síntoma**: `TZ=America/New_York date` en la consola de la PC daba las 14:42 cuando en Nueva York eran las 10:42; se lo dije así a Gregory y planifiqué los despliegues con esa hora.
- **Contexto**: Git Bash en Windows, antes de desplegar (regla de evitar las horas de ciclo).
- **Causa raíz**: Git Bash no trae la base de husos horarios; con un `TZ` que no entiende, `date` no convierte bien la hora. Se vio al comparar con el registro de Polymarket («10:44 NY») y con `date -u` del servidor.
- **Solución**: la hora de Nueva York se mira en el servidor (`date -u`, o Python con `zoneinfo` dentro de un contenedor). Los despliegues de hoy cayeron a las 10:27 y 10:42 NY, fuera de los ciclos: sin daño.
- **Prevención**: regla en `ESTADO.md` (Cómo trabajar en local): nunca `TZ=… date` en la PC para decidir un despliegue. Además, la PC de Gregory ya está en hora de Nueva York: `date` a secas da la hora de NY (al inicio de la sesión también se dijo «13:03» cuando eran las 09:03).
- **Intentos fallidos**: ninguno.

### E-0049 · 2026-10-28 · resuelto
- **Síntoma**: primer ciclo real con agentes (2026-10-27, ciclo 11): los analistas responden, pero el debate y el Gestor fallan en menos de 1 s con los dos modelos; `agent_overlays` guarda una fila vacía (`applied = false`). `agent_runs` no dice por qué y el registro del `scheduler` tampoco.
- **Contexto**: Fase 3, omniroute, `config/agents.yaml`, `fund/agents/call.py`.
- **Causa raíz**: los tres analistas gastaron el último saldo de Cline (Opus 4.8): omniroute respondió 402 «Insufficient balance… $0.00» al resto; Antigravity, 429 (sin cupo). Visto en el registro de omniroute. Además, `ask()` descartaba el texto de `LLMError`, y por eso el motivo no quedaba en ningún sitio del fondo.
- **Solución**: lista de modelos gratuitos (D-0066), probada en seco; `agent_runs.output` guarda `{"error": …}` en cada fallo, y 402/429 se explican en llano.
- **Prevención**: `test_failed_run_keeps_the_reason`, `test_error_says_what_the_status_means`, `test_loads_repo_agents_yaml` (cada puesto con dos proveedores o más). Pendiente: aviso por Telegram cuando el equipo quede sin decisión (con la tarjeta «Equipo de IA»), y precio de los modelos de pago en `prices` para que el tope de 20 USD funcione.
- **Intentos fallidos**: sospechar del nombre del modelo (`cl/…` frente a `anthropic/…`): la base guarda el nombre que devuelve omniroute; era el mismo modelo.

### E-0048 · 2026-10-28 · resuelto
- **Síntoma**: `check.sh` falla en ruff con E501 (línea de más de 100 caracteres) en `tests/lab/test_lab_backtest.py:44` y `tests/polymarket/test_pm_strategies.py:253`.
- **Contexto**: cambio de «Ego» por «Gregory» con una sustitución automática en 67 archivos (D-0063).
- **Causa raíz**: la palabra nueva tiene 4 letras más; dos comentarios que ya estaban cerca del límite lo pasaron.
- **Solución**: comentarios acortados; ninguna prueba cambiada.
- **Prevención**: tras cualquier sustitución automática en código, pasar `check.sh` antes de dar el cambio por hecho.
- **Intentos fallidos**: ninguno.

### E-0047 · 2026-10-26 · resuelto
- **Síntoma**: dije a Ego que el panel mostraría a los agentes de IA como activos, pero no se ve nada nuevo.
- **Contexto**: Task 10 del plan de la Fase 3 cambió `active: true` en `web/src/panel/team.ts`.
- **Causa raíz**: la lista `TEAM` solo la usa su propia prueba; ninguna pantalla la pinta. Además la web no se volvió a publicar (solo el motor). Lo di por visible sin comprobar dónde se muestra.
- **Solución**: explicado a Ego; propuesta de tarjeta «Equipo de IA» y personajes 3D para la próxima sesión.
- **Prevención**: antes de decir que algo «se verá» en el panel, buscar qué componente lo pinta y si la web se ha desplegado.
- **Intentos fallidos**: ninguno.

### E-0046 · 2026-10-26 · resuelto
- **Síntoma**: con Postgres real, `test_rows_written_before_the_migration_join_the_chain` falló: la lista de migraciones pendientes no incluía `0008_agents.sql`.
- **Contexto**: la CI solo corre en `main` y en las PR, y en local no hay Postgres; las pruebas `pg` se lanzaron contra un Postgres temporal del VPS por túnel.
- **Causa raíz**: la prueba tiene escrita la lista exacta de migraciones; al añadir 0008 solo se actualizó `test_migrations.py`.
- **Solución**: añadir 0008 a esa lista (commit `861c601`); 29/29 pruebas de cadena, migraciones y almacén en verde.
- **Prevención**: al añadir una migración, `grep -rn "0007_pm_markets" engine/tests` para encontrar todas las listas; correr las pruebas `pg` antes de desplegar.
- **Intentos fallidos**: ninguno.

### E-0045 · 2026-10-26 · resuelto
- **Síntoma**: en la revisión final, un `config/agents.yaml` inválido hacía que `real_deps` lanzara un error y se perdiera el ciclo entero del fondo.
- **Contexto**: `build_agents_hook` cargaba la configuración de la IA sin protección.
- **Causa raíz**: la carga de la configuración de los agentes estaba fuera del aislamiento «la IA nunca bloquea el ciclo».
- **Solución**: envolverla; ante un error, suceso `agents.error` y ciclo sin IA (`test_broken_agents_config_never_stops_the_fund`, commit `8e688db`).
- **Prevención**: todo lo de `agents/` que se ejecute en el cableado va dentro de un `try` que devuelve «sin IA».
- **Intentos fallidos**: ninguno.

### E-0044 · 2026-10-26 · resuelto
- **Síntoma**: con datos reales, el cambio a 7 días del total de monedas estables salía siempre vacío.
- **Contexto**: prueba en directo de `stablecoin_snapshot` contra DefiLlama.
- **Causa raíz**: algunas monedas pequeñas y recientes no traen `circulatingPrevWeek`; el código exigía el dato en todas.
- **Solución**: comparar solo las monedas que tienen los dos datos (`test_week_change_uses_coins_with_history`, commit `8892223`).
- **Prevención**: probar cada fuente nueva una vez con datos reales además de con los simulados.
- **Intentos fallidos**: ninguno.

### E-0043 · 2026-10-26 · resuelto
- **Síntoma**: dos pruebas del overlay en el ciclo fallaban: la reducción de la IA no cambiaba el peso final (IEF seguía en 30 %).
- **Contexto**: prueba con la propuesta del Quant del 2020-06-30 (IEF al 63 %).
- **Causa raíz**: la reducción se aplica a la propuesta antes de los topes de riesgo; la mitad de 63 % (31,5 %) sigue por encima del tope del 30 %, así que el motor de riesgo ya recortaba más. Comportamiento correcto; la prueba elegía un ETF con tope.
- **Solución**: la prueba usa un ETF sin tope y una prueba nueva fija el caso del tope (`test_cut_smaller_than_risk_cap_changes_nothing`).
- **Prevención**: en pruebas de pesos finales, elegir activos que el motor de riesgo no recorte, o comprobar los recortes aparte.
- **Intentos fallidos**: ninguno.

### E-0042 · 2026-10-26 · resuelto
- **Síntoma**: `docker compose up` con un servicio en la red `bridge` externa falló: `network-scoped aliases are only supported for user-defined networks`.
- **Contexto**: plan para que el `scheduler` llegara a omniroute (red por defecto de Docker, 172.16.0.2).
- **Causa raíz**: Compose añade alias de servicio en cada red, y la red por defecto de Docker no admite alias.
- **Solución**: camino por Caddy elegido por Ego (D-0062): `remote_ip` del bloque `ia.adjudicado.tech` admite 172.16.1.0/24 y el `scheduler` usa `https://ia.adjudicado.tech/v1`.
- **Prevención**: probar en el VPS con un contenedor temporal antes de escribir el compose de una red nueva.
- **Intentos fallidos**: ninguno (se probó antes de desplegar).

### E-0041 · 2026-10-26 · resuelto
- **Síntoma**: la clave de la IA no quedó guardada en el `.env` del servidor al primer intento (el recuento salió 0), y una clave de FRED se tomó por una de CoinGecko.
- **Contexto**: órdenes para que Ego guardara las claves, con un texto «PEGA_AQUI…» a sustituir.
- **Causa raíz**: sustituir un marcador dentro de una orden larga es fácil de hacer mal; y la clave no se comprobó contra su servicio antes de darle nombre.
- **Solución**: dar la orden completa con la clave ya puesta, que borra la línea anterior y cuenta el resultado; comprobar cada clave contra su servicio (FRED 200, CoinGecko 401).
- **Prevención**: cuando Ego pase una clave, probarla primero contra el servicio y darle la orden completa, nunca con marcadores.
- **Intentos fallidos**: la orden con marcador.

### E-0040 · 2026-10-26 · resuelto
- **Síntoma**: en la verificación de cierre, `npm ci` de la web falló con `EPERM` al borrar `rolldown-binding.win32-x64-msvc.node`.
- **Contexto**: seguían encendidos dos servidores de desarrollo de la web (puertos 5179 y 5181) usados para las capturas de la sesión.
- **Causa raíz**: Windows no deja borrar un archivo que otro proceso tiene abierto; los servidores de prueba cargaban ese binario.
- **Solución**: apagar los servidores de prueba (y la API de prueba) y repetir `bash scripts/check.sh web`: todo en verde.
- **Prevención**: apagar los servidores de capturas antes de la verificación de cierre.
- **Intentos fallidos**: ninguno.

### E-0039 · 2026-10-26 · resuelto
- **Síntoma**: Ego rechazó una orden de limpieza (borrar el panel anterior), pero los archivos aparecieron borrados; al recuperarlos se perdieron también los cambios del logo en cuatro archivos.
- **Contexto**: una sola orden encadenaba `git rm` de ~50 archivos, `rm -rf` de los dibujos 2D, cambio de `vite.config.ts` y `npm uninstall`; Ego la rechazó mientras corría.
- **Causa raíz**: el rechazo llegó cuando la orden ya había empezado; y la recuperación usó `git restore` sobre carpetas enteras (`web/src`) en vez de solo los archivos borrados, devolviendo a su estado anterior cambios no guardados.
- **Solución**: `git restore` de lo borrado (nada se perdió: estaba en Git) y volver a aplicar el logo; guardado al momento.
- **Prevención**: los borrados grandes van en órdenes pequeñas y separadas, después de que Ego confirme la lista; guardar en Git lo hecho antes de cualquier borrado; al recuperar, nombrar solo los archivos borrados.
- **Intentos fallidos**: ninguno.

### E-0038 · 2026-10-26 · resuelto
- **Síntoma**: con la sesión iniciada, la pantalla de «Iniciar sesión» aparecía al final de cada pantalla del panel nuevo.
- **Contexto**: la entrada vive siempre en la página, oculta con el atributo `hidden`; el panel anterior tenía la regla global `[hidden]{display:none!important}` en `panel.css`.
- **Causa raíz**: al pasar los estilos al panel nuevo (`app.css`, sacado del boceto) esa regla global no vino; las pruebas locales usaban una API sin contraseña y las capturas no llegaban al final de la página.
- **Solución**: `[hidden]{display:none!important}` en `app.css`.
- **Prevención**: en cada revisión, ir al final de la página y comprobar que la entrada y los diálogos están ocultos.
- **Intentos fallidos**: ninguno.

### E-0037 · 2026-10-26 · resuelto
- **Síntoma**: tras publicar el panel nuevo, el logotipo de píxeles de la pantalla de entrada salía como dos cuadrados verdes grandes.
- **Contexto**: la entrada reutiliza el marcado del panel anterior (`.login-brand .logo i`) y el panel nuevo tiene su propio logo con la misma clase `.logo i` (30 × 30 px).
- **Causa raíz**: `app.css` (`.logo i`) daba tamaño y color a cada píxel de la entrada; `access.css` solo cambiaba el color.
- **Solución**: `access.css` fija tamaño, forma y bloque de cada píxel de la entrada (`.login-brand .logo i`).
- **Prevención**: al publicar, abrir siempre la pantalla de entrada publicada (es lo único visible sin contraseña) y mirarla, no solo comprobar que responde 200.
- **Intentos fallidos**: ninguno.

### E-0036 · 2026-10-26 · resuelto
- **Síntoma**: en el panel nuevo, entre 641 y 900 px (tableta) no se veía el botón PAUSAR.
- **Contexto**: el boceto esconde el pie del menú (donde va PAUSAR) por debajo de 900 px, y la cabecera con PAUSAR solo aparecía por debajo de 640 px.
- **Causa raíz**: dos puntos de corte distintos (900 y 640) dejaban una franja sin ningún sitio para el control de seguridad.
- **Solución**: la cabecera con PAUSAR y el estado de conexión también se muestra entre 641 y 900 px (`web/src/styles/app.css`).
- **Prevención**: comprobación automática en cada revisión de que hay exactamente un PAUSAR visible a 1440, 900, 768, 641, 640 y 390 px.
- **Intentos fallidos**: ninguno.

### E-0035 · 2026-10-26 · resuelto
- **Síntoma**: la página `/edificio.html` salía vacía, sin botones ni mensaje, aunque todo estaba en la página.
- **Contexto**: el contenedor lleva dos clases, `building-page` (página a pantalla completa) y `building` (la pieza reutilizable).
- **Causa raíz**: `.building{position:relative;height:100%}` iba después en el CSS y pisaba el `position:fixed` de la página; con un padre sin altura, todo quedaba con altura 0.
- **Solución**: regla `.building-page.building{position:fixed;inset:0}`, más específica. Además, las etiquetas se ocultan si no hay escena 3D (se amontonaban en la esquina).
- **Prevención**: comprobar cada página nueva con una captura real (guion de Chrome por CDP), no solo con la compilación.
- **Intentos fallidos**: ninguno.

### E-0034 · 2026-10-26 · abierto
- **Síntoma**: en el primer ciclo real del laboratorio (09:20 NY) solo IEF se compró entera; TLT se compró 2 de 3 y TIP y VNQ caducaron sin ejecutarse (`expired`).
- **Contexto**: órdenes `market` con `time_in_force: opg` (a la apertura) en la cuenta de práctica del laboratorio.
- **Causa raíz**: sin confirmar. Hipótesis: las órdenes «a la apertura» solo se ejecutan en la subasta de apertura y Alpaca cancela el resto; puede que se enviaran tarde para esa subasta o que la práctica simule poca liquidez.
- **Solución**: pendiente. Mirar los ciclos de mañana; si se repite, probar órdenes `day` de mercado justo después de la apertura (cambio de `fund.lab.cycle` con TDD y decisión).
- **Prevención**: el panel del sótano ya muestra cada orden sin completar y por qué (D-0046).
- **Intentos fallidos**: ninguno.

### E-0033 · 2026-10-26 · resuelto
- **Síntoma**: tras «parar» con TaskStop el Vite de las capturas, el puerto 5199 seguía ocupado y el siguiente Vite no arrancaba.
- **Contexto**: capturas del panel con un Vite en segundo plano lanzado con `npx vite`.
- **Causa raíz**: TaskStop mata la consola que lanzó la orden, no el proceso `node` hijo de `npx`.
- **Solución**: cerrar por puerto (`netstat` → `taskkill /T /F`) y por línea de orden (`Get-CimInstance`), y comprobar que no queda ningún puerto de prueba abierto.
- **Prevención**: misma lección que «procesos de prueba que siguen vivos»: al acabar cada tanda, cerrar por puerto y verificar con `netstat`.
- **Intentos fallidos**: TaskStop solo.

### E-0032 · 2026-10-26 · abierto
- **Síntoma**: el motor de demostración no arrancaba en el puerto 8000: lo ocupaba un `python -m fund` local lanzado el 2026-10-22.
- **Contexto**: capturas del registro del sótano en local.
- **Causa raíz**: una sesión anterior dejó el motor local encendido (lección «procesos de prueba que siguen vivos»).
- **Solución**: pendiente de Ego: el modo automático no deja cerrar un proceso que no se lanzó en la sesión. Mientras, la demo usa el puerto 8001. Ego puede cerrarlo en el Administrador de tareas (`python.exe`) o pedirlo expresamente.
- **Prevención**: al cerrar cada sesión, comprobar que no queda nada escuchando en 8000, 5173-5199 ni 9556.
- **Intentos fallidos**: `taskkill` denegado por el modo automático.

### E-0031 · 2026-10-26 · resuelto
- **Síntoma**: `npm run typecheck` fallaba (a los 4 personajes nuevos del sótano les faltaban sus gestos de espera en `idle.ts`), y `ruff` y `mypy` daban 13 avisos en `timemachine.py`, `api/tabs.py` y tres pruebas; la CI de GitHub los habría rechazado.
- **Contexto**: commits del 2026-10-25 (Polymarket D-0042, Time Machine D-0043, sala del sótano D-0044), hechos con otra herramienta.
- **Causa raíz**: se verificó solo con `pytest`, `npm test` y `npm run build`; `vite build` no comprueba tipos y nadie ejecutó `bash scripts/check.sh`, que es lo que corre la CI.
- **Solución**: gestos para `lab_time`, `lab_breakout`, `lab_flags` y `lab_gap`; tipos y líneas corregidos. `ruff`, `mypy`, `eslint` y `tsc` limpios.
- **Prevención**: antes de cada commit, `bash scripts/check.sh` (o al menos lint + tipos de las dos mitades), nunca solo las pruebas.
- **Intentos fallidos**: ninguno.

### E-0030 · 2026-10-26 · resuelto
- **Síntoma**: en `ESTADO.md` los nombres de estrategias salían cortados (`si2`, `reakout20`, `ull_flag`, `eclaim_ma20`, `arrow_range5`, `imemachine`, `und.lab`) con saltos y símbolos raros.
- **Contexto**: actualización de la bitácora del 2026-10-25 escrita desde la consola.
- **Causa raíz**: el texto pasó por una orden de consola que interpretó las barras invertidas: una barra seguida de r, b, n, t o f se convirtió en un carácter de control y se comió la primera letra de cada nombre. Misma familia que E-0020 (y se repitió al escribir esta misma entrada).
- **Solución**: línea reescrita a mano y búsqueda de caracteres de control en todo `docs/`, `engine/src` y `web/src` (no quedaba ninguno más).
- **Prevención**: la bitácora y cualquier texto con `` ` `` se escriben con Write/Edit, nunca dentro de una orden de consola.
- **Intentos fallidos**: ninguno.

### E-0029 · 2026-10-25 · resuelto
- **Síntoma**: el registro de la sala de Polymarket mostraba en cada vuelta: «Vuelta de la sala con error: no se apuesta nada» (`pm.round` con `status: error`).
- **Contexto**: `fund.polymarket.round` en producción en el VPS y llamada a `c.markets()`.
- **Causa raíz**: mercados de Polymarket de gran volumen (como la pregunta del Senado 2026) no tienen la clave `endDate` en la raíz del JSON devuelto por la API Gamma, sino dentro de `events[0]["endDate"]`. El parser `_market` lanzaba `KeyError: 'endDate'` y hacía fallar toda la obtención de mercados.
- **Solución**: buscar `endDate` en la raíz, en `events[0]` o en variantes `endDateIso`/`startTime`, con fecha de seguridad si faltan. Test en `test_pm_client.py`.
- **Prevención**: no suponer que campos opcionales o anidados de APIs externas vienen siempre en la raíz; usar `.get()` y fuentes alternativas.
- **Intentos fallidos**: ninguno.


### E-0028 · 2026-10-24 · resuelto
- **Síntoma**: Chrome sin ventana se cerraba al arrancar (código 21) y el script de capturas no encontraba pestaña.
- **Contexto**: segunda tanda de capturas del panel, después de haber parado el Chrome de la primera.
- **Causa raíz**: al parar el Chrome anterior quedó bloqueada su carpeta de perfil; un Chrome nuevo con la misma carpeta no arranca.
- **Solución**: carpeta de perfil nueva y otro puerto (`chrome-prof2`, 9557, `PORT=9557` para el script).
- **Prevención**: cada tanda de capturas con su propia carpeta de perfil; ver la lección de procesos vivos.
- **Intentos fallidos**: relanzar con el mismo perfil.

### E-0027 · 2026-10-24 · resuelto
- **Síntoma**: `mount.ts` y `topbar.ts` aparecieron con cientos de líneas cambiadas que no eran mías.
- **Contexto**: panel, al dar formato a los archivos nuevos de las pestañas.
- **Causa raíz**: pasé `npx prettier --write` también sobre archivos existentes; el repo no usa Prettier (líneas largas a mano) y su anchura por defecto (80) los reescribió enteros.
- **Solución**: `git checkout` de esos dos archivos y volver a aplicar solo mis cambios; los archivos nuevos, con anchura 160.
- **Prevención**: en `web/` no hay formateador automático: no pasar Prettier sobre archivos existentes; revisar `git diff --stat` tras cualquier herramienta que escriba.
- **Intentos fallidos**: ninguno.

### E-0026 · 2026-10-24 · resuelto
- **Síntoma**: `scripts/check.sh` falló en `npm ci` («operation was rejected by your operating system») y dejó `web/node_modules` casi vacío; antes, Vite decía que los puertos 5180 y 5191 estaban ocupados.
- **Contexto**: vista previa del panel en Windows, después de varias sesiones con servidores de prueba.
- **Causa raíz**: cuatro servidores Vite de sesiones del 22 y 23-10 seguían vivos; en Windows tenían abierto el archivo nativo de Vite (`rolldown-binding…node`) y `npm ci` no podía borrarlo ni reponerlo.
- **Solución**: localizar los Node vivos con su orden (`Get-CimInstance Win32_Process`), parar solo los Vite de este repo y repetir `npm ci`.
- **Prevención**: al terminar una vista previa, parar sus servidores en la misma sesión; antes de `check.sh`, comprobar que no queda ningún Vite de este repo abierto.
- **Intentos fallidos**: repetir `npm ci` tras parar solo tres de los cuatro.

### E-0025 · 2026-10-23 · resuelto
- **Síntoma**: las capturas de pantalla dejaron de funcionar: Chrome sin ventana se cerraba al instante (código 21) cuando lo abría el script de Node; Edge se cerraba igual (código 0).
- **Contexto**: capturas del panel con Chrome DevTools (E-0013), con un Chrome normal de Ego abierto.
- **Causa raíz**: lanzado como proceso hijo de Node, el navegador sin ventana no arrancaba con el navegador normal del usuario abierto (Edge, además, lo absorbe el Edge que Windows mantiene en segundo plano). Abierto desde la consola, el mismo Chrome sí arranca.
- **Solución**: abrir Chrome sin ventana desde la consola en segundo plano (`--headless=new --remote-debugging-port=9556 --user-data-dir=<carpeta propia>`) y que el script se conecte con `PORT=9556`, esperando a que exista la pestaña.
- **Prevención**: para capturas, lanzar el navegador desde Bash en segundo plano, no desde Node.

### E-0024 · 2026-10-23 · resuelto
- **Síntoma**: en Polymarket, «Resultado de hoy» no coincidía con «Total» el primer día de la sala (Impulso: hoy −17,65 $, total −32,17 $), y una lista nueva de copiados se habría sumado a la antigua.
- **Contexto**: `fund.polymarket` (ledger y round), visto por Ego en el panel.
- **Causa raíz**: (1) sin valor apuntado antes de medianoche, el día se medía desde el primer valor guardado, tomado después de las primeras apuestas; (2) la lista de copiados se fechaba con el lunes de la semana, así que dos listas de la misma semana se mezclaban.
- **Solución**: sin valor previo, el día empieza en el dinero inicial (`test_a_room_started_today_counts_the_day_from_its_starting_money`); cada lista se fecha el día en que se elige (`test_a_new_list_of_leaders_replaces_the_old_one_the_same_week`).
- **Prevención**: probar cada cálculo «de hoy» con una sala que empieza ese mismo día.

### E-0023 · 2026-10-23 · resuelto
- **Síntoma**: en el panel de Polymarket solo «Impulso» tenía números; las demás estrategias salían a 0,00 $ aunque tenían apuestas abiertas. Al investigarlo (petición de Ego) apareció algo peor: las apuestas nunca se habrían liquidado al resolverse su pregunta.
- **Contexto**: `fund.polymarket` (docs/13), primer día en el VPS.
- **Causa raíz**: (1) la API de preguntas de Polymarket (Gamma) **oculta las preguntas cerradas** salvo que se pida `closed=true`; `client.market()` no lo pedía, así que una pregunta resuelta parecía no existir y la vuelta no la liquidaba. Las pruebas usaban un Polymarket de mentira que sí devolvía las cerradas. (2) El informe valoraba las apuestas abiertas a precio de compra, no al de mercado.
- **Solución**: `market()` busca abiertas y, si no la encuentra, cerradas (`test_market_finds_closed_markets_too`); la vuelta apunta en `pm.round` el valor de cada monedero a precio de mercado y el panel lo usa (`test_open_bets_count_at_market_value_from_the_last_round`).
- **Prevención**: con una API de terceros, comprobar contra la real (en el VPS, solo lectura) cada supuesto sobre filtros por defecto antes de dar por buena la versión de mentira.

### E-0022 · 2026-10-23 · resuelto
- **Síntoma**: `python -m fund.notify vista` se paraba con `UnicodeEncodeError: 'charmap' codec can't encode character '🟢'` en este PC.
- **Contexto**: `engine/src/fund/notify/__main__.py`, Telegram (2e).
- **Causa raíz**: la consola de Windows escribe en cp1252, que no tiene emojis; las pruebas no lo veían porque `capsys` captura en UTF-8. En el servidor (Docker, UTF-8) no pasaba.
- **Solución**: la vista previa pasa la salida a UTF-8 (`sys.stdout.reconfigure`) antes de imprimir.
- **Prevención**: cualquier orden que imprima emojis los pasa a UTF-8 antes; probarla una vez a mano en este PC, no solo con pytest.

### E-0021 · 2026-10-23 · resuelto
- **Síntoma**: en la bóveda, el muro de la cámara se dibujaba encima del guardián aunque este pasara por delante (captura de Ego); además la puerta abierta en ángulo invadía un pedestal.
- **Contexto**: `web/src/oficina/scene.ts` (orden por profundidad) y `art/oficina/boveda.py`.
- **Causa raíz**: cada capa se ordena por su píxel más bajo; un muro largo en diagonal tiene ese píxel en su extremo delantero y «gana» a todo lo que está delante de cualquier otro punto del muro. La puerta a 110° llegaba hasta la fila de pedestales.
- **Solución**: el muro se exporta en tramos de 1 m (`split_by_metre`), cada uno con su profundidad; la puerta queda abierta del todo contra el muro.
- **Prevención**: lección activa «Objetos largos y orden de dibujo».
- **Intentos fallidos**: ninguno.

### E-0020 · 2026-10-23 · resuelto
- **Síntoma**: errores de TypeScript «Expression expected» y textos vacíos en `scene.ts`, `mount.ts` y `layout.ts` tras editar con `node -e "..."`.
- **Contexto**: ediciones del panel (laboratorio, sótano, bóveda) lanzadas desde Git Bash.
- **Causa raíz**: Bash interpreta las comillas invertidas y `${...}` dentro de la orden aunque vayan entre comillas dobles; las plantillas de TypeScript se sustituían por la salida (vacía) de comandos inexistentes.
- **Solución**: se rehicieron esas líneas con Edit; `tsc` en verde.
- **Prevención**: lección activa: código con plantillas, siempre con Write/Edit.
- **Intentos fallidos**: escapar con `\`` dentro de `node -e` (falló de nuevo).

### E-0019 · 2026-10-23 · resuelto
- **Síntoma**: al desplegar la web en el VPS compartido, la orden incluía por descuido `docker run --rm hello-world`; no llegó a ejecutarse (código 125), pero descargó la imagen `hello-world`.
- **Contexto**: despliegue del sótano del Laboratorio, orden encadenada larga por SSH.
- **Causa raíz**: se reutilizó una orden larga sin releerla entera antes de lanzarla en un servidor compartido.
- **Solución**: se borró la imagen (`docker rmi hello-world:latest`) y se comprobó que no quedaba ningún contenedor; nada de Adjudicado se tocó.
- **Prevención**: en el VPS, órdenes cortas y una cosa por orden; releerlas antes de enviarlas; nunca `docker run` de imágenes no revisadas (regla de oro).
- **Intentos fallidos**: ninguno.

### E-0018 · 2026-10-23 · resuelto
- **Síntoma**: el túnel SSH abierto con `ssh -f` daba `ECONNRESET` y dejaba el puerto local ocupado por un proceso que ya no existía.
- **Contexto**: capturas del panel local contra la API del VPS, Git Bash en Windows.
- **Causa raíz**: el proceso de `ssh -f` muere al terminar la orden de la herramienta, pero Windows conserva un rato el socket a la escucha; las conexiones llegan a un túnel muerto.
- **Solución**: lanzar `ssh -N -L …` como proceso en segundo plano de la herramienta (sin `-f`) y pararlo al acabar.
- **Prevención**: nunca `ssh -f` desde la herramienta; si un puerto queda «fantasma», usar otro.
- **Intentos fallidos**: reabrir en el mismo puerto; apuntar al contenedor por su IP (no era el problema).

### E-0017 · 2026-10-23 · resuelto
- **Síntoma**: la exportación por capas sacaba 3 capas en vez de 29, con un mueble del tamaño de toda la oficina.
- **Contexto**: `art/oficina/lib.py`, pase de identificadores de grupo.
- **Causa raíz**: Blender aplica la transformación de color «Standard» (sRGB) al guardar el PNG, así que el color guardado ya no era el número de grupo pintado.
- **Solución**: el pase de identificadores se renderiza con `view_transform = "Raw"` y se decodifica el RGB de 8 bits exacto; comprobado con una escena mínima de 5 grupos.
- **Prevención**: cualquier pase que codifique datos en color va en `Raw`.
- **Intentos fallidos**: ninguno.

### E-0016 · 2026-10-23 · resuelto
- **Síntoma**: puntitos oscuros sobre algunos muebles (nevera, cajoneras, una ventana) en el render de la oficina.
- **Contexto**: `art/oficina/lib.py`, contorno entre piezas.
- **Causa raíz**: Blender añade tramado (`dither_intensity` = 1) al guardar en 8 bits; en el pase de identificadores ese ruido cambiaba el id de píxeles sueltos y el contorno los marcaba.
- **Solución**: `dither_intensity = 0` y frentes de cajón separados de su caja (sin caras superpuestas).
- **Prevención**: renders de datos sin tramado y sin caras coplanarias de piezas distintas.
- **Intentos fallidos**: ninguno.

### E-0015 · 2026-10-22 · resuelto
- **Síntoma**: `npm run dev -- --strictPort` terminaba con error al querer ver el panel nuevo.
- **Contexto**: verificación visual del panel denso.
- **Causa raíz**: ya había otro servidor del panel escuchando en el puerto 5173 (arrancado fuera de la sesión). Con `--strictPort` Vite no busca otro puerto y se cierra.
- **Solución**: usar el servidor que ya estaba encendido (sirve los mismos archivos y recarga solo).
- **Prevención**: antes de arrancar, comprobar con `curl http://localhost:5173/` si ya responde. Recordar E-0011: con ese servidor encendido, no lanzar `npm ci` ni `scripts/check.sh web`.
- **Intentos fallidos**: ninguno.

### E-0014 · 2026-10-22 · resuelto
- **Síntoma**: la captura del panel «a 420 px» salía cortada por la derecha, como si la página se saliera de la pantalla.
- **Contexto**: comprobación del panel en móvil con Chrome sin ventana (`--window-size=420,…`).
- **Causa raíz**: Chrome no hace ventanas tan estrechas (su mínimo ronda los 500 px): la página se pintaba a unos 500 px y la captura recortaba 420. El panel no tenía ningún fallo.
- **Solución**: meter el panel en un `<iframe>` de 400 px dentro de una página local y capturar esa página: cabe entero.
- **Prevención**: para anchos de móvil, capturar siempre dentro de un iframe del ancho exacto, nunca con `--window-size` por debajo de 500 px.
- **Intentos fallidos**: `--window-size=420,2600`.

### E-0013 · 2026-10-22 · resuelto
- **Síntoma**: la caminata de Quant se quedaba quieta en el segundo tramo con `this.tweens.chain`; además, en las capturas con `--virtual-time-budget` los caminantes parecían congelados.
- **Contexto**: `web/src/office/scene.ts`, Fase 2d.
- **Causa raíz**: la cadena de tweens con `targets` repetido por paso no avanzaba en Phaser 3.90; el modo de tiempo virtual de Chrome no hace avanzar los tweens como el tiempo real, así que esas capturas no prueban movimiento.
- **Solución**: pasos encadenados a mano (`tweens.add` + `onComplete` → siguiente paso) y medidas en tiempo real por el protocolo de depuración de Chrome (`Page.captureScreenshot`, `Runtime.evaluate`).
- **Prevención**: para comprobar animaciones, capturas en tiempo real, no con tiempo virtual.
- **Intentos fallidos**: `tweens.chain`.

### E-0012 · 2026-10-22 · resuelto
- **Síntoma**: Ego vio la persona en el lado equivocado del escritorio, el monitor sin mirar a la persona y la silla delante de ella; después, «muchos errores con los elementos».
- **Contexto**: oficina de la 2d (`layout.ts`, `workstation.ts`).
- **Causa raíz**: puestos montados deduciendo a ojo la orientación de cada dibujo y su orden de pintado, en lugar de usar las composiciones que el autor del Office Set trae en `pixelOffice.psd` y `PreviewImage.psd`.
- **Solución**: lector de PSD sin dependencias; la oficina es ahora la escena del autor reconstruida capa a capa (`web/scripts/extract-office-scene.mjs`, D-0023).
- **Prevención**: lección activa «Piezas gráficas colocadas a ojo»; prueba `scene-data.test.ts`.
- **Intentos fallidos**: tres montajes a ojo (de espaldas, de frente, con plantillas parciales).

### E-0011 · 2026-10-22 · resuelto
- **Síntoma**: `bash scripts/check.sh` acabó con `npm ci` → `EPERM unlink …rolldown-binding.win32-x64-msvc.node` y un fallo suelto de `test_no_secrets_in_tracked_files` (`git ls-files` devolvió error).
- **Contexto**: cierre de la 2d, con el servidor de desarrollo de Vite y la API encendidos para las capturas.
- **Causa raíz**: Windows no deja borrar un binario en uso: el servidor de Vite tenía cargado el de rolldown y `npm ci` intenta reinstalar `node_modules`. Además se lanzaron dos `check.sh` a la vez (uno se rechazó en el chat pero llegó a arrancar), escribiendo en el mismo registro y compitiendo por git.
- **Solución**: parar el servidor de Vite y repetir una sola ejecución → exit 0 (479 + 89 pruebas). La prueba de secretos pasa sola (5/5) y en la ejecución limpia.
- **Prevención**: antes de `check.sh`, apagar `npm run dev`; nunca dos `check.sh` a la vez.
- **Intentos fallidos**: ninguno.

### E-0010 · 2026-10-22 · resuelto
- **Síntoma** (revisión independiente de la 2a): con `TRADING_MODE=live` sin confirmar, el error de configuración imprimía la clave secreta de Alpaca; reutilizar un `client_order_id` repetido no comprobaba que fuera la misma orden; una lectura fallida dejaba la conexión de Postgres inservible; orden y primer estado se guardaban en dos transacciones; `TRUNCATE` saltaba la protección de solo inserción.
- **Contexto**: `settings.py`, `execution/smoke.py`, `execution/alpaca_paper.py`, `ledger/ledger.py`, migraciones; Fase 2a.
- **Causa raíz**: pydantic incluye los valores de entrada en sus errores salvo `hide_input_in_errors`; el camino del 422 confiaba en el id sin mirar el contenido; `_read` no hacía `rollback` al fallar; los disparadores por fila no actúan en `TRUNCATE`.
- **Solución**: `hide_input_in_errors=True` y mensaje fijo en el comando; comparación de símbolo, lado, cantidad y límite antes de reutilizar; `rollback` en lecturas; orden + estado en una transacción; migración `0002_no_truncate.sql`.
- **Prevención**: tests `test_validation_errors_never_echo_secrets`, `test_smoke_never_prints_secrets_on_bad_settings`, `test_repeated_client_order_id_with_different_order_is_refused`, `test_failed_read_does_not_block_the_connection`, `test_order_and_first_status_are_one_transaction`, `test_insert_only_tables_reject_truncate`. Regla: todo comando que cargue `.env` captura cualquier excepción con un mensaje fijo.
- **Intentos fallidos**: ninguno.

### E-0009 · 2026-10-22 · resuelto
- **Síntoma**: `test_broken_migration_leaves_nothing`: tras fallar la migración 0002, también desaparecía la 0001, que era correcta.
- **Contexto**: `engine/src/fund/ledger/db.py::migrate`, Fase 2a.
- **Causa raíz**: la lectura de `schema_migrations` abría una transacción implícita; dentro de ella `conn.transaction()` crea un *savepoint*, no una transacción propia, así que el `rollback` del fallo arrastraba las migraciones anteriores.
- **Solución**: `conn.commit()` tras la lectura; cada archivo se confirma en su propia transacción.
- **Prevención**: el propio test. Regla: con psycopg, antes de `conn.transaction()` comprobar que no hay una transacción implícita abierta.
- **Intentos fallidos**: ninguno.

### E-0008 · 2026-10-21 · resuelto
- **Síntoma**: en el backtest 2008–hoy, `risk_check` se vetó a sí mismo 28 días (2013–2024) con «error interno del motor de riesgo (RiskInvariantError)»: «acciones por encima del límite».
- **Contexto**: `engine/src/fund/risk/engine.py::_finalize`, detectado en la Fase 1d.
- **Causa raíz**: el motor recortaba las acciones exactamente al 70 % y luego redondeaba cada peso a 6 decimales «al más cercano»; varios redondeos hacia arriba dejaban el grupo en 70,0001 %, y la comprobación final (estricta, 1e-9) lo rechazaba. Además, el polvo del redondeo iba a la posición más grande, que podía estar ya en su tope.
- **Solución**: redondeo siempre hacia abajo; el sobrante va a BIL (D-0012). El fallo era seguro (sin órdenes), pero dejaba la cartera sin recortar esos días.
- **Prevención**: `test_final_rounding_never_lifts_equities_over_their_cap` con los valores del caso. Regla: ningún paso posterior a un recorte puede aumentar un peso, ni siquiera por redondeo.
- **Intentos fallidos**: ninguno.

### E-0007 · 2026-10-21 · resuelto
- **Síntoma**: `uv run python -m fund.backtest` abortaba al primer segundo con `UnicodeEncodeError: 'charmap' codec can't encode character '→'`.
- **Contexto**: `engine/src/fund/backtest/__main__.py`, Fase 1d, consola de Windows.
- **Causa raíz**: la consola de Windows usa cp1252, que no tiene «→» ni «…»; los tests pasaban porque pytest captura la salida en UTF-8.
- **Solución**: los mensajes de progreso pasan por `_say()`, que sustituye lo que la consola no puede mostrar en vez de fallar.
- **Prevención**: `test_progress_survives_a_legacy_windows_console` simula una consola cp1252 estricta. Regla: todo `print` de un comando con texto en español va por un helper tolerante.
- **Intentos fallidos**: ninguno.

### E-0006 · 2026-10-21 · resuelto
- **Síntoma** (revisión independiente de la Fase 1c): con el valor diario de la cartera a NaN, una caída real del 16 % no disparaba ningún cortacircuitos; la salida de emergencia se podía bloquear por una propuesta inválida o un hueco de precios; un `state.current` roto hacía escapar la excepción; un precio de BIL a 0/inf vendía toda la cartera; un precio congelado anulaba el tope de Kelly.
- **Contexto**: `engine/src/fund/risk/`, Fase 1c.
- **Causa raíz**: comparaciones con NaN siempre dan False (los umbrales «no se cumplen» en silencio); la salida de emergencia estaba al final del pipeline, detrás de vetos ajenos; el veto confiaba en datos de entrada sin validar; el relleno de BIL con 0 cubría también precios malos, no solo la historia que falta.
- **Solución**: validar NAV, cartera actual y precios de BIL en las puertas; banderas booleanas estrictas; salida del 15 % justo tras las puertas y fuera del límite de órdenes; veto de emergencia que no puede lanzar excepción; Kelly indefinido = 0; precios ordenados y sin fechas repetidas.
- **Prevención**: `tests/risk/test_review_fixes.py` (22 casos) y test de arquitectura (risk/ y strategy/ no importan agents/ ni execution/). Regla: toda comparación de umbral sobre datos externos va precedida de una validación de finitud.
- **Intentos fallidos**: ninguno.

### E-0005 · 2026-10-21 · resuelto
- **Síntoma**: `uv run python -m fund.data` descargó bien pero cayó con `UnicodeEncodeError: 'charmap' codec can't encode character '✓'`; las tildes salían como `d�as`.
- **Contexto**: primera descarga real, Fase 1a, consola de Windows.
- **Causa raíz**: la consola de Windows usa cp1252 por defecto; no tiene ✓ y Python codifica la salida con ella.
- **Solución**: `configure_output()` reconfigura stdout/stderr a UTF-8 en el punto de entrada del comando.
- **Prevención**: `test_output_survives_legacy_windows_console`. Regla: todo comando con salida en español llama a `configure_output`.
- **Intentos fallidos**: ninguno.

### E-0004 · 2026-10-21 · resuelto
- **Síntoma**: `ruff format --check` decía "11 files" cuando había 15; el paquete nuevo `engine/src/fund/data/` no se revisaba.
- **Contexto**: Fase 1a, al añadir `data/` a `.gitignore` para los CSV descargados.
- **Causa raíz**: el patrón `data/` sin barra inicial ignora cualquier carpeta llamada `data` en todo el repo, incluido el código; ruff respeta `.gitignore`, y git no habría versionado el paquete.
- **Solución**: patrón anclado a la raíz, `/data/`. Comprobado con `git check-ignore`.
- **Prevención**: patrones de `.gitignore` para carpetas de la raíz siempre con `/` inicial; si el recuento de archivos de ruff no cuadra, mirar `ruff check --show-files`.
- **Intentos fallidos**: pensar que era la caché de ruff (`--no-cache` dio lo mismo).

### E-0003 · 2026-10-21 · resuelto
- **Síntoma**: al arrancar `python -m fund` en el portátil, Windows pidió a Ego permiso de red para Python.
- **Contexto**: `engine/src/fund/__main__.py`, Fase 0.
- **Causa raíz**: uvicorn hacía bind a `0.0.0.0` fijo; el cortafuegos de Windows pregunta por cualquier proceso que escuche en todas las interfaces.
- **Solución**: host configurable `API_HOST`, por defecto `127.0.0.1`; el contenedor fija `0.0.0.0`. Commit `1e0116e`.
- **Prevención**: `test_api_host_defaults_to_loopback`.
- **Intentos fallidos**: ninguno.

### E-0002 · 2026-10-21 · resuelto
- **Síntoma**: la regla genérica del test de secretos marcó `.env.example` como si tuviera una clave.
- **Contexto**: `engine/tests/test_no_secrets.py`, Fase 0.
- **Causa raíz**: `\s*` también acepta saltos de línea, así que `ALPACA_API_KEY=` (vacío) se unía con la línea siguiente como si fuera su valor.
- **Solución**: usar `[ \t]*` en lugar de `\s*` alrededor del `=`.
- **Prevención**: `test_placeholder_assignment_not_flagged` y el propio escaneo del repo.
- **Intentos fallidos**: editar la regex con `sed` quitó las barras invertidas (`\s` → `s`); las regex se editan con el editor, no con `sed`.

### E-0001 · 2026-10-21 · resuelto
- **Síntoma**: con un `.env` copiado tal cual de `.env.example`, el motor no arrancaba ni en paper (`Input should be a valid decimal`), y `API_HOST=` vacío habría abierto la API en todas las interfaces.
- **Contexto**: `engine/src/fund/settings.py`, Fase 0. Lo encontró la revisión final de la rama.
- **Causa raíz**: pydantic-settings pasa las variables vacías como `""`; no las trata como "sin valor". Los tests usaban `_env_file=None` y nunca probaban valores vacíos.
- **Solución**: validador `before` que convierte `""` en el valor por defecto para `live_max_capital_usd` y `api_host` (no para `TRADING_MODE`, que debe seguir fallando). El `.env` se lee siempre de la raíz del repo.
- **Prevención**: `test_env_example_copied_verbatim_starts_in_paper`, `test_empty_api_host_falls_back_to_loopback`. Regla: todo campo de `Settings` con valor vacío en `.env.example` necesita un test con `""`.
- **Intentos fallidos**: `env_ignore_empty=True` global descartado: haría que `TRADING_MODE=""` cayera en silencio a `paper`.
