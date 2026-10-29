# Historia de construcción

Cómo se construyó Egos Pixel Fund, fase por fase. Sirve para que Gregory revise en el futuro cómo lo hizo y para la metodología y el portafolio de ALOIO. Se reconstruyó el 2026-10-28 al aplicar el método ALOIO v1 y se completa al cerrar cada fase.

**Fuentes usadas:** historial de cambios de git (244 commits del 2026-10-21 al 2026-10-27), los 15 diarios de `sesiones/`, `DECISIONES.md` y `ERRORES.md`, y las 10 conversaciones de Claude Code guardadas en la PC (desde el 2026-10-21 por la tarde; la primera sesión ya no estaba guardada). Copia completa de las conversaciones, sin secretos: repositorio privado `aloio-historial`, carpeta `egos-pixel-fund/`.

**Nota sobre nombres:** hasta el 2026-10-28 la bitácora llama «Ego» a Gregory. Desde entonces «Ego» es el agente central de ALOIO (D-0063).

## Etapa cero
- **Fechas:** 2026-10-21, de 08:52 (repositorio vacío) a 14:04 (unión del primer cambio, #1).
- **Dónde:** chat de Claude en la nube (rama `claude/project-thread-cbrbgs`), antes de abrir Claude Code en la PC.
- **Qué se decidió:** la especificación completa de `docs/` (visión, estrategia, arquitectura, agentes, riesgo, datos y ejecución, oficina pixel, despliegue y roadmap por fases con «Terminado significa»); los métodos de López de Prado para el backtest (DSR, PBO, CPCV); el protocolo de memoria entre sesiones (`docs/10`, bitácora y ganchos); Kronos como analista en sombra; y la guía de diseño, en la que Gregory eligió, de cuatro propuestas, un panel profesional con la oficina pixel dentro (D-0001). Las reglas no negociables de `CLAUDE.md` (dinero en paper por defecto, la IA solo puede reducir riesgo, motor de riesgo que falla cerrado) nacen aquí.

## Preparación del entorno · 2026-10-21
- **Qué se construyó:** clon del repositorio, revisión de seguridad de cada herramienta antes de instalar (regla de oro de Gregory) e instalación de Superpowers, UI UX Pro Max, Taste Skill, Context Mode, GSD e Impeccable; repositorios de referencia en `reference/`.
- **Decisiones:** D-0002, D-0003.
- **Qué se aprendió para el método:** la revisión de fallos conocidos antes de instalar se volvió costumbre desde el primer día y luego regla global.

## Fase 0 · Cimientos · 2026-10-21
- **Qué se construyó:** motor en Python con candado paper/live, `/health` sin huellas, web con Vite y TypeScript estricto, `scripts/check.sh`, CI de GitHub con gitleaks, Dependabot y Docker Compose con imágenes fijadas.
- **Decisiones:** D-0004 (sin Docker ni `make` en el portátil: se verifica en el VPS), D-0005 a D-0007.
- **Errores:** E-0001 a E-0003. Cerrada con la CI en verde (captura de Gregory).

## Fase 1 · Datos y backtest · 2026-10-21 y 2026-10-22
- **Qué se construyó:** datos de los 12 ETF (Tiingo con respaldo de Alpaca) con validación y calendario de la bolsa; estrategia núcleo (tendencia de 10 meses, momentum, top 5, HRP, volatilidad objetivo); motor de riesgo (overlay que solo reduce, límites duros, ¼ Kelly, CVaR, cortacircuitos, fallo cerrado, cobertura 100 %); backtest 2008–2026 con walk-forward, DSR, PBO y CPCV.
- **Resultado:** fondo CAGR 6,5 %, volatilidad 7,1 %, Sharpe 0,74 y caída máxima −9,6 %, frente a la 60/40 con −31,9 % y SPY con −51,5 %.
- **Decisiones que marcaron el camino:** D-0012 (el backtest destapó 28 vetos por redondeo en el motor de riesgo), D-0013 a D-0016 (Kelly a 126 días, volatilidad como techo, se queda HRP, PBO en sus dos lecturas).
- **Errores:** E-0004 a E-0008.
- **Qué se aprendió para el método:** la revisión independiente de cada rama encontró fallos reales (un crítico en la 1c) y la prueba histórica sirvió también para probar el motor de riesgo.

## Fase 2 · Paper trading sin IA y oficina básica · 2026-10-22 al 2026-10-26
- **Qué se construyó:** API y ciclos diarios en paper con Alpaca; panel denso con la oficina en el centro (D-0026); libro mayor encadenado con SHA-256 (D-0028) y solo precios oficiales de cierre (D-0027), ideas que salieron de la investigación de tokenización de Gregory; despliegue en el VPS compartido con Adjudicado (Caddy actualizado, D-0030); entrada con contraseña y PAUSAR (2e); avisos y resumen diario por Telegram (D-0035).
- **La oficina:** primero con el Office Set (tras tres montajes a ojo que Gregory corrigió, se copió la composición del autor, D-0023); después modelada en Blender y renderizada a pixel art (D-0031), con edificio de tres plantas, sótano y bóveda con su guardián (D-0034); al final, edificio 3D y panel nuevo en React (D-0047 a D-0056), que retiraron la oficina 2D y Phaser.
- **Errores importantes y lección:** E-0012 (piezas colocadas a ojo → lección activa), E-0018/E-0026/E-0028/E-0033 (procesos de prueba que siguen vivos → lección activa), E-0020/E-0030 (comillas invertidas en la consola → lección activa), E-0021 (orden de dibujo de piezas largas).
- **Estado:** la prueba de 10 días en paper volvió a empezar el 2026-10-27 junto con la Fase 3 (D-0058). Fase sin cerrar.
- **Qué se aprendió para el método:** Gregory decide mucho mirando; trabajar sin preguntas y enseñar el resultado terminado funcionó en diseño, pero las piezas visuales necesitan referencia del autor, no ojo.

## Fuera del roadmap original, en paralelo a la Fase 2
- **Laboratorio de práctica en el sótano** (docs/12, 2026-10-23 a 2026-10-26): seis estrategias de corto plazo en su propia cuenta de práctica, revisión final de cada lista de órdenes (D-0036), Time Machine Monte Carlo (D-0043) en modo sombra (D-0045), registro en llano (D-0046). Decisiones D-0032, D-0033, D-0043 y D-0044. Error abierto: E-0034.
- **Sala de Polymarket** (docs/13, 2026-10-23 a 2026-10-26): cinco estrategias en simulación con frenos y libro encadenado, preguntas traducidas al español (D-0040); se quedaron Copia y Arbitraje (D-0055). Decisiones D-0037 a D-0042. Errores E-0023, E-0024 y E-0029.
- **Otras IA:** el 2026-10-23 una sesión se cortó por falta de tokens y siguió con Antigravity; el 2026-10-25 Antigravity trabajó solo. La revisión del 2026-10-26 encontró `main` atrasada, texto estropeado y fallos que la CI habría rechazado (E-0030, E-0031). **Lección para el método:** al volver de otra IA, revisar todo antes de seguir.

## Fase 3 · Equipo de agentes (overlay) · desde el 2026-10-26
- **Qué se construyó:** en una sesión, con TDD y 11 tareas: contratos de datos, regla de consenso sin acumulación en `risk/`, cliente de IA por omniroute con lista de modelos y «sin opinión» si falla, Analistas Macro (FRED y monedas estables), Técnico (indicadores en código) y de Noticias (titulares tratados como no confiables), debate Alcista/Bajista de 2 rondas, Gestor de Portafolio, tablas encadenadas (migración 0008) y prueba con noticia maliciosa. Encendido el mismo día.
- **Decisiones:** D-0057 a D-0062.
- **Errores:** E-0041 a E-0047.
- **Pendiente:** 10 ciclos reales con agentes (desde el 2026-10-27) y Kronos en sombra (3d).

## Método ALOIO · 2026-10-28
- Se aplicó el método ALOIO v1: «Ego» pasa a ser el agente y la persona es Gregory (D-0063), se quitó GSD (D-0064), el estado lleva semáforo y gasto en IA, y nació esta historia.
