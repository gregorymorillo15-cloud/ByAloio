# Decisiones de desarrollo

> Hasta el 2026-10-28, «Ego» en este archivo significa Gregory (el dueño y operador). Desde esa fecha, «Ego» es solo el agente central de ALOIO (D-0035 del cerebro; D-0063 aquí).

Decisiones tomadas durante la construcción que no estaban en `docs/`. Las grandes decisiones de producto viven en `docs/09-decisiones-abiertas.md`.

Formato:

```markdown
### D-0001 · AAAA-MM-DD · título corto
- **Contexto**: qué problema había.
- **Decisión**: qué se eligió.
- **Alternativas**: qué se descartó y por qué.
- **Consecuencias**: qué implica a futuro.
```

### D-0001 · 2026-10-21 · Panel profesional con oficina pixel embebida
- **Contexto**: había que elegir el aspecto de la interfaz. Se probaron cuatro propuestas: A Torre Obsidiana, B Parqué 1987, C Sala de Mando y D panel con oficina embebida.
- **Decisión**: Ego eligió la propuesta D: panel de trading profesional sin pixel art, con la oficina isométrica en pixel art como simulador dentro del panel. Panel aprobado tal cual; la oficina debe ganar detalle y modernidad. Guía en `docs/11-guia-de-diseno.md`, prototipo en `docs/diseno/referencia-panel.html`.
- **Alternativas**: toda la interfaz en pixel art (A, B, C). Descartadas: los indicadores se leen peor y parece menos profesional.
- **Consecuencias**: el HUD deja de dibujarse dentro del canvas; el canvas solo muestra la escena. Las fuentes pixel quedan limitadas a la escena.

### D-0002 · 2026-10-21 · Skills instaladas y protecciones
- **Contexto**: Ego pidió instalar todo lo necesario, incluidas GSD, Taste Skill y Context Mode. Su regla exige revisar fallos conocidos antes de instalar.
- **Decisión**: superpowers 7.0.0, ui-ux-pro-max 2.15.0, taste-skill 2.1.4 y context-mode 1.0.169 a nivel de usuario; GSD Core 1.18.0 (perfil `core`) e Impeccable 4.7.0 (sin hooks) por proyecto y fuera de git. Telemetría apagada; `CTX_FETCH_STRICT=1`. uv 0.12.23 (sha256 verificado) + Python 3.12.15 sin administrador. Superpowers desde `superpowers-marketplace` (el marketplace `claude-plugins-official` no está en esta máquina).
- **Alternativas**: Impeccable como plugin con hooks (descarta: hooks que se disparan en cada edición y descargan un binario); GSD perfil completo (descarta: ~12k tokens por sesión y choque con el protocolo de bitácora); versiones `@latest` (descarta: sin revisión).
- **Consecuencias**: si GSD choca con el protocolo de `docs/bitacora/`, se desactiva. Docker aplazado al final de la Fase 0: el equipo es del trabajo y pide administrador.

### D-0003 · 2026-10-21 · Biblioteca UI/UX de consulta
- **Contexto**: Ego quiere usar `justinhartman/ui-ux-design-library` en la construcción.
- **Decisión**: clonada en `reference/ui-ux-design-library` (1,7 GB, 119 PDF, sin licencia). Solo lectura de principios en la Fase 4; no se copian textos ni imágenes al repo.
- **Alternativas**: versionarla en el repo (descarta: tamaño y derechos de autor de terceros).
- **Consecuencias**: `docs/11-guia-de-diseno.md` sigue mandando sobre lo que diga la biblioteca.

### D-0004 · 2026-10-21 · Fase 0 sin Docker local
- **Contexto**: el "Terminado significa" de la Fase 0 pide `docker compose up`, pero Docker necesita administrador en el equipo del trabajo.
- **Decisión**: Ego decide arrancar la Fase 0 sin Docker. Se escriben `deploy/docker-compose.yml` y el `Dockerfile`, pero `docker compose up` se verifica en el VPS. `make` tampoco existe en este equipo: el `Makefile` delega en `scripts/check.sh`, que en local se ejecuta con `bash`.
- **Alternativas**: pedir permiso a IT u otra máquina (aplazadas).
- **Consecuencias**: la Fase 0 queda "terminada salvo Docker" hasta tener el VPS; ese punto queda en Bloqueos de `ESTADO.md`.

### D-0005 · 2026-10-21 · Dependencias de la Fase 0 aprobadas
- **Contexto**: regla de oro: revisar fallos conocidos antes de instalar.
- **Decisión**: Ego aprueba la lista y las protecciones de `docs/seguridad/dependencias-fase-0.md`. TypeScript 6.0.3 en vez de 7.x (typescript-eslint 8 exige `<6.1`).
- **Alternativas**: TypeScript 7 sin eslint (descarta: la Fase 0 pide lint); instalar ya Phaser y SDKs (descarta: no se usan todavía).
- **Consecuencias**: subir a TypeScript 7 cuando typescript-eslint lo soporte, con nueva revisión.

### D-0006 · 2026-10-21 · VPS compartido con Adjudicado
- **Contexto**: Ego usará su VPS de Hostinger, donde ya corren servicios de su proyecto Adjudicado: omniroute (IA), vigia (healthchecks en `127.0.0.1:8000`), Caddy del sistema en 80/443 y respaldos.
- **Decisión**: el fondo vive en `/opt/egos-pixel-fund` como proyecto compose propio (`egos-pixel-fund`), con el motor en `127.0.0.1:8100`, sin Caddy propio (se añadirá un bloque para `esgosgroup.tech` en el Caddy existente cuando el dominio apunte al VPS). Código copiado con `git archive` por SSH (llave dedicada, puerto 993); contraseñas generadas en el servidor, `.env` con permisos 600.
- **Alternativas**: un Caddy en el compose (descarta: 80/443 ocupados); clonar desde GitHub (descarta por ahora: haría falta una llave de despliegue).
- **Consecuencias**: el test `test_no_reserved_host_ports` impide usar 8000 y 20128. El cron del VPS `docker image prune -af --filter until=24h` borra imágenes sin usar: tras un apagado largo, `make up` las reconstruye.
- **Dominio (mismo día)**: `esgosgroup.tech` ya apuntaba al VPS (A e AAAA). Se añadió al final de `/etc/caddy/Caddyfile` un bloque con página «en construcción» y `www` → apex; copia previa en `/etc/caddy/Caddyfile.antes-egos`. El motor **no** se publica hasta tener login (docs/07). Caddy va con `admin off`: cada cambio exige `systemctl restart caddy` (corte de 1–2 s en Adjudicado). Caddy 2.6.2 es antiguo: actualizarlo es tarea aparte, con revisión, porque afecta a Adjudicado.

### D-0007 · 2026-10-21 · Dominio provisional
- **Contexto**: el fondo se publica de momento en `esgosgroup.tech`.
- **Decisión**: Ego indica que ese dominio es **provisional** y se cambiará más adelante.
- **Alternativas**: ninguna por ahora; el definitivo está por decidir (relacionado con "nombre visible" en `09-decisiones-abiertas.md`).
- **Consecuencias**: no escribir el dominio en código ni en tests; vive solo en el Caddyfile del VPS y en la bitácora. Al cambiarlo: nuevo bloque en Caddy (con aviso del corte de 1–2 s en Adjudicado) y redirección 308 del provisional al definitivo durante un tiempo.

### D-0008 · 2026-10-21 · Fuentes de datos y dependencias de la Fase 1a
- **Contexto**: hace falta historial diario desde 2005 gratis y una segunda fuente para validar el último cierre (docs/05). Stooq ya no sirve CSV directo (devuelve HTML).
- **Decisión**: Tiingo (plan gratuito) como fuente principal de historial; Alpaca Market Data (feed IEX gratuito, cuenta de práctica de Ego) como respaldo del último cierre, vía httpx sin SDK. Almacén en CSV local (`data/`, fuera de git) detrás de un protocolo `BarStore`; tabla `bars` en Postgres en la Fase 2. Ego aprueba pandas 3.0.6, numpy 2.5.3 y exchange-calendars 4.13.2 (`docs/seguridad/dependencias-fase-1a.md`).
- **Alternativas**: yfinance (descarta: no oficial y prohibido en producción por docs/05); Stooq (descarta: bloqueado); EODHD (descarta: plan gratuito con poco historial); Postgres local (descarta: no hay Docker en el portátil).
- **Consecuencias**: claves `TIINGO_API_KEY`, `ALPACA_API_KEY`, `ALPACA_SECRET_KEY` en `.env`. docs/05 se actualiza (respaldo y almacén).

### D-0009 · 2026-10-21 · Motor de riesgo: cobertura y límite de órdenes
- **Contexto**: docs/04 exige cobertura ≥ 95 % del motor de riesgo y limita cada orden al 35 % del capital.
- **Decisión**: Ego aprueba `pytest-cov` 7.1.0 y `coverage` 7.16.2 (solo desarrollo; sin avisos en OSV). El límite del 35 % se aplica **solo a aumentos** de activos de riesgo; las reducciones nunca se limitan, para que el cortacircuitos del 15 % lleve todo a BIL de una vez. Escenarios de crisis con rentabilidades sintéticas de magnitudes documentadas, no con datos de Tiingo en el repo.
- **Alternativas**: limitar también las ventas (descarta: la salida de emergencia tardaría 3 días); guardar datos reales de Tiingo como fixtures (descarta: condiciones de redistribución).
- **Consecuencias**: `scripts/check.sh` falla si la cobertura de `fund.risk` baja del 95 %.

### D-0010 · 2026-10-21 · Salida de emergencia con datos inválidos
- **Contexto**: docs/04 §5 dice «datos inválidos → no operar» y «drawdown ≥ 15 % → todo a BIL»; se contradicen si ocurren a la vez.
- **Decisión**: Ego elige la recomendación: la salida a BIL se ejecuta aunque los datos de precios no sean válidos (no los necesita). Se bloquea solo si la conciliación con el bróker falla (posiciones desconocidas) o si el valor de la cartera no es válido.
- **Alternativas**: quedarse quieto hasta que vuelvan los datos (descarta: seguir expuesto en plena caída).
- **Consecuencias**: orden de puertas en `risk_check`: pausa → cartera actual → conciliación → valor de la cartera → **salida del 15 %** → datos de precios → resto.

