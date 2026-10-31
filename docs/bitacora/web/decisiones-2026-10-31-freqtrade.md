# Decisiones de ALOIO del 31 de octubre de 2026: Freqtrade para Pixel Fund (D-0131 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`, y a `docs/09-decisiones-abiertas.md` de `egos-pixel-fund`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0130 (WEB), a las 16:25 del 2026-10-31). Rama `ampliar-agentes`.

## D-0131 (WEB) · 2026-10-31 · Freqtrade: opción para una sala propia en Pixel Fund, pendiente de confirmar
Gregory: «anótalo como opción para incorporarlo en el Pixel, en su propia área, es decir que el bot opere tal como fue diseñado en su propia área; primero lo probaremos». Después: «anótalo como pendiente de confirmar».

Repositorio `github.com/freqtrade/freqtrade`, licencia **GPL-3.0**, revisado el 2026-10-31 (último commit del mismo día, versión 2026.11-dev, estado «Production/Stable»). Es un bot de trading de **criptomonedas** en Python 3.12: más de 25 exchanges a través de `ccxt` (Binance, Bybit, OKX, Kraken, Hyperliquid…), estrategias como clases de Python, pruebas con datos del pasado, optimización (hyperopt), aprendizaje automático (FreqAI), Telegram, API REST con JWT y panel web (FreqUI). No opera ETF ni se conecta con Alpaca, así que **no sustituye nada del fondo**.

**Estado: PENDIENTE DE CONFIRMAR por Gregory.** Es una opción, no está aprobada para instalar. Instalarla es nivel 1 (regla de oro). Lo que falta confirmar está en el punto 6.

### 1. Qué sería: la sala de Freqtrade
Una cuarta área de Pixel Fund, junto al fondo, el laboratorio y la sala de Polymarket. El bot **opera como fue diseñado, sin modificarlo**, como programa aparte.
- **Licencia:** como no se cambia su código ni se distribuye, la GPL no obliga a abrir Pixel Fund. **No se copia nada de su código** dentro de `engine/` (Desmonte, D-0092). Cheadle revisa la licencia antes de instalar.
- **Aislada del fondo.** Va en su propio contenedor, con su propia base de datos (la de Freqtrade). No llega a la base del fondo ni a las claves de Alpaca. Las reglas 2 y 3 del `CLAUDE.md` del fondo siguen igual: `strategy/`, `risk/` y `execution/` no saben que existe.
- **Su panel y su API**, abiertos solo para el propio servidor (`127.0.0.1`), con usuario, contraseña y clave JWT propias en el `.env`.
- **Telegram con otro bot.** Freqtrade escucha los mensajes por su cuenta, y dos programas escuchando el mismo bot chocan. Por eso necesita un bot aparte, limitado al chat de Gregory. Si se quiere que sus resúmenes lleguen junto con los del fondo, se usa su webhook o su API de solo lectura.
- **La oficina 3D** puede mostrarla después como otra sala, leyendo su API de solo lectura.
- **Ego Pixel Fund** puede leer y contar lo que pasa en la sala; nunca la enciende ni aprueba dinero (D-0035).

### 2. Cómo se prueba (en orden; no se salta ningún paso)
1. **Con datos del pasado**, con sus propias herramientas: `download-data`, `backtesting`, y además `lookahead-analysis` y `recursive-analysis`, que detectan si la estrategia usa datos que ese día no existían. Se mide con las mismas exigencias que el informe del fondo (walk-forward, sobreajuste); si no las pasa, no sigue.
2. **Simulación en vivo** (`dry_run: true`, su modo por defecto): precios reales, dinero simulado. Plazo y criterio para darla por buena: pendiente de confirmar (punto 6).
3. **Dinero real: no decidido.** Solo con decisión expresa de Gregory, en una cuenta aparte, con un tope de capital y con claves del exchange **sin permiso de retiro**, igual que `LIVE_TRADING_CONFIRMED` y `LIVE_MAX_CAPITAL_USD` del fondo.

