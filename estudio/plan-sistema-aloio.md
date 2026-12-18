# Plan maestro de ALOIO

Actualizado el 2026-11-02 con todo lo decidido hasta D-0120 y D-0118 (WEB) (las de la web D-0149 (WEB) a D-0140 (WEB) aún no están en el repositorio, E-0018). Reemplaza al «plan de siete capas» del 2026-10-26 (queda en el historial de git).

- Este archivo es **la fuente de verdad del avance**: una casilla `[x]` es algo hecho o decidido; `[ ]`, algo pendiente.
- Lo que se va a programar tiene su **hoja de ruta** en `docs/PLAN.md` (de Gedo Mazo y Ego v1 a la oficina 3D, más las tareas nuevas para cuando empecemos a desarrollar) y cada pieza su plan por fases; la etapa cero se cerró el 2026-10-30 y ya se avanza en la construcción (D-0107).
- `/iniciar-sesion` lee este plan y la hoja de ruta para proponer «vamos por aquí; falta esto»; `/cerrar-sesion` los deja al día.
- Lo aprobado «por ahora» se revisará con el socio, Yan Hernández (D-0076).
- Vista para leer en el celular: [Plan maestro de ALOIO: cómo vamos](https://claude.ai/artifact/THW3PpR8CKg5N7Be5fATwX) (se rehace cuando cambia este archivo).
- Quien lo mantiene al día: Komugi (Memoria del cerebro), con la revisión de Netero (D-0074). Mientras no existan, se actualiza al cerrar cada sesión.

## Dónde estamos
- **Meta del momento:** 1 cliente pagado antes del 25 de noviembre de 2026 (luego 3 antes del 24-ene-2027 y 5 antes del 26-abr-2027).
- **Etapa:** etapa 1, construcción de la central (D-0107). La etapa cero (D-0037, D-0048) se cerró el 2026-10-30.
- **Lo que no puede esperar:** las plantillas de diagnóstico y propuesta, y la renovación de los servidores y el correo de Hostinger (primera semana de noviembre).

## Lo próximo, por horizonte
**Esta semana**
- [ ] Plantillas del informe de diagnóstico y de la propuesta con cotización y el descuento de 50 USD (capa 6). **Pospuestas por Gregory el 2026-10-30 para avanzar con el desarrollo (D-0115); se retoman más adelante.** Lo que deben llevar ya está decidido en las fichas de Sakura y Killua (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-clientes-y-entrega.md`) y en `estudio/servicios-y-precios.md`.
- [ ] Revisar la renovación de los servidores y el correo de Hostinger (capa 8).
- [ ] Buscar contador y abogado de confianza (capa 0).
- [ ] Hablar con tres contadores sobre la factura electrónica de sus clientes (capa 6).
- [x] Revisar las fichas de Construcción, Seguridad y Desmonte (aprobadas por ahora, D-0100).
- [x] Fijar en el método las piezas de una etapa cero completa (aprobadas por ahora, D-0183), tras comprobar las fuentes del informe de Gemini (capa 7). Hecho el 2026-11-13 en `estudio/metodologia.md` y las plantillas del kit (D-0189 (WEB)); faltan los dos ganchos de P11 con sus pruebas y la revisión de ANBU 9.
- [ ] Preparar una PC nueva con un solo «sí» (D-0181) y respaldo automático de las reglas personales (capa 1).

**Antes del 25 de noviembre**
- [ ] Primer cliente pagado (capa 6).
- [ ] Montar el «comenta y recibe» de Instagram con OpenReply y una palabra corta, IA o EGO (decidido en D-0104) (capa 5).
- [ ] Perfil de Google de ALOIO y preguntas frecuentes, para aparecer en ChatGPT (capa 5).

**Etapa cero (cerrada el 2026-10-30, D-0107)**
- [x] Fichas y skills de todos los agentes, incluido Ego, aprobadas por ahora (D-0100, D-0101, D-0102); guion de Recepción cerrado por ahora (D-0098).
- [x] Organigrama con tres direcciones (D-0106) y documentación formal de la empresa para el socio (`estudio/documentos/`).
- [ ] Investigación de Gregory: skills de República Dominicana y repositorios de agentes administrativos (capa 2).
- [x] Decisiones de voz, Instagram y espectro completo (D-0103, D-0104, D-0105).

**Etapa 1: construcción (desde el 2026-10-30)**
- [x] Poner al día la especificación de Ego v1 (D-0081, D-0082, D-0083, D-0051, camino 1 de D-0054, D-0101) y escribir el plan por entregas; Gregory lo aprueba (capa 3). Escritos el 2026-10-30 (versión 2 de la especificación y «Plan por entregas» en `docs/PLAN.md`); aprobados por ahora (D-0108).
- [ ] Pieza 0: Gedo Mazo con SkillSpector (capa 2). En curso: SkillSpector instalado, carpeta creada, las nueve skills de Ego v1 dentro (D-0109, D-0110); revisión automática del catálogo hecha (corre en cada sesión, D-0112); las 127 skills de D-0102 ya en el repositorio (110 distintas, 104 por escanear) y ocho borradores de RD (D-0111); falta escanear y adaptar el resto y medir el contexto con Ego.
- [ ] Construir Ego v1 (`docs/PLAN.md`), y después las entregas v2 a v4 (capa 3). **Fase 0 cerrada el 2026-10-30 (D-0113):** Ego arranca con su configuración, su memoria y sus llaves; 63 pruebas. Personalidad aprobada (D-0114). **Fase 1, código terminado el 2026-10-30 (D-0119):** Ego lee por GitHub, solo mirando, el cerebro, `estado-vivo` y los cuatro proyectos; busca por palabras, detecta órdenes escondidas, sabe cómo va cada proyecto y solo escribe en `tablero/`; 320 pruebas y revisión final. **Fase 1 cerrada el 2026-11-02 (D-0155):** lectura real con la llave de GitHub de Ego, de solo lectura y sin vencimiento por decisión de Gregory. Sigue la fase 2 (cálculos). **ANBU 1, 4, 5, 9 y 15 construidos el 2026-11-02** (D-0136 (WEB)): 4 y 15 activos (examen 4 de 4); los cinco activos desde el 2026-11-02 (1, 5 y 9 aprobados en su examen ese día). Los datos de la fase 2 quedaron en D-0157 y D-0158; `coverage` 7.16.2 instalado (cobertura de hoy: 96 %); **plan detallado de la fase 2 aprobado** (`docs/planes/2026-11-02-fase-2.md`, D-0158); **pasos 1 a 5 de 11 hechos el 2026-11-02** (cobertura en la revisión de cada sesión, candado de escritura, formatos que Ego lee, repositorio de prueba con siete casos y lectura del plan de cada proyecto): **paso 6 hecho el 2026-11-05** (D-0177, Kakashi APROBADO); los pasos 7, 8 y 9 se construyeron con Gemini el 2026-11-05 y se devolvieron en la revisión de Claude (D-0184); **pasos 7 a 10 hechos el 2026-12-18** (tercera vuelta y unión de los cálculos, D-0194 y D-0195, Kakashi APROBADO; 979 pruebas). Falta el paso 11 (números en el informe y lectura real con Gregory) para cerrar la fase 2. Desde D-0179 cada agente lleva su modelo de Claude escrito en su ficha y los exámenes y revisiones dobles usan otro modelo en automático. Desde D-0159 cada sesión trabaja en una rama `trabajo/…` y se une a `main` al cerrar si está probada. La búsqueda en `aloio-historial` queda pendiente de decisión.

## Capa 0 · Formalización
Guía y requisitos: `estudio/formalizacion.md`. Lista completa: [Formalizar ALOIO STUDIOS, S.R.L.](https://claude.ai/artifact/3mc4yFGNmFspkrVsnPvUUh).
- [x] Forma legal: SRL, Gregory 90 % y Yan Hernández 10 % (D-0028)
- [x] Proveedor de facturación electrónica: Sterling García; su API se conecta cuando haya clientes (D-0078)
- [ ] Contador y abogado de confianza
- [ ] Cómo aporta Yan: la ley no admite trabajo como capital (FALTA de D-0028)
- [ ] Capital social (mínimo RD$100.000, pagado y depositado antes del registro)
- [ ] Objeto social amplio en los estatutos (software, automatización e IA, proveedor de facturación electrónica, web y contenido, alojamiento, capacitación)
- [ ] Dónde va Pixel Fund: esta SRL, otra o a nombre de Gregory
- [ ] Cómo pasan los programas a la empresa (aporte, licencia o cesión): ByAloio, ADJUDICADO, Pixel Fund, Reels Studio y J-ROD
- [ ] Domicilio de la empresa: Distrito Nacional o provincia Santo Domingo (decide la Cámara de Comercio)
- [ ] Régimen simplificado u ordinario para 2027, con el contador, antes de finales de diciembre de 2026 (`estudio/investigaciones/2026-10-30-marco-legal-rd-filtro.md`)
- [ ] Certificación MIPYME en el MICM (gratis) después del RNC
- [ ] Estatutos con el abogado: gerente único, derechos de Yan, preferencia y salida, mayorías
- [ ] Nombre comercial en ONAPI (ALOIO STUDIOS, S.R.L.)
- [ ] Registro mercantil en la Cámara de Comercio
- [ ] RNC con desarrollo de software como actividad principal y hasta cinco secundarias; fecha de inicio pensada
- [ ] Cuenta de banco de la empresa
- [ ] Emisor de facturas electrónicas, con Sterling García
- [ ] Certificado digital para firmar
- [ ] Marcas ALOIO STUDIOS, ByAloio y ADJUDICADO en ONAPI
- [ ] Política de protección de datos publicada (Ley 172-13)
- [ ] Pasar servidores, dominios y correo a nombre de la empresa
- [ ] A futuro, sin fecha: ser proveedor autorizado de facturación electrónica (PSFE), con la ruta de `estudio/formalizacion.md` (D-0078)

## Capa 1 · Cerebro y memoria
- [x] Repositorio central ByAloio con reglas, metas y decisiones
- [x] Cinco ejemplos de la voz de Gregory en `voz/`
- [x] Cerebro con la araña, página animada (D-0061)
- [x] Cerebro operable, piloto (D-0068); araña de alambre elegida (D-0073)
- [ ] Que Gregory pruebe el cerebro operable en su PC y diga qué cambiar
- [ ] Movimientos más reales y fluidos de la araña
- [ ] Aplicar las propuestas al cerebro pendientes en `docs/bitacora/ESTADO.md` (los ocho agentes, Ego como Sukuna, cerebro operable en el `CLAUDE.md`)
- [ ] Completar los FALTA del `CLAUDE.md` (entrevista de la guía ARAÑA)
- [ ] Revisión semanal del cerebro (la hará Komugi)

## Capa 2 · Organigrama y agentes (etapa cero)
Organigrama: `estudio/organigrama-empresa.md`. Fichas: `estudio/fichas/`.
- [x] Organigrama v2: Ego y seis departamentos, 35 agentes (D-0055); v3: ocho departamentos y 41 agentes (2026-10-29)
- [x] Nombres de los seis jefes (D-0056) y personaje de Ego (Sukuna, D-0063)
- [x] Lista de lo delicado y niveles de aprobación (D-0057)
- [x] Fichas de Comercial y marca y de Clientes y entrega (D-0058)
- [x] Fichas de Finanzas y de Legal y registro, por ahora (D-0075)
- [x] Fichas de Estudio y método con tabla de tareas; Kite y Komugi (D-0074)
- [x] Komugi (Memoria del cerebro) construido y activo con la receta de D-0136 (WEB): seis skills adaptadas, examen 5 de 5 (D-0151, D-0156, 2026-11-02). Falta adaptar `diagram-design`.
- [x] Nombres de los ocho agentes de Comercial y Clientes (D-0065)
- [x] Departamento de Seguridad y auditoría: Gojo, Maki y Tengen, en la sala de control (D-0085)
- [x] Departamento de Desmonte: Ging, Dwun y Razor, en un sótano nuevo (D-0092)
- [x] Nombres de Finanzas y Legal: Mei Mei, Ijichi, Beans y Cheadle (D-0089); Construcción: ANBU 1 a 15 (D-0090)
- [x] Gojo y Kurapika con poder de freno sobre cualquier departamento (D-0096)
- [ ] Revisar y aprobar las fichas de Kakashi, los 15 ANBU, Gojo, Maki, Tengen, Ging, Dwun y Razor ([documento](https://claude.ai/artifact/JTXs6yTspxPTQni8Hym6P6))
- [ ] Pasar a las fichas aprobadas las skills de headcount (D-0096) y Diagram Design (D-0095), y el poder de freno a la de Kurapika
- [ ] Investigación de Gregory: skills de República Dominicana (DGII, e-CF, ONAPI, Cámara de Comercio, TSS) y repositorios de agentes administrativos (headcount ya es uno)
- [ ] Tabla de tareas en las fichas de Comercial, Clientes, Finanzas y Legal
- [ ] Especialidades propias de Ego
- [ ] Fichas de Ego Adjudicado y Ego Pixel Fund
- [ ] Guion de Recepción y ficha de conocimiento de Hinata (guion aprobado con cambios, D-0098: [Guion de Recepción (Hinata)](https://claude.ai/artifact/FaHGCxFdeaXQbAk1WLaTEQ))
- [ ] Huecos del organigrama: quién vende ADJUDICADO, quién opera los servidores, quién lleva el diseño de marca
- [x] Dueños de las piezas nuevas: registro de contactos (Nobara) e informe mensual (Gon) (D-0105)
- [x] Hora del lote diario de los jefes: 6:30 a. m. (D-0097)
- [ ] Crear la carpeta `gedo-mazo/` con lo elegido de ECC, Cloudflare, Lean REA, Diagram Design y headcount, todo pasado por SkillSpector (D-0049, D-0053, D-0094); tareas en `docs/PLAN.md`. **Avance 2026-10-30:** carpeta creada, SkillSpector instalado, nueve skills de Ego v1 dentro y 86 piezas escaneadas (D-0109, D-0110).
- [ ] Revisar con Yan lo aprobado «por ahora» (D-0076)

## Capa 3 · La central: Ego y la oficina
Especificación: `docs/especificacion/ego-v1.md`. Plan: `docs/PLAN.md`. Oficina: `docs/especificacion/oficina-3d.md`.
- [x] Especificación de Ego v1 aprobada (D-0046) y su plan por fases
- [x] Ego aprende de Gregory, incluido en v1 (D-0047)
- [x] Defensa contra instrucciones ocultas en v1 (D-0051)
- [x] Edificio con plano definitivo, foto fija (D-0062, D-0064)
- [x] Personajes de los seis jefes y de los ocho agentes (D-0059, D-0065)
- [x] Pantallas del despacho y del lobby, con modo visita (D-0069 a D-0072)
- [x] Ajustar la especificación y el plan: rastro del equipo de construcción (camino 1, D-0054) y que la araña repita el camino de Ego (D-0067) (versión 2 de la especificación, D-0108; al día con OpenBot, D-0118 (WEB))
- [ ] Construir Ego v1, fases 0 a 6 (`docs/PLAN.md`): fase 0 cerrada el 2026-10-30; fase 1 cerrada el 2026-11-02 con la lectura real (D-0155); fase 2 (cálculos): pasos 1 a 10 de 11 hechos (2026-12-18), falta el 11
- [ ] v2: bandeja de aprobaciones, encargos y avisos de servidores, copias, pagos y renovaciones
- [ ] Piezas nuevas para la central: registro único de contactos, agenda y cobro del diagnóstico, informe mensual de resultados, base de conocimiento por cliente, costo por cliente
- [ ] v3: agentes de área y jefes de departamento
- [ ] Sentar a los ocho agentes en la oficina y las poses de cada personaje
- [ ] Seguridad en vivo: Tengen en el servidor, registro de hallazgos de Gojo, avisos urgentes por Ego (pieza 2b)
- [ ] Sótano de Desmonte en el plano; personajes de Seguridad, Desmonte, Finanzas, Legal, Estudio y los ANBU
- [ ] v4: oficina en 3D en vivo y portal del cliente

## Capa 4 · Agentes que hablan con personas
Propuesta: [Agentes que hablan con personas](https://claude.ai/artifact/WnEUTAyaUVspSj6KAeh7a2).
- [x] El plan y las herramientas gustan: Voicebox para diseñar voces, Pipecat para conversar, WhatsApp por API y línea de Twilio en RD (D-0077)
- [ ] Las seis decisiones del documento (por dónde empezar, Nobara en vivo, decir que son asistentes virtuales, tope de gasto, horario)
- [ ] Fase 1: diseñar las voces de Hinata, Nobara y Ego en Voicebox
- [ ] Fase 2: escuchar notas de voz (Telegram y WhatsApp)
- [ ] Fase 3: responder con nota de voz
- [ ] Fase 4: contestar llamadas de WhatsApp
- [ ] Fase 5: línea normal en RD y traspaso al celular de Gregory
- [ ] Fase 6: llamadas salientes con permiso

## Capa 5 · Marca, presencia y comunidad
- [x] Empresa ALOIO STUDIOS; firma ByAloio (D-0010)
- [x] Instagram by.aloio creado (cuenta profesional)
- [ ] Identidad visual (Gregory la piensa con calma)
- [ ] Sitio web de ALOIO
- [ ] Número de WhatsApp Business en la API
- [ ] «Comenta y recibe»: decidir OpenReply (recomendado) o Inrō; ficha de fallos, copia en nuestro GitHub, piezas actualizadas, panel en español, app de Meta ([documento](https://claude.ai/artifact/4rgbc3cTZ9Fix5TzaAGzCn))
- [ ] Primera guía (propuesta: OFICINA) y dónde vive la comunidad
- [ ] Aparecer en ChatGPT: perfil de Google, preguntas frecuentes y datos ordenados
- [ ] TikTok, YouTube y LinkedIn
- [ ] Portafolio con permiso escrito de cada cliente (Best Vacations Tours: FALTA)

## Capa 6 · Oferta y ventas
Análisis: [El espectro completo de ALOIO](https://claude.ai/artifact/EE78V3yAiUF4TsgDccemTi).
- [x] Diagnóstico de 50 USD descontable, entrega en 48 horas (política firme)
- [x] Mantenimiento: cambio nuevo siempre aparte; arreglos cubiertos si ALOIO aloja (montos FALTA)
- [ ] Plantillas del informe de diagnóstico y de la propuesta (urgente)
- [ ] Primer paquete: «la factura sale sola», con Sterling García como proveedor
- [ ] Alianza con contadores
- [ ] Lista de 30 prospectos y guiones de primer contacto y descubrimiento
- [ ] Seguimiento del embudo cada semana (`tablero/README.md`)
- [ ] Contrato modelo con el abogado
- [ ] Pasarela de pago en RD (la investiga Kite) y política de cobro
- [ ] Paquetes con nombre y precio, después de formalizar: factura que sale sola, filtro de clientes, recepcionista con voz, comenta y recibe, videos que se hacen solos, asistente con el saber de la empresa
- [ ] Montos del mantenimiento mensual
- [x] Auditoría de seguridad como servicio (D-0087); primer servicio entregado, sin cobro: página de Lee Bryan (D-0088)
- [x] Desmonte como servicio, con seis ejemplos (D-0093)
- [ ] Plantillas del informe de auditoría y del de desmonte; precio y alcance de los dos servicios

## Capa 7 · Producción y método
- [x] Método ALOIO v1 y su kit (D-0038)
- [ ] Método ALOIO v2: línea de agentes en el diario (D-0120). En el kit y subido a los cuatro proyectos el 2026-10-30; falta que cada proyecto lo aplique al traer lo nuevo de GitHub
- [x] Kit e instrucciones subidos a los cuatro proyectos
- [x] Pixel Fund regularizado con el método v1
- [x] Repositorio `aloio-historial` creado; Claude Code guarda las conversaciones 10 años (D-0039)
- [x] Sin n8n (D-0029); Rowboat fuera (D-0043); GSD se quita (D-0045)
- [x] ECC como base de Gedo Mazo (D-0049)
- [x] J-ROD, Reels Studio y ADJUDICADO con el método v1, aplicado desde la PC el 2026-10-28; los cuatro suben sus conversaciones a `aloio-historial` en cada cierre
- [x] ADJUDICADO: rama del método unida a `main` (2026-10-29)
- [x] Hermes Agent revisado: qué toma Ego en cada entrega (D-0081)
- [x] Vigilancia semanal de Hermes Agent (tarea programada de los lunes)
- [ ] Incorporar a la especificación de Ego v1 lo nuevo de D-0081 (voz, búsqueda, compresión, bóveda, personalidad)
- [x] Índice del cerebro (`INDICE.md`) y verificación al iniciar sesión (D-0083)
- [x] Cerebro conectado en vivo: cada proyecto le avisa en cada subida y lo lee al iniciar (D-0079)
- [x] Aviso al cerebro probado con una subida real de ADJUDICADO (2026-10-29)
- [ ] Activarlo en la PC de Gregory: en cada proyecto, traer lo nuevo de GitHub y abrir sesión
- [x] Conversaciones del cerebro en `aloio-historial` desde la exportación de claude.ai (D-0080): primera copia el 2026-11-02, con todo lo de trabajo y lo que ayude a conocer a Gregory (D-0160); se repite con cada exportación. Faltan Gemini y ChatGPT
- [ ] Pixel Fund: quitar la dirección del servidor escrita en `docs/bitacora/DECISIONES.md`
- [x] Repositorios aprobados para Gedo Mazo: security-audit de Cloudflare, REA (Lean REA primero), SkillSpector, Diagram Design y headcount (D-0086, D-0092, D-0094 a D-0096)
- [x] Toda skill entra pasando por SkillSpector; Netero la corre y Gojo revisa el riesgo alto (D-0094)
- [ ] Piloto de Gedo Mazo en la central, midiendo el contexto
- [ ] Piloto de Desmonte con Lean REA (piezas de Hermes para Ego)
- [ ] Límite mensual de gasto en IA por proyecto

## Capa 8 · Operación y cuidado
- [ ] Renovación de servidores y correo de Hostinger (primera semana de noviembre de 2026)
- [ ] Copias de seguridad automáticas
- [ ] Cambiar la clave de Pixabay que se pegó en un chat
- [ ] Revisar licencias (Uni Neue, Mistical Spring demo, música)
- [ ] Cerrar la auditoría de seguridad de ADJUDICADO: Gojo y Maki revisan en qué quedaron los 24 hallazgos (primera tarea de Seguridad)
- [ ] Llave propia de Claude para Maki, con tope mensual (D-0091)
- [ ] Guardar el informe de la página de Lee Bryan en `clientes/` (D-0088)
- [ ] Separar la identidad de git personal de la de ALOIO
- [ ] Registro de clientes, facturas e ingresos

## Capa 9 · Productos propios
- [ ] ADJUDICADO: empresas reales que lo prueben, para cerrar los pendientes y fijar el lanzamiento (meta: 100 usuarios de pago en el primer trimestre)
- [ ] ADJUDICADO: investigación de Gemini (falta)
- [ ] Pixel Fund: unos 200 USD reales en la parte de ETF hacia finales de noviembre, si sigue ganando (intención de Gregory del 2026-10-27, no fecha firme)
- [ ] Pixel Fund: investigación de Gemini (falta)
