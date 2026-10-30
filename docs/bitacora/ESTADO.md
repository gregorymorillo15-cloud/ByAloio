# Estado del proyecto

_Última actualización: 2026-10-30 17:15 · por: cierre de la sesión de las skills de RD, en la nube (Claude)_

- **Proyecto:** ALOIO HQ: el cerebro de ALOIO STUDIOS y la central (Ego)
- **Repositorio:** `gregorymorillo15-cloud/ByAloio`
- **Tipo:** interno de la empresa
- **Agente del proyecto:** Ego (el central), por construir
- **Fase del ciclo ALOIO (0 a 8):** **etapa 1, construcción** (D-0107). La etapa cero de la central se cerró el 2026-10-30: organigrama, fichas, skills y espectro de servicios aprobados por ahora
- **Fase del plan (`docs/PLAN.md`):** pieza 0 (Gedo Mazo) en curso, junto con la fase 0 de Ego v1 (sin empezar). Lo que Ego v1 necesita de Gedo Mazo (sus nueve skills) ya está
- **Semáforo:** verde (avance hoy: SkillSpector instalado con sus protecciones, `gedo-mazo/` creado, nueve skills de Ego v1 adaptadas y 86 piezas más escaneadas; las 18 con avisos altos, aprobadas)

## Qué funciona hoy
- Cerebro con reglas, metas, decisiones D-0001 a D-0110, método ALOIO v1 y su kit.
- **La central en 3D (foto fija):** el edificio con su plano definitivo (D-0062, D-0064) en `central/oficina/edificio/`, con Ego y los seis jefes sentados en sus escritorios. Se rehace con los programas de esa carpeta (Blender 5.2.2). Diseño de la versión en vivo: `docs/especificacion/oficina-3d.md`.
- **Ego:** Sukuna en el cuerpo de Megumi, aprobado por ahora (D-0063).
- **Agentes con personaje:** Hinata, Nobara, Sai y Neji (Comercial y marca); Sakura, Killua, Gon y Shoko (Clientes y entrega) (D-0065). Ropa normal; personajes femeninos con pecho grande y blusa en V (D-0066).
- **El cerebro con la araña:** página animada aprobada (D-0061) en `central/oficina/cerebro/`; se abre con doble clic y se pone al día con `node central/oficina/cerebro/construir.js`.
- **Cerebro operable (piloto, D-0068):** `central/oficina/cerebro/cerebro-operable.html`, con la araña de alambre elegida (D-0073): se gira, se acerca, se busca y cada punto se abre con su documento. Se pone al día con `node central/oficina/cerebro/construir-operable.js`. Falta que Gregory lo pruebe.
- **Personajes de la oficina:** los seis jefes (Kakashi, Jiraiya, Shikamaru, Nanami, Kurapika y Netero) aprobados por Gregory, con modelo de Blender, fotos y programa cada uno, en `central/oficina/personajes/` (D-0059, D-0060), más Ego y los ocho agentes de arriba.
- Organigrama v3 (`estudio/organigrama-empresa.md`): Ego, 3 direcciones (D-0106), 8 departamentos y 41 agentes, todos con nombre (D-0055, D-0085, D-0089, D-0090, D-0092); lista de lo delicado (D-0057); poder de freno de Gojo y Kurapika (D-0096); fichas en `estudio/fichas/` (todas aprobadas por ahora, D-0100).
- Gedo Mazo: base ECC (D-0049, D-0053) más security-audit de Cloudflare, Lean REA, Diagram Design y headcount; toda skill entra por SkillSpector (D-0086, D-0092, D-0094 a D-0096). **`gedo-mazo/` existe (2026-10-30):** catálogo con las reglas de la aduana, origen y licencias, reserva, las nueve skills de Ego v1 en `skills/ego/` (traducidas, adaptadas y escaneadas dos veces) y 86 informes de escaneo de lo que falta adaptar (D-0110).
- **SkillSpector 2.13.0** instalado en la PC con sus protecciones (D-0109): aislado con uv 0.13.4 y su propio Python, sin IA ni claves. Se usa con `skillspector scan <carpeta> --no-llm`.
- `aloio-historial` creado; Pixel Fund ya sube ahí sus conversaciones.
- Kit e instrucciones de regularización subidos a los cuatro proyectos.
- Este repositorio ya trabaja con el método ALOIO v1 (arranque automático y comandos).
- Documentación de la empresa para el socio: diagramas en `estudio/diagramas/` y PDF formal en `estudio/documentos/`.
- Ego: especificación aprobada (`docs/especificacion/ego-v1.md`), plan por fases (`docs/PLAN.md`) y reglas del código (`central/CLAUDE.md`).

