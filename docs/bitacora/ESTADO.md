# Estado del proyecto

_Última actualización: 2026-10-29 21:40 · por: cierre de la sesión de seguridad, desmonte y repositorios, en la nube (Claude)_

- **Proyecto:** ALOIO HQ: el cerebro de ALOIO STUDIOS y la central (Ego)
- **Repositorio:** `gregorymorillo15-cloud/ByAloio`
- **Tipo:** interno de la empresa
- **Agente del proyecto:** Ego (el central), por construir
- **Fase del ciclo ALOIO (0 a 8):** etapa cero de la central completa (D-0048). Ego v1 ya tiene especificación y plan; **no se construye hasta definir todos los agentes y el organigrama**
- **Fase del plan (`docs/PLAN.md`):** en espera hasta cerrar la etapa cero completa
- **Semáforo:** verde (avance hoy: dos departamentos nuevos, Seguridad y Desmonte; todos los agentes con nombre; cinco repositorios aprobados para Gedo Mazo con SkillSpector como aduana; fichas de Construcción, Seguridad y Desmonte escritas)

## Qué funciona hoy
- Cerebro con reglas, metas, decisiones D-0001 a D-0096, método ALOIO v1 y su kit.
- **La central en 3D (foto fija):** el edificio con su plano definitivo (D-0062, D-0064) en `central/oficina/edificio/`, con Ego y los seis jefes sentados en sus escritorios. Se rehace con los programas de esa carpeta (Blender 5.2.2). Diseño de la versión en vivo: `docs/especificacion/oficina-3d.md`.
- **Ego:** Sukuna en el cuerpo de Megumi, aprobado por ahora (D-0063).
- **Agentes con personaje:** Hinata, Nobara, Sai y Neji (Comercial y marca); Sakura, Killua, Gon y Shoko (Clientes y entrega) (D-0065). Ropa normal; personajes femeninos con pecho grande y blusa en V (D-0066).
- **El cerebro con la araña:** página animada aprobada (D-0061) en `central/oficina/cerebro/`; se abre con doble clic y se pone al día con `node central/oficina/cerebro/construir.js`.
- **Cerebro operable (piloto, D-0068):** `central/oficina/cerebro/cerebro-operable.html`, con la araña de alambre elegida (D-0073): se gira, se acerca, se busca y cada punto se abre con su documento. Se pone al día con `node central/oficina/cerebro/construir-operable.js`. Falta que Gregory lo pruebe.
- **Personajes de la oficina:** los seis jefes (Kakashi, Jiraiya, Shikamaru, Nanami, Kurapika y Netero) aprobados por Gregory, con modelo de Blender, fotos y programa cada uno, en `central/oficina/personajes/` (D-0059, D-0060), más Ego y los ocho agentes de arriba.
- Organigrama v3 (`estudio/organigrama-empresa.md`): Ego, 8 departamentos y 41 agentes, todos con nombre (D-0055, D-0085, D-0089, D-0090, D-0092); lista de lo delicado (D-0057); poder de freno de Gojo y Kurapika (D-0096); fichas en `estudio/fichas/` (todas aprobadas por ahora, D-0100).
- Gedo Mazo: base ECC (D-0049, D-0053) más security-audit de Cloudflare, Lean REA, Diagram Design y headcount; toda skill entra por SkillSpector (D-0086, D-0092, D-0094 a D-0096). La carpeta `gedo-mazo/` está por crear (pieza 0 de `docs/PLAN.md`).
- `aloio-historial` creado; Pixel Fund ya sube ahí sus conversaciones.
- Kit e instrucciones de regularización subidos a los cuatro proyectos.
- Este repositorio ya trabaja con el método ALOIO v1 (arranque automático y comandos).
- Ego: especificación aprobada (`docs/especificacion/ego-v1.md`), plan por fases (`docs/PLAN.md`) y reglas del código (`central/CLAUDE.md`).

## Qué se hizo desde la última revisión
- Sesión del 2026-10-28: ver `docs/bitacora/sesiones/2026-10-28-0859.md`.
- Sesión del 2026-10-28 (personajes, en la PC): ver `docs/bitacora/sesiones/2026-10-28-1130.md`.
- Sesión del 2026-10-28 (la oficina, Ego y los primeros agentes, en la PC): ver `docs/bitacora/sesiones/2026-10-28-1330.md`.
- Sesión del 2026-10-29 (el cerebro, las pantallas y el modo visita, en la nube): ver `docs/bitacora/sesiones/2026-10-29-1340.md`.
- Sesión del 2026-10-29 (organigrama, plan maestro, cerebro en vivo, Hermes, índice y archivo principal corto, en la nube): ver `docs/bitacora/sesiones/2026-10-29-1630.md`.
- Sesión del 2026-10-29 (seguridad, desmonte, nombres y repositorios para Gedo Mazo, en la nube): ver `docs/bitacora/sesiones/2026-10-29-1950.md`.