### 3. Cuidados antes de instalar
- **Las estrategias son código de Python que se ejecuta con todos los permisos** (Freqtrade las carga desde una carpeta con `exec_module`). Ninguna estrategia bajada de internet corre sin revisión de Maki y SkillSpector, y sin terminal ni red abierta más allá del exchange (D-0117 (WEB)).
- **Exchange disponible para Gregory en RD:** pendiente de confirmar (punto 6).
- **Versión fija** de la imagen de Docker, no `latest`; se actualiza revisando antes sus cambios (D-0049).
- **Memoria del servidor:** el VPS ya lleva el motor, el planificador, el laboratorio, Polymarket, Postgres y Redis. Comprobar que cabe; FreqAI (aprendizaje automático) queda apagado al principio.

### 4. Ideas de Freqtrade para el resto de Pixel Fund (solo la idea, sin código)
Salieron de la misma revisión, para trabajarlas en VS Code con TDD:
1. **Prueba de «mirar al futuro»** para `strategy/` y las estrategias del laboratorio: calcular las señales con toda la historia y otra vez cortándola en cada fecha; si cambian, hay un error.
2. **Órdenes sin llenar (E-0034):** tiempo límite por orden; al vencer, cancelar y volver a poner con precio ajustado, con un máximo de intentos y cada uno registrado.
3. **Frenos por activo** para el laboratorio y Polymarket: pausa después de cerrar una operación, bloqueo tras varias salidas por stop seguidas y bloqueo temporal de lo que da poca ganancia. Hoy `risk/breakers.py` solo frena por pérdida del día y caída total.
4. **Comandos de Telegram para Gregory:** «/pausar» (no abrir nada nuevo y seguir cuidando lo abierto) y «/estado», solo desde su chat.
5. **Kronos en modo sombra:** descartar la predicción cuando los datos del día se parecen poco a los del entrenamiento, y marcar como vencido un modelo que lleva mucho sin reentrenarse.

### 5. Sobre Qlib (dicho por Gregory: «sirve para eso»)
Revisión rápida de `github.com/microsoft/qlib` (Microsoft, MIT, último commit el 2026-10-08):
- **No sirve para probar Freqtrade.** Qlib es una plataforma de investigación de acciones: datos, factores, unos 40 modelos de aprendizaje automático y su propio backtest. No ejecuta estrategias de Freqtrade, y su propio aviso dice que **sus datos de cripto no admiten backtest** porque no traen precios de apertura, máximo, mínimo y cierre. Para probar el bot, lo que vale son las herramientas de Freqtrade del punto 2.
- **Donde sí puede servir:** como laboratorio de investigación para el fondo de ETF (trae recolector de datos de EE. UU. por Yahoo), para buscar factores o comparar modelos con el Analista Cuantitativo. Queda **por analizar aparte** si Gregory lo pide.

### 6. Pendiente de confirmar por Gregory
1. **Si se aprueba la sala de Freqtrade** (instalarla es nivel 1).
2. **Qué exchange** acepta su cuenta desde RD y cuál conviene.
3. **Cuánto dura la simulación** y qué resultado la da por buena antes de pensar en dinero real.
4. **Si se analiza Qlib a fondo** para el fondo de ETF.

Mientras no se confirmen, no se instala ni se especifica nada. Las ideas del punto 4 no dependen de esto y pueden entrar al plan del fondo por su cuenta.

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): no se encontró ficha relacionada en `estudio/ideas/`.

**Para aplicar en VS Code:**
- `egos-pixel-fund/docs/09-decisiones-abiertas.md`: agregar la sala de Freqtrade como decisión abierta, pendiente de confirmar, con los puntos 1 a 3 y la lista del punto 6.
- `egos-pixel-fund/docs/bitacora/ESTADO.md`, «Decisiones pendientes de Gregory»: agregar «Sala de Freqtrade (D-0131 (WEB)): aprobar o no, exchange y plazo de simulación».
- Si Gregory la aprueba: especificación propia (`docs/14-sala-freqtrade.md`, con el mismo formato que `12` y `13`) y plan con TDD antes de instalar.
- Las ideas del punto 4: anotarlas en el plan del fondo; la 2 va con E-0034.
