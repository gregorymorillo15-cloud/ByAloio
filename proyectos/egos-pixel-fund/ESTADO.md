# Estado del proyecto

_Última actualización: 2026-10-30 18:00 NY · por: sesión de análisis de la caída del 29–30 de octubre (D-0069)_

- **Proyecto:** Egos Pixel Fund (fondo automatizado de ETF de EE. UU. con oficina pixel)
- **Repositorio:** `gregorymorillo15-cloud/Egos-Pixel-Fund`
- **Tipo:** producto propio
- **Agente del proyecto:** Ego Pixel Fund (por construir; nunca aprueba nada de dinero)
- **Fase del ciclo ALOIO:** 6 · Construcción con pruebas
- **Fase del plan (`docs/PLAN.md` → `docs/08-roadmap.md`):** Fase 3 · Equipo de agentes, en prueba de 10 días (con la Fase 2 ≈ 96 %)
- **Semáforo:** verde · los ciclos del 28, 29 y 30 de octubre terminaron bien, con los seis agentes respondiendo
- **Resultado del fondo (práctica):** 99 486,82 $ el 2026-10-30 (−0,5 % desde el inicio, −1,46 % desde el máximo del 28-oct). La caída se debe al mercado: Alphabet el 29-oct e Intel/Amazon el 30-oct hundieron a QQQ (−4,8 %) y SPY (−2,1 %). No es un fallo del sistema.
- **Gasto en IA del mes:** 0 USD medido (42 llamadas a 2026-10-30; todas cuentan 0 porque `prices` está vacío). Cline gastó su último saldo el 2026-10-27; hoy solo se usan rutas gratuitas (D-0066).
- **Historia:** `docs/bitacora/historia.md`

## Fase actual
**Fase 3 · Equipo de agentes (overlay)**: 3a–3c construidas y encendidas. **Día 1 (2026-10-27) sin decisión de IA**: Cline se quedó sin saldo tras los analistas (E-0049); el ciclo siguió sin overlay y no cuenta como ciclo con agentes (sí para la Fase 2). **Solo modelos gratuitos** (D-0066). **Días válidos con agentes: 3 de 10** (ciclos 14, 17 y 20, del 28 al 30 de octubre): los seis respondieron (el Técnico necesitó un reintento el 29 y el 30), hubo decisión y se aplicó, y ningún peso quedó por encima del Quant salvo BIL, que recoge lo recortado. Pendiente 3d: Kronos en sombra. En paralelo: laboratorio, Polymarket (Copia y Arbitraje) y panel nuevo (Fase 4 adelantada).

## Qué funciona
- **Equipo de IA en el ciclo de las 16:30 NY** (`engine/src/fund/agents/`): Macro, Técnico y Noticias en paralelo → debate Alcista/Bajista de 2 rondas → Gestor → regla de consenso en `risk/consensus.py` → `risk_check`. Solo reduce. Si la IA falla, el ciclo sigue sin overlay y **el motivo queda en `agent_runs`** («sin saldo (402)», «sin cupo o límite de peticiones (429)»).
- **IA gratuita por omniroute** (D-0066, `config/agents.yaml`): GPT-5.6 Luna y GPT-5.4 mini (`ddgw`), GPT-OSS 120B y Qwen 3.8 (Groq), Nemotron Ultra (OpenRouter `:free`); cada puesto con dos proveedores o más. Prueba en seco con datos reales: 64 s, los seis respondieron; el Gestor recortaba QQQ un 25 %. Copia de la lista anterior: `/opt/egos-pixel-fund/config/agents.yaml.antes-2026-10-28`.
- **Telegram, mismo bot** (D-0035, D-0067): fondo (16:30, con sección «🤖 Equipo de IA»), laboratorio (tras las 16:45) y Polymarket (17:00, todos los días); avisos rojos de sala (Polymarket, uno solo mientras fallen las vueltas). Vista previa de las dos salas enviada a Gregory hoy.
- **Edificio 3D** en https://esgosgroup.tech con **19 personajes**: los seis de IA sentados en Análisis, Debate y Gestor (D-0068), moviéndose con los sucesos reales. Web anterior en `/srv/egos-pixel-fund-web.anterior-2026-10-28`.
- **Método ALOIO v1** aplicado (D-0063): «Gregory» es la persona; «EGO» en mayúsculas, el CEO del despacho; GSD fuera (D-0064); conversaciones guardadas 10 años y copiadas sin secretos a `aloio-historial` (privado) al cerrar cada fase (D-0065).
- VPS: `engine`, `scheduler`, `lab`, `polymarket` (los tres últimos con el código de hoy), `postgres`, `redis`. Copias: `/root/egos-pixel-fund-antes-2026-10-28.tgz` y `/root/egos-pixel-fund-antes-telegram-2026-10-28.tgz`.
- **Pruebas**: motor **989 pasadas** (71 saltadas por Postgres), web **180**; ruff, mypy, eslint, tsc y build limpios.