### D-0011 · 2026-10-21 · Convenciones del backtest
- **Contexto**: docs/05 §Backtesting fija los métodos pero no varios detalles de simulación.
- **Decisión**: Ego aprueba el plan de la Fase 1d y estas convenciones: la decisión del cierre se ejecuta al cierre siguiente; `risk_check` corre cada día (cortacircuitos como en vivo) y `propose` solo el último día de cada mes; Sharpe y Sortino sobre el exceso frente a BIL; purga de 273 sesiones (13 meses) y embargo de 21; PBO con CSCV de 16 bloques; registro de pruebas en `data/backtest/trials.jsonl` (solo añadir; Postgres en la Fase 2) con identificador por parámetros, sin fechas; **una pausa por drawdown del 15 % deja la simulación en efectivo hasta el final**; una variante ±20 % «colapsa» si su Sharpe es menor que la mitad del de la base o ≤ 0; la meta de volatilidad se da por cumplida entre 8 y 12 %; las carteras de comparación se rebalancean al cierre del último día del mes.
- **Alternativas**: reactivar tras un mes de pausa (descarta: el doc pide intervención humana); Sharpe sin tipo libre de riesgo (descarta: infla el resultado).
- **Consecuencias**: `python -m fund.backtest` (≈ 2 min, 18 configuraciones en paralelo) escribe `docs/backtest/informe.md`.

### D-0012 · 2026-10-21 · Redondeo final del motor de riesgo hacia abajo
- **Contexto**: E-0008. El redondeo al más cercano podía dejar un grupo o activo 0,0001 % por encima de su tope y el motor se vetaba.
- **Decisión**: `_finalize` redondea cada peso hacia abajo a 1e-6 y el sobrante va a BIL, nunca a una posición. Sustituye el comportamiento anterior (polvo a la posición mayor). Solo un residuo ≤ 1e-9 (ruido de coma flotante, del orden de 1e-16) se suma a la posición mayor.
- **Alternativas**: tolerancia de 1e-5 en la comprobación final (descarta: deja pasar excesos sobre un límite duro); repartir por mayores restos (descarta: no garantiza los topes de grupo).
- **Consecuencias**: puede aparecer un BIL de < 0,001 %; la ejecución de la Fase 2 debe ignorar órdenes por debajo de un mínimo.

### D-0013 · 2026-10-22 · Tope de Kelly con 126 días
- **Contexto**: observación de la Fase 1c (con 252 días, el 30-06-2009 la cartera quedaba casi toda en BIL) y backtest 1d.
- **Decisión**: Ego elige `kelly_days: 126`. En el backtest 2008–hoy: Sharpe 0,74 frente a 0,65, drawdown máximo −9,6 % frente a −14,2 %; el walk-forward la eligió 17 de 19 años. La prueba ya estaba en el registro (cuenta en el DSR).
- **Alternativas**: mantener 252 (descarta: más lento tras las crisis y peor en todas las métricas); 504 (descarta: Sharpe 0,60).
- **Consecuencias**: `config/risk.yaml` cambia; nuevo backtest; las variantes de diagnóstico de Kelly pasan a ser 252 y 504.

### D-0014 · 2026-10-22 · La volatilidad del 10 % es un techo
- **Contexto**: el backtest da 7,3 % de volatilidad anual; los topes de Kelly y CVaR frenan la exposición y el escalado por volatilidad nunca sube (sin apalancamiento).
- **Decisión**: Ego acepta la volatilidad menor: la meta de docs/00 pasa de «≈ 10 %» a «≤ 10 %» y el informe la da por cumplida si no supera el 12 %.
- **Alternativas**: relajar Kelly o CVaR para acercarla al 10 % (descarta: más riesgo, contra «el dinero primero»).
- **Consecuencias**: docs/00 y la comprobación de metas del informe cambian.

### D-0015 · 2026-10-22 · Regla HRP frente a paridad simple con márgenes
- **Contexto**: revisión final de la 1d: la regla de docs/01 se decidía por 0,1 puntos de drawdown y por una rotación causada sobre todo por el motor de riesgo, no por el método de pesos.
- **Decisión**: Ego pide aplicar la regla tal cual; se aplica midiendo bien: HRP se queda solo si mejora el drawdown en más de 0,5 puntos o la estabilidad de la propuesta mensual de la estrategia (cambio medio, antes del riesgo) en más de un 10 %. Resultado con Kelly 126: HRP −9,6 % frente a −11,2 % → **se queda HRP**; `config/strategy.yaml` no cambia.
- **Alternativas**: comparación estricta sin márgenes (descarta: decide por ruido).
- **Consecuencias**: `choose_weighting` y el informe muestran la estabilidad de la propuesta.

### D-0016 · 2026-10-22 · Cómo se presenta el PBO
- **Contexto**: con la base en Kelly 126, el PBO del vecindario ±20 % sale 0,82: las 16 candidatas tienen rentabilidades con correlación ≈ 0,97 y Sharpe entre 0,69 y 0,74 (salvo top_n+20 %: 0,55); en CSCV, elegir entre gemelas es azar y da un PBO alto sin sobreajuste. El PBO de la elección realmente hecha (Kelly 126 entre las 18 del 2026-10-21) fue 0,14.
- **Decisión**: Ego elige mostrar los dos en el informe, cada uno explicado; la meta figura como no cumplida para el vecindario. Se reevalúa en la Fase 6 (criterio de paso a real, docs/05).
- **Alternativas**: dejar solo el 0,82 (descarta: mide algo que no decidimos); ampliar variantes hoy (aplazado: más pruebas en el DSR y no lo exige la Fase 1).
- **Consecuencias**: nota fija en el informe; pendiente para la Fase 6 un conjunto de variantes realmente distintas.

### D-0017 · 2026-10-22 · Oficina: estilo Office Set y oficina básica adelantada
- **Contexto**: Ego quería ver la oficina antes de la Fase 4. Comparó la isométrica oscura del plan con un estilo cenital tipo Munder Difflin y luego eligió el aspecto del Pixel Art Office Set (Tarakan4ik, GraphicRiver), «un poco oscura, no demasiado».
- **Decisión**: Ego compra el paquete (licencia Regular de Envato, 5 $: un producto final, sin cobrar a los usuarios; permite modificarlo y crear derivados; prohíbe redistribuirlo). Originales en `data/assets/office-set/` (fuera de git); solo las piezas usadas entran al repo, que es privado; animaciones propias derivadas como copias. Escena atenuada ~30 %. La oficina básica (estratega, riesgo, operaciones, pared del NAV) se adelanta a la sub-fase 2d; la Fase 4 la completa.
- **Alternativas**: isométrica oscura propia (descarta: no le gustó); cenital LimeZu (descarta: Ego prefirió el Office Set).
- **Consecuencias**: docs/06, docs/08 y docs/11 §5 actualizados. Si el repo se hiciera público, habría que sacar los dibujos. Cobrar por ver el panel exigiría la licencia Extended.

### D-0018 · 2026-10-22 · Postgres y Redis en Docker en el VPS
- **Contexto**: la Fase 2 necesita Postgres y Redis; el portátil no tiene Docker (D-0008).
- **Decisión**: Ego los quiere en Docker en su servidor, dentro del Compose del fondo (sin puertos públicos y sin tocar Adjudicado). Los tests de Postgres (marcador `pg`) corren en GitHub Actions contra un Postgres de servicio; en local, contra la base `fund_test` del VPS por un túnel SSH. Ego aprueba `psycopg[binary]==3.3.6` (`docs/seguridad/dependencias-fase-2.md`).
- **Alternativas**: Docker Desktop en el portátil (descarta: Ego prefiere el servidor); SQLite para tests (descarta: otro dialecto, falsa seguridad).
- **Consecuencias**: en CI falta `DATABASE_URL` → la ejecución falla, no se salta.

### D-0019 · 2026-10-22 · Orden mínima
- **Contexto**: el backtest mostró miles de retoques diarios diminutos del motor de riesgo (D-0012, rotación 7,95).
- **Decisión**: no se envía un cambio menor que una acción ni que el 0,25 % del valor de la cartera; cerrar una posición siempre se envía. Compras en acciones enteras y nunca por encima del efectivo tras las ventas.
- **Alternativas**: banda solo en la estrategia (descarta: no cubre los retoques del riesgo).
- **Consecuencias**: el plan de órdenes informa de cada cambio no enviado y su motivo.

### D-0020 · 2026-10-22 · Primer ciclo de una cuenta nueva
- **Contexto**: el rebalanceo es mensual; una cuenta nueva a mitad de mes se quedaría toda en BIL hasta el último día del mes.
- **Decisión**: el ciclo diario pide propuesta a la estrategia el último día de cada mes **y** cuando el libro mayor aún no tiene ninguna propuesta. La tomó Claude dentro del encargo de Ego de ejecutar la Fase 2 «directamente»; se le informa y puede revertirla. Primer uso real el 2026-10-22: SPY 30 %, DBC 27,3 %, QQQ 20 %, BIL 19 %, EEM 3,7 %; cinco compras ejecutadas y conciliadas en la cuenta paper.
- **Alternativas**: esperar al fin de mes (descarta: días sin invertir sin motivo).
- **Consecuencias**: la propuesta del primer día usa meses cerrados, igual que la de fin de mes.

### D-0021 · 2026-10-22 · Tipos del panel escritos a mano (por ahora)
- **Contexto**: `CLAUDE.md` pide generar los tipos de la web desde OpenAPI, pero la API de solo lectura no publica esquema (no anunciar la tecnología, `docs/seguridad`) y sus respuestas aún no son modelos Pydantic.
- **Decisión**: los tipos viven en `web/src/api/types.ts` y cada respuesta se comprueba al llegar (`web/src/api/parse.ts`): si la forma no cuadra, el panel lo trata como "sin conexión" y no pinta datos dudosos. `npm run gen:api` espera a la 2e, cuando la API tenga modelos.
- **Alternativas**: publicar `/openapi.json` (descarta: enseña la tecnología); generar desde un esquema exportado en local (descarta por ahora: hoy sería `Record<string, any>`, no aporta).
- **Consecuencias**: un cambio en la API exige tocar `types.ts` y `parse.ts`; las pruebas de `parse.test.ts` lo cazan.

### D-0022 · 2026-10-22 · Resolución de la oficina: 960×540 con la baldosa del Office Set (sustituida por D-0023)
- **Contexto**: `docs/11` §5 fija 480×270 (o un múltiplo) con escalado entero. Las personas del Office Set miden ~83 px y la baldosa 44×22: a 480×270 una persona ocupa un tercio de la altura y no caben las salas.
- **Decisión**: base 960×540 (el doble de 480×270), baldosa 44×22 tal cual, escalado entero desde 960 px de ancho; por debajo de 960 px la oficina se encoge (escalado fraccional) para verse entera. La tomó Claude durante la 2d; Ego la confirmó y después quedó sustituida por D-0023 (590×520, la escena del autor).
- **Alternativas**: reducir los dibujos a la mitad (descarta: destroza el pixel art); recortar la vista y desplazar con el ratón (descarta en la 2d: esconde salas; llega con la cámara de la Fase 4).
- **Consecuencias**: entre 400 y 960 px de ancho la oficina se ve algo menos nítida; en pantallas de escritorio, nítida a ×1.