## Qué se hizo desde la última revisión
- Sesión del 2026-10-30 (pieza 0: SkillSpector y Gedo Mazo, en la PC): ver `docs/bitacora/sesiones/2026-10-30-1001.md`.
- Sesión del 2026-10-30, final de la tarde (skills de RD sobre skills de oficio, D-0111 y E-0013, ocho borradores): ver `docs/bitacora/sesiones/2026-10-30-1715.md`.
- Sesión del 2026-10-30 en la tarde (fichas y skills aprobadas copiadas al repositorio, segunda investigación de RD, en la nube): ver `docs/bitacora/sesiones/2026-10-30-1405.md`.
- Sesión del 2026-10-30 (Ego v1 versión 2 y plan por entregas aprobados, cerebro copiado en la PC, investigación legal de RD, en la nube): ver `docs/bitacora/sesiones/2026-10-30-1055.md`.
- Sesión del 2026-10-29 noche al 2026-10-30 (aprobaciones, revisión de las 680 skills, diagramas y PDF para Yan, cierre de la etapa cero, en la nube): ver `docs/bitacora/sesiones/2026-10-30-0945.md`.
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
2. **Etapa 1 (D-0107, D-0108):** especificación de Ego v1 y plan por entregas aprobados por ahora. **Pieza 0 en curso (D-0109, D-0110).** Lo siguiente, en orden:
   - a. **Revisión automática del catálogo de Gedo Mazo en GitHub**: que cada skill tenga origen, licencia, fuentes, límites y escaneo, y que no haya nombres repetidos. Es corta y cierra lo que la pieza 0 puede cerrar sin Ego.
   - b. **Fase 0 de Ego v1** (`docs/PLAN.md`): escribir su plan detallado, revisar los fallos conocidos de cada biblioteca antes de instalarla y explicárselos a Gregory, y armar la base de `central/`. Para las claves con `systemd-creds` hacen falta los datos del servidor.
   - c. **Adaptar por tandas las 86 piezas escaneadas**, empezando por las de Construcción que se usan en la fase 0 (Python, pruebas, seguridad, Git y revisión de código, unas 16). Fijar la versión de cada herramienta que se ejecute con `npx` (12 piezas).
   - d. Para cerrar la pieza 0 falta además medir cuánto contexto gasta el piloto en `central/`, que necesita a Ego funcionando.
2b. **Skills de República Dominicana:** las dos investigaciones llegaron y están filtradas (`estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md` y `2026-10-30-formatos-dgii-tss-filtro.md`): formatos 606 a 609 e IR-17, salario mínimo y TSS, plazos y feriados 2026-2027, y cómo adaptar headcount. Falta: comprobar cada campo en las guías oficiales de la DGII al escribir la skill, los costos de constitución, las respuestas del contador y el abogado, y los datos de ALOIO que aún no existen (domicilio, RNC, clase de riesgo en la TSS, proveedor de factura electrónica). **Borradores escritos el 2026-10-30 (D-0111):** ocho capas de RD en `gedo-mazo/borradores/rd/`, cada una sobre su skill de oficio de headcount, ECC o Hermes; falta pasarlas por SkillSpector en la PC, copiar y adaptar las skills de oficio que nombran (incluidas `tax`, `payroll-operations`, `employment-compliance`, `excel-author` y `3-statement-model`) y la aprobación de Gregory.
2b-bis. **Repositorios de agentes administrativos:** investigación a cargo de Gregory (headcount ya es uno).
2c. **Seguridad, sin esperar a Ego:** llave propia de Claude para Maki con tope (D-0091); Maki y Gojo revisan los 24 hallazgos de ADJUDICADO; guardar el informe de Lee Bryan en `clientes/`.
4. **Urgente de negocio:** meta del primer cliente antes del 25-nov-2026. Lo que más urge: plantillas del informe de diagnóstico y de la propuesta. Gregory decide cuándo se trabaja.
5. Los cuatro proyectos tienen el método v1, suben sus conversaciones a `aloio-historial` y están conectados en vivo con el cerebro (D-0079).
6. Investigaciones de Gemini de RD: completas y filtradas (2026-10-30).
7. Oficina y personajes: sentar a los ocho agentes en sus puestos; agregar el sótano de Desmonte al plano y poner a Seguridad en la sala de control; personajes de Gojo, Maki, Tengen, Ging, Dwun, Razor, Mei Mei, Ijichi, Beans, Cheadle, Kite, Komugi y los ANBU (sin copiar la máscara del anime); las poses de oficina de cada uno. Todo está en la rama `personajes-oficina`; Gregory pidió **no unirla todavía** a la principal.
8. El cerebro con la araña: elegida la araña de alambre 3D (D-0073); falta darle más detalle para que se mueva más real y más fluida; que se actualice solo cuando exista Ego y que repita el camino real de cada respuesta de Ego (D-0067). Piloto operable (girar, acercar, leer cada punto, buscar, filtrar) hecho el 2026-10-29, pendiente de que Gregory lo vea (D-0068).
9. Pantallas de la central (D-0069 a D-0072): definidas (despacho con cerebro y oficina; lobby en modo visita con el nombre que elija el visitante y su muñeco). Se construyen cuando la oficina esté en vivo.