## Cómo trabajar en local
- Pruebas: `bash scripts/check.sh` (motor fuera del sandbox en Windows). Antes, ningún Vite ni Chrome de capturas vivo.
- **Hora de Nueva York**: la PC ya está en hora de NY (`date` a secas); en el servidor, `date -u` (NY = UTC−4 hasta el 1 de noviembre, luego UTC−5). Nunca `TZ=… date` en la PC (E-0050). Evitar desplegar a las 09:20, 09:35, 15:30, 16:30, 16:45 y 17:00 NY.
- Despliegue del motor: copia, `git archive HEAD engine config deploy | ssh egos-vps 'tar -x -C /opt/egos-pixel-fund'`, `docker compose --env-file .env -f deploy/docker-compose.yml build <servicios>` y `up -d --no-deps <servicios>`. La lista de modelos (`config/agents.yaml`) se lee en cada ciclo: basta copiarla.
- Panel: `cd web && npm run build`, subir `dist` a `/srv/egos-pixel-fund-web.nuevo`, 755/644 y cambiar de carpeta guardando la anterior.
- Capturas del panel: Chrome sin ventana desde Bash con `--remote-debugging-port` y guion de Node por el protocolo de depuración; nunca `--screenshot` sobre el 3D (lección activa).
- Prueba en seco del equipo: `docker exec -i egos-pixel-fund-scheduler-1 python -` con `MemoryAgentStore` y una carpeta de configuración temporal (no escribe nada).
- Modelos 3D (Blender 5.2.2): `art/oficina/edificio.py` y `art/oficina/agentes.py`, unos 10 min cada uno.
- Postgres temporal para las pruebas `pg`: ver E-0046.

## Próximos pasos
1. **Lunes 2026-11-02 a la apertura**: comprobar que se llenan las órdenes del nuevo reparto del ciclo 20 (EFA 13 % e IWM 7 % entran por primera vez, BIL baja del 25 % al 9 %, QQQ al 16 %). Preguntar a Gregory si llegaron bien los mensajes de Telegram de las tres salas (no se ha comprobado).
1b. **Propuesta para Gregory**: en el resumen de Telegram de las 16:30, una línea «Por qué se movió el mercado hoy» con la opinión del agente de Noticias, en llano.
2. **Cuando Gregory recargue saldo** (Cline u OrcaRouter): poner Claude delante en `config/agents.yaml`, darle precio en `prices` para que cuente el tope de 20 USD, prueba en seco y copiar la lista.
3. **Tarjeta «Equipo de IA»** en la planta del panel (opinión de cada agente, debate, decisión del Gestor, cartera con y sin IA) con una API de solo lectura sobre `agent_runs` y `agent_overlays`.
4. **Laboratorio**: órdenes que siguen sin llenarse (DBC sin llenar y VNQ a medias el 2026-10-27; E-0034).
5. **Kronos (3d)**: plan propio con revisión de fallos de PyTorch, Hugging Face y safetensors y «sí» de Gregory antes de instalar.
6. Detalles de la revisión de la Fase 3: tope de longitud en los motivos de cada agente; el diario se pausa con el presupuesto; gasto del mes en UTC. Menores vistos hoy: la nota «QQQ recortado de 20 % a 20 %» y cada orden omitida apuntada dos veces.
7. Revisión en vivo del panel con Gregory y, si va bien, borrar `/srv/egos-pixel-fund-web.antes-panel-nuevo`.

## Bloqueos
- Sin saldo en ninguna IA de pago (Gregory recargará más adelante). Mientras tanto, solo rutas gratuitas, que pueden limitar peticiones o desaparecer.

## Decisiones pendientes de Gregory
- **Calendario de resultados de empresas para la IA** (idea del 2026-10-30, tras la caída del 29–30 por Alphabet, Intel y Amazon): `docs/09-decisiones-abiertas.md` #13. Primero, prueba en el Laboratorio; en el fondo, nada hasta terminar la prueba de 10 días.
- ¿Cambio la tabla de Polymarket a «apuestas cerradas» con el motivo de cada cierre (stop, objetivo o resuelta)?
- ¿Pasamos el panel al dorado de Egos? («luego vemos»).
- ¿Activamos caché y compresión en Caddy para los modelos 3D? (reinicio de 1–2 s también para Adjudicado).
- La primera clave de omniroute (la que no se guardó) sigue activa: conviene borrarla en el panel de omniroute.
- Devin y Codex están mal configurados dentro de omniroute (darían Claude Opus 5 y GPT-6): arreglarlo es tocar omniroute de Adjudicado; solo con orden expresa.

## Riesgos y errores abiertos
- E-0034 (órdenes del laboratorio sin llenar), E-0032 (motor local en el puerto 8000; se deja así por decisión de Gregory).