## Próximos pasos
_Plan maestro con todo lo decidido (2026-10-29): `estudio/plan-sistema-aloio.md` · vista: [Plan maestro de ALOIO: cómo vamos](https://claude.ai/artifact/THW3PpR8CKg5N7Be5fATwX)._
1. **Cerebro en vivo (D-0079, 2026-10-29):** los proyectos avisan al cerebro en cada subida y lo leen al iniciar. Pendiente en la PC de Gregory: en cada proyecto, «trae lo nuevo de GitHub» e iniciar sesión (se activa el aviso); comprobar que la primera subida diga «Cerebro avisado». La rama del método de ADJUDICADO ya está unida a `main` (2026-10-29) y el aviso se probó con una subida real.
1b. **Historial del cerebro (D-0080):** Gregory pide la exportación de datos de claude.ai y la adjunta; se limpia con `scripts/historial-cerebro.py` y se sube a `aloio-historial/byaloio/`.
1c. **Seguridad:** Pixel Fund tiene escrita la dirección de su servidor en `docs/bitacora/DECISIONES.md`: pedirle a su agente que la quite (y del historial de cambios si se decide).
1d. **Índice del cerebro y verificación (D-0083):** `INDICE.md` (se rehace con `node scripts/indice-cerebro.js`) y `scripts/verificar-cerebro.sh` al iniciar cada sesión. Mantener: al cerrar sesión, rehacer el índice.
2. **Etapa cero de la central (sigue):** todas las fichas aprobadas por ahora (D-0100); (hecho el 2026-10-29 en la noche: las fichas aprobadas ya tienen las skills de headcount y Diagram Design, el poder de freno, la tabla de tareas y los nombres); **falta: especialidades propias de Ego**; guion de Recepción cerrado por ahora (D-0098, [Guion de Recepción (Hinata)](https://claude.ai/artifact/FaHGCxFdeaXQbAk1WLaTEQ)); quedan tres puntos por revisar en el documento (Stripe en RD, la palabra «almacenar», «unos minutos» de noche). (Hora del lote diario: 6:30 a. m., D-0097.)
2b. **Investigación a cargo de Gregory:** skills de República Dominicana (DGII, e-CF, ONAPI, Cámara de Comercio, TSS) y repositorios de agentes administrativos (headcount ya es uno).
2c. **Seguridad, sin esperar a Ego:** llave propia de Claude para Maki con tope (D-0091); Maki y Gojo revisan los 24 hallazgos de ADJUDICADO; guardar el informe de Lee Bryan en `clientes/`.
2d. **Al empezar a desarrollar:** pieza 0 (Gedo Mazo con SkillSpector) y las tareas nuevas de `docs/PLAN.md`.
3. **Especificación de Ego v1:** incorporar lo de D-0081 (voz, búsqueda en conversaciones, compresión, bóveda de llaves, personalidad), D-0082 (ve todo el cerebro) y D-0083 (navega con el índice); además, el camino 1 de D-0054 y la defensa de D-0051. Después, el plan por entregas y recién entonces construir en VS Code.
4. **Urgente de negocio:** meta del primer cliente antes del 25-nov-2026. Lo que más urge: plantillas del informe de diagnóstico y de la propuesta. Gregory decide cuándo se trabaja.
5. Los cuatro proyectos tienen el método v1, suben sus conversaciones a `aloio-historial` y están conectados en vivo con el cerebro (D-0079).
6. Esperar las demás partes de la investigación de Gemini y filtrarlas.
7. Oficina y personajes: sentar a los ocho agentes en sus puestos; agregar el sótano de Desmonte al plano y poner a Seguridad en la sala de control; personajes de Gojo, Maki, Tengen, Ging, Dwun, Razor, Mei Mei, Ijichi, Beans, Cheadle, Kite, Komugi y los ANBU (sin copiar la máscara del anime); las poses de oficina de cada uno. Todo está en la rama `personajes-oficina`; Gregory pidió **no unirla todavía** a la principal.
8. El cerebro con la araña: elegida la araña de alambre 3D (D-0073); falta darle más detalle para que se mueva más real y más fluida; que se actualice solo cuando exista Ego y que repita el camino real de cada respuesta de Ego (D-0067). Piloto operable (girar, acercar, leer cada punto, buscar, filtrar) hecho el 2026-10-29, pendiente de que Gregory lo vea (D-0068).
9. Pantallas de la central (D-0069 a D-0072): definidas (despacho con cerebro y oficina; lobby en modo visita con el nombre que elija el visitante y su muñeco). Se construyen cuando la oficina esté en vivo.

## Bloqueos
- Ninguno para empezar la fase 0. Las fases 1, 3, 4 y 6 de Ego necesitan algo de Gregory (llave de GitHub, bot de Telegram, clave de omniroute, servidor); está anotado en cada fase.

## Decisiones pendientes de Gregory
- **Revisar las skills de todos los agentes** (2026-10-30, revisión de las 680 skills de ECC, headcount y Hermes): [Ego](https://claude.ai/artifact/G2Gs4mwZFZephgCjgUhF5v) (aprobado por ahora, D-0101; falta decidir si el abogado del diablo actúa solo), [jefes: +42](https://claude.ai/artifact/M9NJMp4FDeda7z98zFaTRC), [Construcción: +34](https://claude.ai/artifact/HjwPrQrKmw4Pyp1YJNNqax) y [los otros 18 agentes: +51](https://claude.ai/artifact/HKBx6sGs8y73ZDwYeGVgVi). Al aprobarlas: pasarlas a las fichas y al catálogo de Gedo Mazo.
- Al registrar la SRL: incluir la actividad económica de desarrollo y venta de aplicaciones informáticas, requisito para ser PSFE más adelante (D-0078).
- **Análisis del espectro completo** (2026-10-29): [El espectro completo de ALOIO](https://claude.ai/artifact/EE78V3yAiUF4TsgDccemTi). Huecos en atraer, vender y retener; oportunidad del e-CF (vence el 15-nov-2026 para pequeños, micros y no clasificados; ADJUDICADO ya emite por PSFE); seis paquetes; seis piezas nuevas para la central (registro único de contactos, agenda y cobro, informe mensual, portal del cliente, base de conocimiento por cliente, costo por cliente). Propuesta, nada decidido.
- **Instagram, comenta y recibe** (2026-10-29): propuesta en [Instagram: comenta la palabra y te llega la guía](https://claude.ai/artifact/4rgbc3cTZ9Fix5TzaAGzCn). Recomendación actualizada tras revisar OpenReply (github.com/diwenne/openreply, MIT): montarlo en el servidor mediano (copia en nuestro GitHub, piezas con fallos actualizadas, panel en español), con Inrō gratis solo como respaldo; Hinata atiende los mensajes después de Ego v1. Cinco decisiones al final.
- **Voz y llamadas de los agentes que hablan con personas** (2026-10-29): propuesta en [Agentes que hablan con personas](https://claude.ai/artifact/WnEUTAyaUVspSj6KAeh7a2). Voicebox (ya instalado en ADJUDICADO) para diseñar las voces; Pipecat para conversar en vivo; WhatsApp por la API y línea de Twilio en RD. Seis decisiones al final del documento; el plan en general le gusta (D-0077).
- Tope mensual de la llave de Maki y frecuencia de las auditorías (D-0091).
- Precio y alcance de los servicios de auditoría y de desmonte (D-0087, D-0093).
- Probar el cerebro operable en su PC y decir qué cambiar (D-0068).
- Contador y abogado de confianza; dónde se lleva la contabilidad.
- Si Yan aporta capital o trabajo a la SRL.
- Siguen de antes: identidad visual (la piensa con calma), permiso de Best Vacations para mostrarlo, montos de mantenimiento y paquetes.

## Riesgos y errores abiertos
- Clave de Pixabay expuesta en un chat: regenerarla.
- Fechas de facturación electrónica y de la Ley 30-26 sin confirmar (`estudio/formalizacion.md`).
- Consultas al abogado: estatutos de la SRL y límites laborales del panel.

## Pruebas
- Aún no hay código. Se comprobó que el arranque automático carga este estado.

## Gasto en IA del mes
- FALTA (Ego medirá el suyo; tope 50 USD/mes, D-0042)

## Dónde está todo
- Plan: `docs/PLAN.md` · Especificación: `docs/especificacion/ego-v1.md` · Historia: `docs/bitacora/historia.md`
- Diseño de Ego: `estudio/ego.md` · Organigrama: `estudio/organigrama-empresa.md` · Fichas: `estudio/fichas/` · ECC: `estudio/investigaciones/2026-10-28-ecc.md`
- Método: `estudio/metodologia.md` · Kit: `estudio/metodo-aloio/`
- Personajes de la oficina: `central/oficina/personajes/LEEME.md` · Cerebro con la araña: `central/oficina/cerebro/LEEME.md`