### D-0023 · 2026-10-22 · La oficina es la escena de muestra del autor
- **Contexto**: Ego quiere una oficina viva y ordenada como la imagen de muestra del Office Set (cubículos, mamparas, documentos, sofás, el gato), con solo los agentes que existen hoy.
- **Decisión**: se reconstruye `PreviewImage.psd` pieza a pieza (posiciones y orden del autor) con `web/scripts/extract-office-scene.mjs`. Lienzo 590×520 (el área de la oficina en la muestra), escalado entero desde 590 px y fraccional por debajo (sustituye la base 960×540 de D-0022). Agentes: Quant (castaño, cubículo), Riesgo (canoso), Operaciones (pelirrojo); los puestos de la Fase 3 quedan vacíos con placa gris («ANÁLISIS · FASE 3», «DEBATE · FASE 3», «GESTOR · FASE 3»). Aprobado por Ego.
- **Alternativas**: componer una oficina propia con las piezas sueltas (descarta: Ego vio errores de montaje; la del autor ya es correcta).
- **Consecuencias**: cambiar la distribución es cambiar el generador; las rutas a pie (`ROUTES` en `scene.ts`) siguen los pasillos de esta escena.

### D-0024 · 2026-10-22 · Eventos reales a ritmo humano y vida ambiental
- **Contexto**: el motor hace un ciclo en 1-2 s; la oficina saltaba al estado final y parecía quieta.
- **Decisión**: los eventos recientes (menos de 2 min) se reproducen en orden, uno tras otro, con una pausa por tipo (`holdFor`: 1,5 s por paso; una entrega, lo que dura ir y volver a pie). No se añade ni se inventa ningún evento. Ego aprueba además vida ambiental que no es trabajo del fondo: el gato se despereza a ratos, el reloj marca la hora de Nueva York y la luz sigue la hora.
- **Alternativas**: mostrar solo el estado final (descarta: no se ve nada); animar a los agentes sin eventos (descarta: regla 3 de docs/11 §6).
- **Consecuencias**: lo que se ve en la oficina va unos segundos por detrás del motor; el panel (números y registro) sigue en tiempo real.

### D-0025 · 2026-10-22 · Vida humana mientras un agente espera
- **Contexto**: Ego quiere que, cuando un agente no está trabajando, haga cosas de persona al azar (girarse en la silla, ir a por café, sentarse en el sofá).
- **Decisión**: solo en estado «En espera», cada 15-50 s y al azar, cada agente hace algo que sus dibujos permiten: Quant se estira o va al sofá a leer con su portátil; Riesgo se estira o va a por café al rincón de los armarios; Operaciones se gira en la silla, se estira o toma un sorbo de café (no tiene dibujo de pie). Nunca parece trabajo: sin teclear ni pantalla encendida, y la etiqueta sigue diciendo «En espera» (el tooltip añade qué hace). Cualquier evento real lo interrumpe al momento y el agente vuelve a su sitio. Amplía la regla 3 de docs/11 §6 por decisión de Ego.
- **Alternativas**: quietos al esperar (descarta: Ego la ve abandonada).
- **Consecuencias**: `web/src/office/idle.ts` define qué puede hacer cada uno; añadir conductas exige dibujos del mismo personaje.

### D-0026 · 2026-10-22 · Panel denso tipo centro de mando
- **Contexto**: Ego aprobó la oficina pero no el panel; quiere mucha información en una pantalla, con la oficina en el hueco central grande (memoria «panel denso»). Pidió que se construyera sin preguntas y verlo terminado.
- **Decisión**: siete indicadores con mini-gráfico o anillo (valor con línea de 30 días, P&L con barras de 12 días, anual con barras fondo/60-40, exposición y drawdown con anillo y marca en −10 %, órdenes de hoy con barra apilada, semáforo de cuatro luces: motor, riesgo, ciclo, fondo); fila central de tres columnas (equipo + últimos ciclos | oficina | reparto en anillo + registro); abajo NAV contra 60/40, universo con barra de peso objetivo y marca del peso actual, actividad del motor por día (14 días) y órdenes. Todo sale de la API actual; no hay datos inventados. Paleta del anillo validada para daltonismo sobre `--panel`. Pendiente de la revisión de Ego.
- **Alternativas**: escalar la oficina en fraccional para llenar el hueco central (descarta: D-0023 lo reserva para anchos menores de 590 px; se le propone a Ego).
- **Consecuencias**: docs/11 §2 describe la nueva estructura; `web/src/panel/insights.ts` concentra los cálculos derivados con sus pruebas.

### D-0027 · 2026-10-22 · Solo precio oficial de cierre
- **Contexto**: la investigación de tokenización avisa de precios en cadena que llegan tarde y de la negociación 24/7 que prepara NYSE; un precio de sábado mal leído podría disparar o esconder un cortacircuitos. Propuesta B, aprobada por Ego.
- **Decisión**: `validate_bars` rechaza (`off_session`) cualquier barra que no sea el cierre de una sesión regular de NYSE: fin de semana, festivo o con hora. Solo se juzga desde el inicio de la ventana pedida hasta hoy.
- **Alternativas**: aceptar precios de fin de semana y usar el último (descarta: mezcla mercados con liquidez distinta).
- **Consecuencias**: una fuente que empiece a publicar precios 24/7 o tokenizados para el mismo ticker para el ciclo hasta que se corrija.

### D-0028 · 2026-10-22 · Libro mayor a prueba de manipulación
- **Contexto**: propuesta A de la investigación de tokenización (la idea de una cadena de bloques, sin cadena de bloques), aprobada por Ego. Refuerza la trazabilidad de docs/00.
- **Decisión**: migración `0004_audit_chain.sql`. Un disparador encadena cada fila nueva de las tablas de registro con SHA-256 en `audit_chain`, que es de solo inserción. Las filas anteriores entran en la cadena al migrar. `fund.ledger.chain` la recalcula en Python. Los ciclos diario, de envío y de reintento la comprueban antes de operar: si está rota, emiten `risk.breaker` con nivel `ledger` y no se envía ninguna orden, tampoco la salida a efectivo (falla cerrado). El ciclo diario guarda la huella final como `seal` en `cycle.finished`. Las filas se pasan a texto en UTC para que la zona horaria de la sesión no cambie la huella. No se instala nada: `sha256` viene con Postgres y `hashlib` con Python.
- **Alternativas**: comprobar solo en la API o una vez a la semana (descarta: tiene que parar órdenes); dejar pasar la salida a efectivo (descarta: un libro alterado no es fiable ni para eso; el cortacircuitos de −15 % ya actúa en el ciclo diario).
- **Consecuencias**: cambiar una fila a mano, aunque sea para corregirla, para el fondo. Las correcciones siguen siendo filas nuevas. Si hiciera falta reconstruir la cadena, sería una decisión de Ego con copia previa.

### D-0029 · 2026-10-22 · Qué hace el fondo con la tokenización
- **Contexto**: análisis de la investigación de Ego (`docs/investigacion/2026-10-22-tokenizacion-propuestas.md`). Ego aprueba todas las propuestas.
- **Decisión**: (C) el Analista Macro vigilará las monedas estables en la Fase 3, solo para reducir riesgo y con revisión de fallos de la fuente de datos; (D) BIL se queda, salvo que el bróker ofrezca un fondo monetario tokenizado en la misma cuenta; (E) no se añaden ETF temáticos. Prohibiciones escritas en docs/00: no tokenizar el fondo para terceros, no comprar acciones tokenizadas que sean pagarés de un tercero, no usar monedas estables como liquidez, no operar en DeFi y no negociar 24/7.
- **Alternativas**: invertir en el tema (descarta: ya está en SPY y sube la volatilidad).
- **Consecuencias**: docs/09 #12 queda cerrada; volver a abrirla exige una decisión nueva.

### D-0030 · 2026-10-23 · Desplegar en el VPS antes del login, tras una puerta con contraseña
- **Contexto**: Ego quiere ver en vivo el fondo completo antes de terminar la 2e. Caddy 2.6.2 (Ubuntu, 2022) llevaba años sin arreglos de seguridad.
- **Decisión**: (1) Caddy pasa a 2.11.7 desde el repositorio oficial firmado (clave 6576 0C51 EDEA 2017 CEA2 CA15 155B 6D79 CA56 EA34), fijado para que de esa fuente solo se instale `caddy`; se mantiene `admin off`. Copias en `/root/respaldo-caddy-2026-10-23/` (Caddyfile, binario y .deb 2.6.2). (2) esgosgroup.tech sirve el panel desde `/srv/egos-pixel-fund-web` y pasa solo `/api/*` al motor (127.0.0.1:8100), todo tras `basic_auth` (usuario `ego`; contraseña generada en el servidor, en `/root/panel-egos-acceso.txt`, que nunca pasa por el chat). (3) El compose añade `scheduler` (misma imagen, `python -m fund.scheduler`) y las rutas `CONFIG_DIR=/fund/config` (solo lectura) y `DATA_DIR=/fund/data` (volumen `funddata`); la `DATABASE_URL` se arma en el compose a partir de `POSTGRES_PASSWORD`. Se adelanta así parte de la 2f; la prueba de 10 días cuenta desde que la API y los ciclos funcionen con las claves.
- **Alternativas**: solo por túnel SSH (descarta Ego: quiere verlo desde cualquier sitio); público sin contraseña (descarta: expone la cartera); esperar a la 2e.
- **Consecuencias**: los ciclos ya no deben lanzarse desde el PC local, o se duplicarían. `basic_auth` fue provisional: el 2026-10-23 se retiró al funcionar el login de la 2e, y se borró `/root/panel-egos-acceso.txt`. Cada actualización del panel exige copiar `web/dist` a `/srv/egos-pixel-fund-web`.

### D-0031 · 2026-10-23 · La oficina se generará con Blender (3D → pixel art)
- **Contexto**: Ego quiere la oficina más grande en el panel sin píxeles irregulares. Prueba del 2026-10-23 (`docs/diseno/prueba-blender/`): el mismo puesto del Office Set frente a uno modelado en Blender 5.2.2 LTS y renderizado en isométrico 2:1, a 1x y a 3x nativo.
- **Decisión**: la oficina se modela en Blender y se renderiza a pixel art (cámara ortográfica a 60°/45°, sin suavizado, tonos planos por cara, contorno de 1 px) directamente al tamaño de cada pantalla, en vez de ampliar dibujos. Los guiones viven en el repo; Blender se usa en portátil (`C:\Users\lramirez\Tools\blender-5.2.2-windows-x64`), lanzado con `--factory-startup --disable-autoexec`, sin complementos ni acceso a internet, y solo abre archivos propios. Sustituye a D-0023: Ego la aprobó el 2026-10-23 («ya diseñamos una oficina con Blender, ¿para qué seguimos necesitando el Office Set?») y el Office Set se retiró del repositorio y del servidor.
- **Alternativas**: ampliar el Office Set por enteros (descarta Ego: prefiere más vida y libertad); escalado fraccional (píxeles irregulares).
- **Consecuencias**: hay que modelar muebles y personajes y generar sus animaciones como hojas de sprites. El estilo se separa del paquete dibujado a mano; la paleta sigue la dirección aprobada (clara, algo atenuada).