## Bloqueos
- Ninguno para empezar la fase 0. Las fases 1, 3, 4 y 6 de Ego necesitan algo de Gregory (llave de GitHub, bot de Telegram, clave de omniroute, servidor); está anotado en cada fase.

## Decisiones pendientes de Gregory
- Resuelto el 2026-10-30: fichas y skills de todos los agentes (D-0102), voz y horario de traspasos (D-0103), Instagram (D-0104), espectro completo (D-0105) y las 18 piezas de Gedo Mazo con avisos altos (D-0110).
- Resuelto el 2026-10-30 en la tarde: las 127 skills y las fichas completas ya están en `gedo-mazo/agentes/empresa/aprobado-2026-10-30/` (E-0012).
- **Lean REA (D-0092):** `a16z/lean-rea` ya no existe; decidir si se busca su fuente oficial, si se revisa `aicodeking/leanrea` (otro dueño; posible copia) o si se usa REA completo (`morluto/rea`).
- **Nuevo (2026-10-30), de la investigación legal:** domicilio de la empresa, Distrito Nacional o provincia Santo Domingo (decide la Cámara y el costo); régimen simplificado u ordinario para 2027, con el contador, **antes de finales de diciembre de 2026** (según el informe, se pide 60 días antes del último día hábil de febrero); si se retiene el 15 % al pagar a Anthropic, Hostinger y otros del exterior y si se suma a los costos (contador); qué proveedor autorizado de facturación electrónica se usa (Sterling García u otro con conexión para programas); si Hinata avisa al empezar que es un asistente virtual, como recomienda el informe aunque ninguna ley lo exige (revisa D-0103, con el abogado).
- **Idea guardada como pendiente (2026-10-30):** un servicio para replicar el sistema de ALOIO en otras empresas, nuevas o existentes, con plantilla y proceso (nombre propuesto: Kage Bunshin; alternativa: Ryōiki Tenkai). Para tenerlo listo: que nada propio de ALOIO quede escrito dentro del código de Ego, todo en su configuración. Gregory no lo ha decidido.
- Guion de Hinata: la frase sobre los datos («no la compartimos ni la divulgamos» en vez de «no almacenar»), qué es Auto Reel y si J-ROD necesita permiso de su dueño ([guion](https://claude.ai/artifact/FaHGCxFdeaXQbAk1WLaTEQ)).
- Plataforma de enlace de pago: AZUL, PayPal o las dos, al abrir la cuenta para cobrar (D-0099).
- La palabra de la primera guía de Instagram: IA o EGO (D-0104).
- Al registrar la SRL: incluir la actividad económica de desarrollo y venta de aplicaciones informáticas, requisito para ser PSFE más adelante (D-0078).
- Tope mensual de la llave de Maki y frecuencia de las auditorías (D-0091).
- Precio y alcance de los servicios de auditoría y de desmonte (D-0087, D-0093).
- Probar el cerebro operable en su PC y decir qué cambiar (D-0068).
- Contador y abogado de confianza; dónde se lleva la contabilidad.
- Si Yan aporta capital o trabajo a la SRL; revisar con Yan lo aprobado «por ahora» (D-0076).
- Siguen de antes: identidad visual (la piensa con calma), permiso de Best Vacations para mostrarlo, montos de mantenimiento y precios de los paquetes.

## Riesgos y errores abiertos
- Clave de Pixabay expuesta en un chat: regenerarla.
- Fechas de facturación electrónica y de la Ley 30-26 sin confirmar (`estudio/formalizacion.md`).
- Consultas al abogado: estatutos de la SRL y límites laborales del panel.

## Pruebas
- Aún no hay código de Ego. Se comprobó que el arranque automático carga este estado.
- 2026-10-30: `node scripts/indice-cerebro.js --revisar` dice «al día» en Windows (E-0010); las nueve skills de Ego v1 se leen bien (encabezado válido) y su segundo escaneo cubre el 100 % sin avisos.

## Gasto en IA del mes
- FALTA (Ego medirá el suyo; tope 50 USD/mes, D-0042)

## Dónde está todo
- Plan: `docs/PLAN.md` · Especificación: `docs/especificacion/ego-v1.md` · Historia: `docs/bitacora/historia.md`
- Gedo Mazo: `gedo-mazo/CATALOGO.md` (aduana y lista), `gedo-mazo/ORIGEN.md`, `gedo-mazo/escaneos/`
- Diseño de Ego: `estudio/ego.md` · Organigrama: `estudio/organigrama-empresa.md` · Fichas: `estudio/fichas/` · ECC: `estudio/investigaciones/2026-10-28-ecc.md`
- Método: `estudio/metodologia.md` · Kit: `estudio/metodo-aloio/`
- Personajes de la oficina: `central/oficina/personajes/LEEME.md` · Cerebro con la araña: `central/oficina/cerebro/LEEME.md`