### D-0032 · 2026-10-23 · Laboratorio de corto plazo, aparte y solo en práctica
- **Contexto**: Ego quiere explorar operaciones de corto plazo («que generan dinero inmediato»). El fondo no las hace por diseño (docs/00) y la mayoría de quien opera a corto plazo pierde.
- **Decisión**: un laboratorio aislado (`fund.lab`, docs/12) con una segunda cuenta de práctica de Alpaca, sin modo real, con su propio riesgo (1 % por operación, máximo 4 posiciones, −3 % diario, pausa a −15 %), su libro encadenado, dos estrategias de 1 a 10 días (RSI-2 y ruptura de 20 días) validadas con la misma prueba histórica que el fondo, y una sala propia en la oficina con el rótulo FICTICIO. El núcleo del fondo no lo importa. Se ejecuta después de la 2e y la 2f; el bot de Telegram queda para el final.
- **Alternativas**: dentro del fondo (descarta: mezcla riesgos y cuentas); intradía desde el principio (descarta para v1: exige datos por minuto y costes mayores, y no se puede validar con la historia que tenemos).
- **Consecuencias**: Ego debe crear la segunda cuenta de práctica y poner sus claves en `.env`. El paso a dinero real queda fuera; exigiría otra decisión con al menos 6 meses de resultados.

### D-0033 · 2026-10-23 · Laboratorio construido en el sótano, con estos ajustes al plan
- **Contexto**: Ego pidió construir el laboratorio ya (durante la prueba de 10 días) y en el **sótano** del edificio, con cambio de planta, zoom y desplazamiento en el panel.
- **Decisión**: (1) sótano propio en Blender (`art/oficina/sotano.py`) y exportador por plantas; (2) el ciclo `close` va a las 16:45 NY, tras el ciclo diario del fondo, para leer sus cierres oficiales; (3) el laboratorio tiene su propio registro de pruebas (`data/backtest/lab-trials.jsonl`) para no contaminar el DSR del fondo; (4) en la prueba histórica la pausa por −15 % se reanuda a las 20 sesiones (en vivo espera a Ego), y el informe lista cada pausa; (5) la prueba histórica ejecuta al cierre siguiente; en práctica, a la apertura siguiente (`opg`).
- **Alternativas**: pausa permanente en la simulación (descarta: midió 11 años de efectivo tras 2015); registro compartido con el fondo (descarta: falsea ambos DSR).
- **Consecuencias**: primer informe 2008–2026: 2,4 % anual, peor caída −33,8 %, DSR 0,65, PBO 0,44: **no supera** los criterios de docs/12; sirve para experimentar en práctica, no para dinero real. La migración 0005 se aplicará sola en la base real con el próximo despliegue del motor.

### D-0034 · 2026-10-23 · Edificio de tres plantas: escaleras alineadas, bóveda y su guardián
- **Contexto**: Ego pide coherencia física (el sótano debajo de la oficina, la escalera en el mismo sitio en las dos plantas, clic en la escalera para cambiar de planta) y una tercera planta, la **bóveda**, que represente dónde está el dinero, vigilada por un guardián inspirado en su personaje favorito (Satoru Gojo) con al menos 100 acciones aleatorias sin IA.
- **Decisión**: (1) las tres plantas comparten huella (13 × 11 m) y paredes; la escalera oficina-sótano va **delante del Gestor, en horizontal** (\`muebles.STAIRWELL\`), con la alfombra crema acortada; la del sótano a la bóveda va en la esquina delantera derecha (\`VAULT_STAIRWELL\`); arriba solo se modela una boca poco profunda (el edificio cortado no tiene fachada que tape un pozo). (2) La bóveda es **simbólica** (el dinero real está en el bróker): seis pedestales con lingotes en proporción al valor real de cada posición, fajos por el efectivo y el total en la pared. (3) El guardián es un **modelo propio** inspirado en el personaje (pelo blanco de punta, venda, uniforme oscuro) y sus **106 acciones** usan **frases escritas en su estilo, no copiadas del anime** (derechos de autor), salvo el dicho budista «en el cielo y en la tierra, solo yo soy el honrado»; las imágenes que pasó Ego fueron solo referencia.
- **Alternativas**: pozo de escalera profundo (descarta: asoma por debajo del edificio cortado); frases literales del anime (descarta: derechos); IA conversacional para el guardián (descarta Ego: sin IA).
- **Consecuencias**: cada cambio de muebles exige reexportar las plantas (\`exportar.py -- web <planta>\`); objetos largos se exportan en tramos (E-0021).

### D-0035 · 2026-10-23 · Telegram: resumen diario visual y avisos, bot que solo envía
- **Contexto**: último punto de la 2e. Ego quiere algo visual y práctico que entienda cualquier lector, sin tecnicismos, y pidió no hacerle preguntas.
- **Decisión**: (1) **Resumen diario** tras el ciclo de las 16:30 NY, siempre, con semáforo (🟢 en orden, 🟡 atento, 🟠 en pausa, 🔴 no ha operado), valor, resultado de hoy y desde el inicio, distancia al máximo con los umbrales −10 %/−15 %, una barra por inversión con **nombres llanos** en vez de tickers, compras y ventas del día con su estado, qué pasa mañana y los 8 primeros caracteres del sello `seal` (D-0028). (2) **Aviso de compras y ventas** tras la apertura o el reintento, solo si se enviaron órdenes. (3) **Avisos** si un envío falla, si salta un freno (`risk.breaker`) o si un trabajo no arranca; cada uno dice qué pasó, que el dinero está quieto y qué hacer. (4) El bot **solo envía** al chat configurado; no lee ni obedece mensajes (`chat` es una consulta manual para averiguar el id). (5) Sin dependencias nuevas: `httpx`, ya aprobado. El token va en la URL, así que los registros de httpx se limitan a WARNING y los fallos imprimen solo el tipo de error. (6) Telegram nunca cambia el resultado de un trabajo: todo error al avisar se traga e imprime solo su tipo. (7) Apagado salvo que `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID` estén en `.env`; el token se valida por forma sin repetirlo en el error.
- **Alternativas**: imagen con gráfico (`sendPhoto`) — descartada: necesitaría una librería de gráficos nueva; las barras de texto bastan. Bot con órdenes (`/pausar`) — descartada: un canal más con efectos; PAUSAR ya está en el panel con contraseña.
- **Consecuencias**: el silencio también informa (si un día de mercado no llega el resumen, algo se ha parado). El laboratorio aún no envía mensajes; se añadirá cuando se encienda.

### D-0036 · 2026-10-23 · Laboratorio: revisión final de cada lista de órdenes
- **Contexto**: Ego pidió aprovechar para el sótano lo útil del repo `trader-skill` (MIT). Un agente lo revisó: no trae estrategias ni pruebas históricas; su «Risk Manager» repasa las órdenes como si ya se hubieran ejecutado. Su «Order Executor» deja que la IA envíe órdenes y choca con nuestras reglas: no se instala.
- **Decisión**: segunda barrera en `fund.lab.review`, escrita aquí desde cero (solo la idea; nada copiado). Corre en `run_open` después de las señales y del tamaño, y antes del bróker. Las órdenes paradas quedan en el evento `lab.blocked` con su motivo. Las ventas van primero y su dinero cuenta para las compras de la misma apertura. Una orden ya apuntada hoy no se repite (nuevo `orders_on(day)` del libro del laboratorio).
- **Alternativas**: confiar solo en el bróker para rechazar duplicados (descartada: depende de un tercero); instalar el plugin (descartada: daría a la IA acceso a órdenes).
- **Consecuencias**: no cambia la estrategia, así que no cuenta como variante en el DSR. Los límites siguen siendo los de `fund.lab.risk`.

### D-0037 · 2026-10-23 · Sala de Polymarket: aparte, solo simulación, con puerta propia en el sótano
- **Contexto**: Ego quiere explorar Polymarket (apuestas sobre sucesos) y copiar a apostadores famosos, sin arriesgar dinero real hasta que esté probado, y sin cambiar ninguna regla del fondo ni del laboratorio.
- **Decisión**: sala separada (`fund.polymarket`, docs/13): solo lee datos públicos, sin cartera ni claves; cinco estrategias con monedero ficticio de 1 000 $ cada una (copia de los mejores, arbitraje, diferencia amplia, impulso, desequilibrio); las cuatro últimas son ideas de `polymarket-skills` (sin licencia: solo ideas, nada copiado). En la oficina, una **puerta en la pared del fondo del sótano** (izquierda, donde estaba el ventanuco) lleva a una escena propia con marcador, tablón de copiados, analista y tira de apuestas (diseño en docs/13 «Cómo se ve»).
- **Alternativas**: sala en la esquina delantera derecha del sótano o partir el laboratorio (descartadas por Ego en favor de la puerta); instalar el repositorio tal cual (descartada: sin licencia y apuesta con dinero real).
- **Consecuencias**: el VPS está en EE. UU., donde Polymarket no deja apostar; para leer no importa. Cualquier paso a dinero real exige regla de oro y decisión de Ego.

### D-0038 · 2026-10-23 · Polymarket: ajustes tras el primer día en vivo
- **Contexto**: primeras horas de la sala en el VPS. La copia no copiaba nada, impulso perdía sobre todo en comisiones y apostaba casi solo en partidos.
- **Decisión** (aprobada por Ego): (1) **copia**: solo apostadores que han apostado en los últimos 3 días (la mitad de los elegidos llevaba días o meses parados) y preguntas de hasta 1 año (antes 90 días); se mantiene no copiar preguntas que se cierran en menos de 2 h; (2) **impulso**: nunca partidos ni esports, según la marca del propio Polymarket (`gameId`, `sportsMarketType`, `gameStartTime`); (3) **desequilibrio**: sin cambios unas semanas para tener datos; (4) las apuestas abiertas se valoran a precio de mercado (cada vuelta apunta el valor de cada monedero en `pm.round`).
- **Alternativas**: retirar impulso y desequilibrio ya (descartada: un día y 17 cerradas no bastan); copiar también partidos a punto de empezar (descartada: llegar 5 min tarde sale caro y no enseña nada).
- **Consecuencias**: las reglas de copia e impulso cambiaron el primer día; los resultados anteriores al cambio quedan en el libro y se leerán aparte.

### D-0039 · 2026-10-23 · Panel por salas y despachos de las estrategias
- **Contexto**: Ego quiere que el botón de cada planta muestre en todo el panel solo la información de esa área, y ver a cada estrategia como una persona con su propio espacio.
- **Decisión**: (1) cada bloque del panel pertenece a una sala (`data-room`: fondo, lab, polymarket); Planta muestra el fondo, Sótano el laboratorio, Polymarket su página propia (indicadores, estrategias, copiados, registro en llano, resueltas, historial por estrategia y apuestas abiertas con el lado elegido) y la Bóveda, de momento, el fondo; el registro de cada sala solo muestra sus eventos; (2) en la sala de Polymarket, **cinco personajes**, uno por estrategia (solo visual: un único programa ejecuta las cinco), cada uno en su **despacho de cristal** con un solo estilo sobrio y un objeto propio (corcho, balanza, regla, flecha, balancín); (3) los lados de cada pregunta se guardan en una tabla nueva `pm_markets` (migración 0007) en vez de una columna, porque cambiar `pm_bets` rompería la cadena de huellas de las filas ya encadenadas.
- **Alternativas**: un solo analista (descartada por Ego: la sala se veía vacía); cubículos de colores (probados por un agente y descartados por Ego: demasiados colores).
- **Consecuencias**: la Bóveda con el dinero de los tres queda para más adelante; el laboratorio tendrá su página cuando se encienda.

### D-0040 · 2026-10-24 · Polymarket en español y apuesta por apuesta
- **Contexto**: Ego quiere ver en su panel, en español, cada apuesta resuelta (quién se copió, cuánto se puso, cuánto se cobró) y cada abierta (cuánto cobraría si acierta). Los títulos de Polymarket llegan en inglés.
- **Decisión**: (1) traductor por reglas en `fund.polymarket.spanish`: reconoce las formas de pregunta conocidas (ganar el Mundial o el Balón de Oro, elecciones, precios de Bitcoin, partidos, hándicaps, fechas, «Yes/No»…) y, si no reconoce una, deja el original; el original se ve siempre al pasar el ratón; (2) la API añade `title_es`, `side_es`, `who` (nombre público del copiado; sin nombre, nada), y en las resueltas `cost` (puesto, comisión incluida) y `paid` (cobrado); `copied` añade `name`; (3) el panel muestra «Apuestas resueltas» como tabla junto al historial y «Apuestas abiertas» a todo el ancho, con desplazamiento interior; cada gráfica lleva una línea «Cómo leerla».
- **Alternativas**: traducir con IA (descartada por ahora: no hay modelo conectado hasta la Fase 3, tiene coste y una IA podría inventar); dejar los títulos en inglés (descartada por Ego).
- **Consecuencias**: con el tiempo aparecerán formas nuevas sin traducir; se añaden reglas cuando se vean (unas 66 de 73 se traducen hoy).

### D-0041 · 2026-10-24 · Pestañas Operaciones, Historial, Riesgo y Configuración
- **Contexto**: Ego vio que casi todos los botones de la barra no hacían nada y no entendía las gráficas; pidió llenar las pestañas usando lo que tenga valor de Vibe-Trading y TradingAgents.
- **Decisión**: cuatro páginas con datos reales (plan `docs/superpowers/plans/2026-10-24-pestanas-panel.md`, contenido en docs/11 §1). De **Vibe-Trading** (MIT) se toman tres ideas de gráfica: abanico de caminos (remuestreo de días reales, 2000 caminos, semilla fija), peor caída en el tiempo y mapa de meses; de **TradingAgents** (Apache-2.0), contar la decisión de riesgo paso a paso. No se copia código ni se instala nada de ellos: todo se dibuja con SVG propio y los números los calcula el motor (`fund/api/tabs.py`). Configuración es de solo lectura y nunca muestra claves (docs/09 sigue pendiente para meter claves desde la web). En Operaciones se muestra el importe y no el «ahorro» frente al límite, porque el límite se pone a propósito por encima del mercado y ese ahorro engañaría.
- **Alternativas**: incrustar el frontend de Vibe-Trading (descartada: React y ECharts, otra base y mucho peso); librería de gráficas (descartada: pide revisión de seguridad y no hace falta); la pantalla tipo Bloomberg de la promoción (no existe: es un montaje con datos de ejemplo).
- **Consecuencias**: el abanico enseña lo que esta cartera hizo en los dos últimos años, muy alcistas; se avisa en la página de que no es una predicción.

### D-0042 · 2026-10-25 · Ajuste conservador en Polymarket: solo favoritos y alta probabilidad
- **Contexto**: Impulso (−145 $), Desequilibrio (−96 $) y Diferencia amplia (−75 $) perdían dinero en simulación. La investigación cuantitativa (y repositorios de referencia como Firecrawl clonado en `reference/firecrawl`) muestra que el 80 %+ del público pierde comprando contratos baratos ("Yes bias" y "Favorite-longshot bias"). Ego instruye: no tocar las ganadoras (Copia +11 $ y Arbitraje +0,18 $) y ajustar las tres perdedoras para priorizar "no perder" y jugar solo a lo seguro.
- **Decisión**:
  1. `momentum`: banda de precios restringida a `(0.75, 0.93)` (solo favoritos consolidados que confirman con volumen; cero apuestas especulativas de baja probabilidad). Salida por objetivo/stop en 0.08.
  2. `imbalance`: restringido a favoritos (`precio >= 0.80`) con liquidez profunda (`>= 25 000 $`). Solo entra si un favorito indiscutible tiene un muro de apoyo de compras 3x.
  3. `spread`: virtual bid limitado a favoritos (`precio >= 0.80`) con alta liquidez (`>= 30 000 $`). Captura descuentos cuando alguien malvende un ganador.
  4. `copy` y `arb` quedan intactas al 100 %.
- **Alternativas**: seguir apostando en rangos amplios (0.15 a 0.85); descartada por quema continua de capital. Apagar del todo las tres; descartada por Ego para probar el enfoque de alta probabilidad.
- **Consecuencias**: menor número de apuestas por día en esas tres estrategias, pero con tasa de acierto significativamente más alta y protección de capital.

### D-0043 · 2026-10-25 · Laboratorio: Time Machine Monte Carlo y nuevas estrategias
- **Contexto**: Para explorar operaciones de corto plazo e intradía sin arriesgar capital real del fondo ni interferir con la cartera oficial (docs/12), se analizaron los repositorios `Jakeschincariol/day-trader-skill` (MIT) y el ecosistema `github.com/topics/trade`.
- **Decisión** (aprobada por Ego):
  1. **Time Machine (`fund.lab.timemachine`)**: Se implementa un simulador Monte Carlo Bootstrap que recrea miles de caminos aleatorios sobre la distribución real de retornos del activo para calcular la probabilidad empírica de tocar objetivo vs stop antes de abrir la operación. Si la ventaja frente al punto de equilibrio (*break-even*) es inferior a 5 puntos porcentuales o la esperanza matemática es $\le 0$, se bloquea la orden por falta de ventaja estadística. Regla conservadora: el stop se evalúa primero en cada paso.
  2. **Estrategias adicionales en el Laboratorio (`fund.lab.strategies`)**:
     - `bull_flag`: bandera alcista tras impulso > 10 % y consolidación estrecha < 5 % en tendencia.
     - `reclaim_ma20`: recuperación al alza de la media móvil de 20 días sobre la media de 200 días.
  3. **Aislamiento absoluto**: Todo el código, simulación y datos residen en `fund.lab.*` y en la cuenta de práctica independiente de Alpaca. El motor del fondo (`fund.strategy`, `fund.risk`, etc.) no importa nada del laboratorio.
- **Alternativas**: Instalar paquetes externos pesados (descartada: solución en Python puro con numpy/pandas ya existentes); operar intradía con dinero real (descartada: docs/12 prohíbe dinero real en el laboratorio).
- **Consecuencias**: El laboratorio ahora cuenta con 4 estrategias de corto plazo y un validador Monte Carlo empírico para descartar operaciones mediocres antes del bróker de práctica.

### D-0044 · 2026-10-25 · Sala de Trading Cuantitativa en el Sótano (5 puestos y equipo completo)
- **Contexto**: Ego deseaba que el Laboratorio del Sótano luciera como una verdadera sala de trading e investigación cuantitativa, representando visualmente a cada operador de estrategia con su propio puesto de trabajo con monitores dobles en lugar de un único escritorio.
- **Decisión**:
  1. Se remodeló la sala en Blender (`art/oficina/sotano.py`) con 5 puestos ergonómicos de trading dentro del recinto de cristal verde, organizados en dos filas con pasillo central hacia la pizarra:
     - `lab`: Directora Cuántica / Mean Reversion (RSI-2 + IBS, bata blanca, moño pelirrojo, velas y oscilador).
     - `lab_time`: Auditor Estadístico Time Machine (Monte Carlo Bootstrap, bata blanca, corbata dorada, monitor de riesgo/gauge, situado entre la pizarra y la pantalla de PnL).
     - `lab_breakout`: Trader de Ruptura (Donchian 20d, bata blanca, corbata azul, velas y libro de profundidad).
     - `lab_flags`: Trader de Momentum (Bull Flag & compresión NR5, bata blanca, camisa rosa).
     - `lab_gap`: Trader Contrarian (Gap Down & Reclaim MA20, bata blanca, pelo largo rubio).
  2. Se ejecutó la exportación por capas (`exportar.py`) generando todos los sprites de mobiliario (`g_*`), poses de trabajo (`a_*`) y secuencias de caminata (`w_*`) en las 7 densidades de pantalla nativas (`d48` a `d96`).
  3. Se vincularon los 5 agentes en el frontend (`web/src/office/agents.ts`, `labels.ts`, `layout.ts`), animándolos dinámicamente según eventos reales del ciclo del laboratorio.
  4. Desplegado a producción en vivo en el VPS en `/srv/egos-pixel-fund-web`.
- **Alternativas**: Mantener un único agente con un escritorio vacío auxiliar (descartada: no representaba el ecosistema multi-estrategia cuantitativo ni la visión de Ego).
- **Consecuencias**: El edificio cuenta con 13 agentes visuales activos en total (3 en el fondo, 5 en el laboratorio del sótano, 5 en Polymarket). 176 tests web pasados.

### D-0045 · 2026-10-26 · Time Machine del laboratorio en modo sombra
- **Contexto**: D-0043 decía que la Time Machine bloqueaba las órdenes sin ventaja, pero en el código el interruptor estaba apagado y nadie lo encendía. Al revisarla salen tres límites: al sacar los días al azar se pierde el patrón que buscan las estrategias (mide la tendencia del ETF, no la señal); con stop y objetivo iguales exige acertar 55 de cada 100 en 10 sesiones, lo que bloquearía casi todo; y usa su propio stop (±2 ATR), no la salida real de cada estrategia.
- **Decisión** (Ego, 2026-10-26): modo sombra. En cada entrada el ciclo de apertura calcula el veredicto y lo anota como evento `lab.timemachine` `{ticker, strategy, verdict, edge, p_target, p_stop}`; nunca bloquea. Si el cálculo falla se anota `verdict: "error"` y la orden sigue su camino (las barreras de `fund.lab.risk` y `fund.lab.review` no cambian). En la oficina, el Auditor Time Machine (`lab_time`) se pone a trabajar con cada veredicto.
- **Plan**: tras unas 30 operaciones cerradas, comparar el resultado real de las que habría bloqueado con las que habría dejado pasar. Solo si las bloqueadas pierden claramente más, se corrige (stop y salida de cada estrategia, muestreo que respete el patrón) y se activa como filtro real, siempre en la cuenta de práctica. Ego decide cada paso.
- **Alternativas**: activarla ya (descartada: frenaría casi todo sin pruebas de que acierte); dejarla apagada (descartada: no aprenderíamos nada).
- **Consecuencias**: sustituye el punto 1 de D-0043. Desaparece el campo `validate_timemachine` de `LabDeps`.

### D-0046 · 2026-10-26 · Registro del sótano: cada operación con su resultado y lo abierto en vivo
- **Contexto**: Ego quiere ver en el sótano un registro entendible: cada operación con «Ganada» o «Perdida», cuánto y qué %, y lo que está abierto aunque el libro del laboratorio solo apunte las compras en el cierre de las 16:45.
- **Decisión**: (1) `ClosedTrade` guarda cantidad, precio de compra, de venta y fecha de entrada; `GET /api/lab/state` manda las 50 últimas cerradas con su %, un `summary` (ganadas, perdidas, resultado) de todas y la `history` del valor en cada cierre; (2) `open` pregunta al bróker en solo lectura por las compras ya ejecutadas y por el precio actual (`now`, `pnl`, `pct`), y `orders` lista las órdenes sin completar; (3) bajo la oficina del sótano: Operaciones, Historial y Abiertas, con una frase por cada orden que no se completó. Nada de esto escribe en el libro.
- **Alternativas**: apuntar las compras en el libro al consultarlas (descartada: la API es de solo lectura y el libro lo escribe solo el ciclo).
- **Consecuencias**: docs/12 actualizado; en producción desde el 2026-10-26 10:15 NY.

### D-0047 · 2026-10-26 · Panel nuevo estilo Nellavio con React, Recharts y Three.js
- **Contexto**: a Ego no le gusta el panel actual; quiere gráficos y tarjetas cuidadas como la plantilla Nellavio (MIT) y solo indicadores que entienda de un vistazo, distintos según el piso.
- **Decisión** (aprobada por Ego tras la revisión de su regla de oro): rehacer `web/` con React 19.3.0 + React-DOM + Recharts 3.10.1 (39 paquetes, todos MIT/ISC/BSD, 0 avisos en las versiones elegidas; los fallos graves de React 2025-2026 están en `react-server-dom-*`, que no se instala) y Three.js 0.186.1 (sin dependencias; su único aviso, CVE-2020-28496, se arregló en 0.125). Protecciones: versiones exactas, `npm audit` limpio en cada publicación, prohibido `dangerouslySetInnerHTML`, modelos 3D solo desde el propio servidor. Diseño aprobado en el boceto (`docs/diseno/panel-nuevo/boceto-panel.template.html`): menú lateral retráctil con Edificio, Planta, Sótano, Polymarket y Bóveda; arriba solo las tarjetas de indicadores con anillos; la oficina en un cuadro limpio sin título; debajo dos tarjetas de la misma altura con scroll propio; luego las gráficas. La portada «Edificio» muestra los indicadores conjuntos de las tres áreas.
- **Alternativas**: copiar el estilo con código propio sin librerías (recomendada por Claude; Ego prefirió React + Recharts); instalar Nellavio entero (descartada: Next.js y ~50 paquetes).
- **Consecuencias**: sustituye la composición de docs/11 cuando se construya; nueva fase con plan propio (writing-plans) en la próxima sesión. Construido el 2026-10-26 (`docs/superpowers/plans/2026-10-26-panel-nuevo.md`): React en `web/src/app/` como página principal; el panel anterior sigue en `/panel-anterior.html` hasta que Ego dé el visto bueno. Letra Outfit guardada en el propio servidor (OFL).

### D-0048 · 2026-10-26 · Edificio 3D según el plano arquitectónico
- **Contexto**: Ego quiere ver el edificio completo y cada piso desde cualquier ángulo con el ratón, como en el vídeo de otro fondo pixel (vista de edificio con pisos apilados y entrada a cada piso).
- **Decisión**: plano aprobado por Ego (`docs/diseno/panel-nuevo/plano-edificio.html`): planta ±0,00; laboratorio y Polymarket a −2,50, puerta con puerta; bóveda a −5,00; 2,50 m entre niveles. `art/oficina/edificio.py` monta los cuatro modelos de Blender en una escena (Polymarket en espejo, intercambiando X e Y, para que su puerta coincida con la del laboratorio), une cada piso en una malla y exporta un glTF. El boceto 3D (`visor-3d.template.html`, Three.js) muestra los pisos separados, giro y zoom con el ratón y entrada a cada piso; Ego lo aprobó como idea y pidió más calidad para la versión real (densidad nativa, contorno y tonos por bandas como el 2D, sombras, brillo neón, personajes animados).
- **Alternativas**: girar en 4 pasos de 90° con renders fijos (descartada: Ego quiere giro libre como el vídeo).
- **Consecuencias**: la oficina pasará de capas 2D (Phaser) a 3D; el glTF (10 MB) se genera, no se guarda en el repo. Construido el 2026-10-26 como página `/edificio.html` con `mountBuilding()` reutilizable (ver docs/11 §5.1 y `docs/superpowers/plans/2026-10-26-edificio-3d.md`); los personajes animados quedan para un plan propio.

### D-0049 · 2026-10-26 · El edificio 3D se pinta con la receta de la oficina 2D
- **Contexto**: la primera versión del 3D (píxel de 3 px, luz con sombras, tonos de dibujo animado y brillo) se veía «a puntitos». Ego la calificó de pésima y enseñó la oficina 2D actual como la calidad que quiere; las animaciones (giro, paso entre vistas, entrada a pisos) le parecen perfectas.
- **Decisión**: copiar en tiempo real la receta de `art/oficina/lib.py`: sin luces ni sombras, tono plano por cara según su dirección (mismos pesos y el mismo redondeo de Python), pantallas a color completo, contorno de 1 px entre materiales y en saltos de profundidad, píxeles reales y el velo horario de `office/light.ts`. Sustituye «sombras» y «brillo neón» de D-0048.
- **Alternativas**: seguir ajustando luces y brillo (descartada: era el origen del problema); renderizar vistas fijas desde Blender (descartada en D-0048: Ego quiere giro libre).
- **Consecuencias**: el contorno separa materiales, no piezas sueltas (el modelo une cada piso en una malla); dos piezas iguales y pegadas no llevan línea entre ellas.

### D-0050 · 2026-10-26 · Iluminación nocturna del edificio 3D
- **Contexto**: Ego quiere que, cuando es de noche en Nueva York, su oficina se vea nocturna: lo demás más oscuro y las pantallas emitiendo luz.
- **Decisión**: la intensidad de noche sale del mismo velo horario del 2D (`nightOf`: 0 de día, ~0,5 al anochecer, 1 de noche). Con ella el velo oscurece hasta un 25 % más, las piezas luminosas (lista `GLOWING`) quedan fuera del velo y su luz se desenfoca a ¼ de resolución para un halo suave; los bordes neón quedan fuera del velo sin dar halo. `?hora=H` previsualiza cualquier hora.
- **Alternativas**: luces reales de Three.js en cada pantalla (descartada: cientos de luces y vuelve el sombreado que se quitó en D-0049).
- **Consecuencias**: por la noche hay dos pasadas de desenfoque más por fotograma, a resolución reducida.

### D-0051 · 2026-10-26 · Luz de pantallas con dirección, no halos
- **Contexto**: con D-0050 las pantallas tenían un halo redondo; Ego vio que parecían focos y que el monitor del gestor (fondo de pantalla oscuro) no le alumbraba la cara.
- **Decisión**: cada pantalla y LED es una fuente de luz (130 en el edificio, `lights.ts`): se agrupan sus triángulos, su dirección es el lado contrario al que choca con la carcasa o la pared, y los monitores dan luz blanco-azulada fija (no el color de lo que muestran). En la pasada final se reconstruyen posición y orientación de cada píxel desde la profundidad y se suma albedo × color × cono hacia delante × orientación × caída por distancia. Se quita el halo de D-0050. La rueda acerca hacia el ratón.
- **Alternativas**: luces reales de Three.js (descartada: cientos de luces y sombreado de vuelta, D-0049).
- **Consecuencias**: sin sombras de luz: una persona no tapa la luz de su monitor sobre el suelo de detrás.

### D-0052 · 2026-10-26 · Distribución del panel nuevo en el móvil
- **Contexto**: con el edificio 3D dentro del boceto, en el móvil todo salía apilado y desproporcionado (menú grande arriba, un indicador por fila, tarjetas altas con hueco vacío). Ego enseñó dos apps de referencia y pidió fijarse solo en la distribución.
- **Decisión** (por debajo de 640 px): pisos en una barra fija abajo con icono y nombre corto; cabecera mínima con el piso y «EN VIVO»; indicadores en mosaico de 2 × 2 con el anillo pequeño en la esquina; tarjetas con menos relleno, sin altura fija y listas con scroll propio de 260 px como máximo; gráficas de 180 px como máximo; el gráfico circular escala con su caja. El escritorio no cambia. Hecho en `docs/diseno/panel-nuevo/boceto-panel.template.html`; el panel React (D-0047) lo copiará.
- **Alternativas**: dejar el menú arriba en una fila deslizable (descartada: las referencias usan barra inferior y deja más sitio al edificio).
- **Consecuencias**: en el móvil, las «Páginas» (Operaciones, Historial…) necesitarán su propio sitio en el panel real (p. ej. un sexto botón «Más»).

### D-0053 · 2026-10-26 · Panel más compacto: señales en vez de palabras, parejas y scroll interno
- **Contexto**: Ego veía aún mucho espacio sin usar en el móvil y tarjetas grandes; pidió revisarlo con las skills Taste, Impeccable y UI UX Pro Max, cambiar palabras por señales (flecha roja abajo = perdida, verde arriba = ganada…), poner tarjetas lado a lado y scroll dentro de las tarjetas largas.
- **Decisión**: un solo hueco de 8 px entre piezas y 16 px entre bloques; indicadores sin nota secundaria cuando ya hay variación y sin anillos en el móvil; el edificio llena su cuadro y sus etiquetas pasan a fichas 2 × 2 debajo; títulos de piso en minúscula normal. Señales SVG de un mismo trazo, con su palabra oculta para lectores y como título: ↑/↓/— para el resultado, ✓/reloj/✕ para el estado de la orden, ↑/↓ para «Sube/Baja», ✓/⚠/✕ para los límites y «16,36 $ → 17,87 $» para puso/cobró. En el móvil, las dos tarjetas laterales de cada piso van en pareja con la misma altura y scroll propio; las tablas se vuelven filas de dos líneas con scroll dentro de su tarjeta.
- **Alternativas**: listas enteras sin scroll interno (descartada por Ego: prefiere el scroll dentro de la tarjeta).
- **Consecuencias**: las señales también se usan en el escritorio; el panel React las copiará del boceto.
- **Ajuste (mismo día)**: a petición de Ego, en el móvil los cuatro indicadores van en una sola fila con la misma altura: nombre corto (`short`), nota corta (`noteShort`), cifra a 14 px y variación sin el «(… %)»; por debajo de 370 px, un punto menos. Comprobado sin textos cortados a 390 y 360 px en los cinco pisos. Después, con la barra de indicadores del panel actual como referencia: los indicadores son una sola banda dividida por líneas de 1 px, sin huecos, y todo el panel (tarjetas, fichas, botones, marcas, barras) usa esquinas casi rectas de 4 px (`--r`); Ego no quiere esquinas redondeadas. En tableta (641–900 px) el menú es la misma barra inferior del móvil, con «Más».

### D-0054 · 2026-10-26 · Agentes vivos en el edificio 3D
- **Contexto**: con el panel nuevo, Ego echó en falta las animaciones de la oficina 2D: ver a cada agente trabajando, esperando, descansando u operando, y sus movimientos.
- **Decisión**: `art/oficina/agentes.py` saca de Blender a los 13 agentes activos como piezas sueltas (`web/public/edificio/agentes.glb`, generado, ~1,4 MB): sus seis posturas sentado de la oficina 2D, el sofá del Quant y los 4 pasos de caminar, y escribe sus sillas y las pizarras en `web/src/edificio/agentes.json`; el edificio se exporta sin ellos (la bóveda conserva al guardia). Los estados salen de las mismas reglas probadas del 2D (`office/agents.ts`, sucesos reales reproducidos a ritmo humano, `edificio/director.ts`); `edificio/motion.ts` los convierte en postura: teclear alternando, estirarse al terminar, pausas de café o silla al esperar, y caminar paso a paso hasta otra mesa o la pizarra y volver. Sobre cada agente, un globo animado (zzz, •••, ···, !, ✓) con su nombre y estado para lectores; cada piso tiene una tarjeta «Equipo». Los modelos se exportan sin normales ni coordenadas de textura (el panel no las usa): agentes de 13 MB a 1,4 MB.
- **Alternativas**: solo globos de estado sin mover a nadie (descartada: Ego pidió también los movimientos); esqueletos y animación por huesos (descartada: el estilo pixel usa las mismas posturas fijas que el 2D).
- **Consecuencias**: los agentes caminan en línea recta entre su silla y el destino; pueden atravesar un mueble en el camino.

### D-0055 · 2026-10-26 · Retirar Diferencia amplia, Impulso y Desequilibrio de Polymarket
- **Contexto**: tras el ajuste a favoritos de D-0042 seguían perdiendo: con un día de datos, Impulso acertó 14 de 31 (−30 $) y Desequilibrio 13 de 22 (−33 $); comprando a 0,80–0,99 $ hace falta acertar más del 90 % para no perder. Diferencia amplia no volvió a apostar. Ego pidió quitarlas, dejar sus puestos para futuras estrategias y quitar sus agentes de la oficina.
- **Decisión**: pausadas en el motor con `python -m fund.polymarket pausar <estrategia>` (no abren apuestas nuevas; sus abiertas —9 de Impulso, 8 de Desequilibrio— se cierran solas con sus reglas de salida o al resolverse). El panel no las lista ni las cuenta en «en verde» ni en el ranking (`RETIRED_PM`), quita sus líneas de la gráfica y a sus 3 agentes del 3D (`RETIRED_AGENTS`); sus mesas quedan vacías. El dinero de la sala sigue sumándolas para que cuadre.
- **Alternativas**: borrar su código (descartada: las apuestas abiertas necesitan sus reglas de salida y su historial); darles más días (descartada por Ego).
- **Consecuencias**: Polymarket opera con Copia y Arbitraje; una estrategia nueva puede ocupar una de las tres mesas vacías.

### D-0056 · 2026-10-26 · Marca Egos en el panel
- **Contexto**: Ego compartió la línea gráfica de Egos Group (EG dorado sobre negro) y el logo que quiere para Egos Pixel Fund: la misma EG con un grupo de píxeles arriba a la derecha.
- **Decisión**: símbolo vectorial propio (una E cuyas barras central e inferior forman una G abierta, más 4 píxeles) en dorado `#d4a63c`, con «EGOS» sobre «PIXEL FUND»; una sola fuente (`web/src/brand/logo.ts`, `BrandMark.tsx`, `public/favicon.svg`) para el menú, la cabecera del móvil, la pantalla de entrada y la pestaña del navegador. El acento del panel sigue verde.
- **Alternativas**: usar la imagen del logo (descartada: borrosa a tamaños pequeños y pesada); pasar todo el panel a dorado (pendiente de preguntar a Ego).
- **Consecuencias**: si Ego quiere la línea gráfica completa (dorado como acento), se cambia `--brand` en `app.css`.
- Además, en D-0054: Satoru (el guardián de la bóveda) también sale suelto de Blender y recorre la bóveda con su lógica del 2D (`oficina/guardian.ts`), posturas, frases, aura y destellos.

### D-0057 · 2026-10-26 · La IA de los agentes pasa por omniroute
- **Contexto**: Ego quiere usar las conexiones de IA que ya tiene en omniroute (contenedor del VPS que también usa Adjudicado) en lugar de una clave propia de Anthropic. Creó una clave de omniroute solo para el fondo (`LLM_API_KEY` en el `.env` del servidor). Prueba del 2026-10-26: responde de verdad Claude Opus 4.8 por Cline (`cl/anthropic/claude-opus-4.8`); Claude 5.5 por Antigravity con el cupo agotado; OpenRouter y OpenAI sin saldo; los nombres `auto/claude-*` no llegan a Claude (los atiende GPT-OSS 120B).
- **Decisión**: el motor habla con omniroute en formato compatible con OpenAI (`LLM_BASE_URL`, `LLM_API_KEY`). Cada puesto del equipo tiene en `config/agents.yaml` una lista de modelos por orden de preferencia (nombres exactos, nunca `auto/*`); si todos fallan, el agente queda «sin opinión». La configuración de omniroute no se toca. Tope de gasto `LLM_MONTHLY_BUDGET_USD=20` por si algún día se usa un camino de pago.
- **Alternativas**: clave propia de Anthropic (descartada por Ego por ahora); combinaciones dentro de omniroute (descartada: obligaría a tocar un servicio de Adjudicado).
- **Consecuencias**: los caminos gratuitos pueden limitarse o cortarse sin aviso; el fondo sigue sin IA en ese caso. El coste en dólares se registra como 0 en los caminos gratuitos, pero se guardan los tokens.

### D-0058 · 2026-10-26 · Los agentes actúan sobre la cartera de práctica en cuanto estén listos
- **Contexto**: la prueba de 10 días de la Fase 2 (sin IA) va por la mitad. Ego eligió entre empezar en sombra hasta que acabe o que los agentes actúen ya.
- **Decisión**: los agentes actúan en paper en cuanto el overlay esté integrado y probado. El ciclo registra siempre la cartera con y sin overlay. La prueba de 10 días vuelve a empezar ese día y cuenta a la vez para la Fase 2 (ciclos sin errores, rebalanceo, PAUSAR) y para la Fase 3 (10 ciclos con agentes).
- **Alternativas**: sombra hasta el 5–6 de noviembre (recomendada, descartada por Ego).
- **Consecuencias**: el fondo sin IA tiene menos días de prueba limpia; la comparación con y sin overlay lo compensa.

### D-0059 · 2026-10-26 · Organizador propio en lugar de LangGraph
- **Contexto**: `docs/03-agentes.md` pedía LangGraph para el grafo. LangGraph y sus guardados han tenido fallos de seguridad (ejecución de código al leer guardados, inyección SQL en el guardado en SQLite), y el grafo que necesitamos es pequeño.
- **Decisión**: un organizador escrito en el motor (`agents/`): analistas en paralelo, debate alcista/bajista de 2 rondas como máximo y Gestor de Portafolio; cada paso se guarda en Postgres. Sin dependencias nuevas (se usa `httpx` y `pydantic`, ya instalados).
- **Alternativas**: LangGraph (descartada por Ego).
- **Consecuencias**: `docs/03-agentes.md` deja de nombrar LangGraph; las reanudaciones a mitad de ciclo no hacen falta (si el grafo falla, el ciclo sigue sin overlay).

### D-0060 · 2026-10-26 · Datos macro de FRED
- **Contexto**: el Analista Macro necesita tipos, inflación, curva y desempleo.
- **Decisión**: FRED (Reserva Federal de San Luis) con clave gratuita de Ego (`FRED_API_KEY` en el `.env` del servidor). Las series se descargan una vez al día antes del ciclo y se guardan; si FRED falla, el Macro queda «sin opinión».
- **Alternativas**: empezar sin FRED con precios de ETF de bonos (descartada por Ego).
- **Consecuencias**: una fuente de datos más que vigilar; sin clave, el Macro no opina.

### D-0061 · 2026-10-26 · Señal de monedas estables: DefiLlama y CoinGecko
- **Contexto**: D-0029 dejó pendiente la fuente de datos para que el Analista Macro vigile las monedas estables. Prueba del 2026-10-26: DefiLlama (`stablecoins.llama.fi`, sin clave) da el tamaño de cada moneda, su historia desde 2017 y su precio; CoinGecko (`api.coingecko.com`, sin clave) da el precio al momento. Total en dólares ese día: unos 303 000 millones (USDT 182 000, USDC 71 000).
- **Decisión**: DefiLlama como fuente principal (tamaño total y de las 5 mayores, cambio a 7 y 30 días) y CoinGecko para contrastar el precio: una moneda solo cuenta como despegada si **las dos** fuentes la ven por debajo de 0,99 $ (o por encima de 1,01 $). El código calcula las cifras y descarta las absurdas (totales no positivos, precios fuera de 0,5–1,5 $); el Macro solo las interpreta. Se leen por HTTPS con `httpx`, sin instalar nada. Si fallan, el Macro trabaja sin este dato.
- **Alternativas**: informes de los emisores (descartada: mensuales); proveedores de pago (descartada: innecesarios).
- **Consecuencias**: entra en el plan de la Fase 3 (Task 6b) y deja de ser la subfase 3e; dos servicios gratuitos sin garantía que pueden limitar consultas.

### D-0062 · 2026-10-26 · El fondo llega a omniroute a través de Caddy
- **Contexto**: omniroute escucha solo en `127.0.0.1:20128` del VPS y está en la red por defecto de Docker; el contenedor del fondo no llega a él (redes separadas y cortafuegos). Compose no acepta unir un servicio a esa red (`network-scoped aliases are only supported for user-defined networks`, probado el 2026-10-26). El bloque de Caddy de `ia.adjudicado.tech` solo deja pasar `/v1/*` desde el servidor de Adjudicado.
- **Decisión** (Ego): añadir la red Docker del fondo (`egos-pixel-fund_default`, 172.16.1.0/24) a la lista `remote_ip` de ese bloque, con copia del Caddyfile, validación y reinicio de Caddy (1–2 s de corte para Adjudicado y el panel). El `scheduler` usa `LLM_BASE_URL=https://ia.adjudicado.tech/v1`; ningún otro servicio la recibe.
- **Alternativas**: unir a mano el contenedor a la red por defecto en cada despliegue (descartada: omniroute puede cambiar de dirección interna al reiniciar el servidor); un reenviador propio (descartada: más piezas y abrir el cortafuegos).
- **Consecuencias**: si la red del fondo se recrea con otra subred, hay que actualizar la línea de Caddy; los agentes quedarían «sin opinión» mientras tanto.

### D-0063 · 2026-10-28 · Método ALOIO v1 aplicado; «Ego» pasa a ser el agente y la persona es Gregory
- **Contexto**: el cerebro de ALOIO publicó el kit del método v1 (`docs/metodo-aloio/`) con instrucciones para este repositorio. Su D-0035 reserva «Ego» para el agente central de ALOIO; el agente propio de este fondo será **Ego Pixel Fund** (por construir) y nunca podrá aprobar nada de dinero.
- **Decisión** (Gregory): aplicar el método v1. Donde «Ego» era la persona que decide (documentos, reglas, comandos, textos del panel y de Telegram, comentarios de código) pasa a decir «Gregory». **EGO en mayúsculas** (el CEO de IA del despacho central y su rótulo «DESPACHO DE EGO») se queda: es un agente. Las frases del guardián de la bóveda se quedan como estaban (Gregory). No cambian nombres internos ni datos guardados (`by="ego"` del libro mayor, la cuenta del panel). La bitácora antigua no se reescribe: lleva una nota al principio. Se suman al estado el tipo, el agente del proyecto, la fase del ciclo ALOIO, el semáforo y el gasto en IA; `docs/PLAN.md` apunta al roadmap existente; `historia.md` se reconstruye; las conversaciones se guardan 10 años (`cleanupPeriodDays` 3650) y su copia sin secretos va al repositorio privado `aloio-historial`.
- **Alternativas**: reescribir también la bitácora antigua (descartada: es historia); cambiar el rótulo del despacho central (descartada: es el agente).
- **Consecuencias**: la frase de pausa del motor de riesgo y del ciclo dice «solo Gregory puede reactivarlo»; los textos nuevos del panel se ven al próximo despliegue.

### D-0064 · 2026-10-28 · GSD se quita del proyecto
- **Contexto**: D-0045 del cerebro de ALOIO retira GSD del kit base. Estaba instalado solo en esta PC (`.claude/gsd-core`, 8 comandos `gsd-*`, ganchos y `settings.local.json`), sin nada guardado en Git.
- **Decisión** (Gregory): quitarlo del proyecto y de las reglas globales; las demás skills siguen. Copia temporal en la carpeta de trabajo de la sesión.
- **Alternativas**: dejarlo apagado (descartada: sus ganchos se ejecutaban en cada edición).
- **Consecuencias**: los planes por fase siguen con Superpowers (`writing-plans`); desaparecen los avisos y ganchos de GSD.

### D-0065 · 2026-10-28 · Las conversaciones se suben a `aloio-historial` al cerrar cada fase
- **Contexto**: el método ALOIO pide la copia completa de las conversaciones en el repositorio privado `aloio-historial`, pero no dice cada cuánto. La primera subida (11 conversaciones) fue el 2026-10-28.
- **Decisión** (Gregory, por recomendación de Claude): subirlas automáticamente en cada cierre de fase, junto con su resumen en `historia.md`. La limpieza la hace `scripts/limpiar-conversaciones.py` (capturas fuera; claves, tokens, contraseñas, IP y puertos borrados) y las direcciones internas se leen de `~/.claude/aloio-redactar.txt`, fuera de todo repositorio. Si queda alguna IP no local, no se sube.
- **Alternativas**: en cada cierre de sesión (descartada: más minutos por cierre y sin necesidad, porque la PC guarda las conversaciones 10 años).
- **Consecuencias**: si el disco se pierde, se pierden como mucho las conversaciones de la fase en curso. Gregory llevará la misma regla al método de los demás proyectos.

### D-0066 · 2026-10-28 · El equipo de IA usa solo modelos gratuitos hasta que Gregory recargue
- **Contexto**: en el primer ciclo real (2026-10-27) los analistas gastaron el último saldo de Cline; el debate y el Gestor recibieron «saldo 0,00 $» (402) y Antigravity siguió sin cupo (429): sin overlay (E-0049). Gregory no puede recargar por ahora. Prueba del 2026-10-28 con la clave del fondo: Cline y OrcaRouter sin saldo; Devin, Codex, Augment y ZCode mal configurados dentro de omniroute; responden con JSON válido GPT-5.6 Luna y GPT-5.4 mini (`ddgw`), GPT-OSS 120B y Qwen 3.8 (Groq) y Nemotron Ultra (OpenRouter `:free`).
- **Decisión** (Gregory): solo caminos gratuitos; cada puesto con tres modelos de al menos dos proveedores (la prueba de configuración lo exige). Prueba en seco con datos reales: 64 s, los seis agentes respondieron con su primer modelo. Copia de la lista anterior en el servidor (`config/agents.yaml.antes-2026-10-28`). Cuando Gregory avise de una recarga, volver a poner Claude delante y darle precio en `prices` para que cuente el tope de 20 USD.
- **Alternativas**: esperar a Antigravity (descartada: fecha incierta y los días no cuentan para la Fase 3); arreglar Devin o Codex dentro de omniroute (descartada: es de Adjudicado y requiere orden expresa); rutas `auto/*` (prohibidas, D-0057).
- **Consecuencias**: modelos más flojos que Claude; las rutas gratuitas pueden imponer límites por minuto o desaparecer, y entonces un puesto queda «sin opinión» con el motivo guardado. Los datos que reciben son públicos (precios, macro, titulares).

### D-0067 · 2026-10-28 · El bot de Telegram también avisa del laboratorio, de Polymarket y del equipo de IA
- **Contexto**: Gregory solo recibía mensajes del fondo; el laboratorio y Polymarket no tenían Telegram (la 2e lo dejó para el final) y el resumen no decía nada de la IA, así que el 2026-10-27 no supo que el equipo se quedó sin saldo.
- **Decisión** (Gregory: «que me llegue al mismo bot»): un mensaje por sala con el mismo bot y el mismo chat. Laboratorio tras su cierre (16:45 NY) y aviso si falla; Polymarket con resumen diario a las 17:00 NY y un solo aviso mientras las vueltas fallen; sección «Equipo de IA» en el resumen del fondo. Los textos salen de los mismos estados de solo lectura que el panel; cada sala lee su estado con su propio código y los avisos de sala no importan ni el fondo ni la otra sala (docs/13).
- **Alternativas**: un único resumen de todo (descartada: cada sala cierra a una hora distinta y así se sabe de un vistazo de qué es cada mensaje); un bot por sala (descartada: más claves y chats sin necesidad).
- **Consecuencias**: tres o cuatro mensajes al día; Polymarket también los sábados y domingos. Ningún aviso puede parar un trabajo.

### D-0068 · 2026-10-28 · Los seis agentes de IA se sientan y se mueven en el edificio 3D
- **Contexto**: desde el 2026-10-26 el equipo de IA trabaja en cada ciclo, pero en el edificio solo había sillas vacías con placa gris (E-0047). Gregory pidió los personajes (próximo paso 4).
- **Decisión** (mía, por la regla de trabajar sin preguntas en diseño): los seis entran en `ACTIVE` de `art/oficina/oficina.py` con los nombres del motor (`macro`, `technical`, `news`, `bull`, `bear`, `manager`), así sus sucesos reales los mueven sin traducción; mismo aspecto que ya tenían en el diseño de la oficina (D-0031) y mismas seis posturas sentadas y cuatro pasos que el resto (D-0054). Los debatientes usan las sillas de la mesa redonda (`seat`) y la mesa como destino de los paseos. Kronos sigue con la silla vacía. Los puestos se leen de `ACTIVE`, para que silla y personaje no se separen.
- **Alternativas**: posturas propias de debate (descartada por ahora: las sentadas se leen bien en la mesa); traducir nombres en la web (descartada: una tabla más que mantener).
- **Consecuencias**: `agentes.glb` pasa de 1,4 a 2,2 MB; la web conoce 19 personajes. Verificado con capturas ampliadas de Análisis, Gestor y Debate.

### D-0069 · 2026-10-30 · Calendario de resultados: idea apuntada, primero en el Laboratorio
- **Contexto**: el 29 y el 30 de octubre el fondo cayó un 1,46 % (QQQ −4,8 %, SPY −2,1 %) por los resultados de Alphabet, Intel y Amazon. Gregory había visto en las noticias que esos informes llegaban; el sistema no conoce las fechas, y el agente de Noticias solo reacciona a las 16:30, con el mercado ya cerrado.
- **Decisión** (Gregory: «apúntalo»): se apunta como decisión abierta #13 en `docs/09-decisiones-abiertas.md`. Si se hace: el calendario de resultados será un dato para los agentes (solo pueden reducir), primero se probará en el Laboratorio con años de historia, y en el fondo no cambia nada hasta terminar la prueba de 10 días de la Fase 3.
- **Alternativas**: añadirlo ya al ciclo (descartada: estropearía la medición de la prueba y no se sabe si compensa, porque el mismo día Microsoft subió un 2,6 %); no hacer nada (descartada: el hueco es real).
- **Consecuencias**: ningún cambio de código hoy. Antes de añadir la fuente de datos, revisión de fallos conocidos y «sí» de Gregory.

<!-- Siguiente id: D-0070 -->


