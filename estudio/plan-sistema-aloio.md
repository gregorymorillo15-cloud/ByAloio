# Plan maestro de ALOIO

Actualizado el 2026-10-29 con todo lo decidido hasta D-0078. Reemplaza al «plan de siete capas» del 2026-10-26 (queda en el historial de git).

- Este archivo es **la fuente de verdad del avance**: una casilla `[x]` es algo hecho o decidido; `[ ]`, algo pendiente.
- Lo que se va a programar tiene su **hoja de ruta** en `docs/PLAN.md` (ocho piezas en orden, de Ego v1 a la oficina 3D) y cada pieza su plan por fases; hoy todo en espera hasta cerrar la etapa cero (D-0048).
- `/iniciar-sesion` lee este plan y la hoja de ruta para proponer «vamos por aquí; falta esto»; `/cerrar-sesion` los deja al día.
- Lo aprobado «por ahora» se revisará con el socio, Yan Hernández (D-0076).
- Vista para leer en el celular: [Plan maestro de ALOIO: cómo vamos](https://claude.ai/artifact/THW3PpR8CKg5N7Be5fATwX) (se rehace cuando cambia este archivo).
- Quien lo mantiene al día: Komugi (Memoria del cerebro), con la revisión de Netero (D-0074). Mientras no existan, se actualiza al cerrar cada sesión.

## Dónde estamos
- **Meta del momento:** 1 cliente pagado antes del 25 de noviembre de 2026 (luego 3 antes del 24-ene-2027 y 5 antes del 26-abr-2027).
- **Etapa:** etapa cero de la central (planear y diseñar todo antes de programar, D-0037 y D-0048).
- **Lo que no puede esperar:** las plantillas de diagnóstico y propuesta, y la renovación de los servidores y el correo de Hostinger (primera semana de noviembre).

## Lo próximo, por horizonte
**Esta semana**
- [ ] Plantillas del informe de diagnóstico y de la propuesta con cotización y el descuento de 50 USD (capa 6).
- [ ] Revisar la renovación de los servidores y el correo de Hostinger (capa 8).
- [ ] Buscar contador y abogado de confianza (capa 0).
- [ ] Hablar con tres contadores sobre la factura electrónica de sus clientes (capa 6).

**Antes del 25 de noviembre**
- [ ] Primer cliente pagado (capa 6).
- [ ] Decidir y montar el «comenta y recibe» de Instagram con la guía OFICINA (capa 5).
- [ ] Perfil de Google de ALOIO y preguntas frecuentes, para aparecer en ChatGPT (capa 5).

**Etapa cero (sigue en paralelo)**
- [ ] Fichas de Construcción, tareas en las fichas aprobadas, especialidades de Ego y guion de Recepción (capa 2).
- [ ] Decisiones pendientes de voz, Instagram y espectro completo (capas 4, 5 y 6).

**Después de cerrar la etapa cero**
- [ ] Construir Ego v1 (`docs/PLAN.md`), y después las entregas v2 a v4 (capa 3).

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
- [ ] Domicilio de la empresa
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
- [x] Organigrama v2: Ego y seis departamentos, 35 agentes (D-0055)
- [x] Nombres de los seis jefes (D-0056) y personaje de Ego (Sukuna, D-0063)
- [x] Lista de lo delicado y niveles de aprobación (D-0057)
- [x] Fichas de Comercial y marca y de Clientes y entrega (D-0058)
- [x] Fichas de Finanzas y de Legal y registro, por ahora (D-0075)
- [x] Fichas de Estudio y método con tabla de tareas; Kite y Komugi (D-0074)
- [x] Nombres de los ocho agentes de Comercial y Clientes (D-0065)
- [ ] Fichas de Construcción: Kakashi y sus 15 agentes
- [ ] Tabla de tareas en las fichas de Comercial, Clientes, Finanzas y Legal
- [ ] Nombres de Contador, Impuestos, Formalización, Contratos y los 15 de Construcción
- [ ] Especialidades propias de Ego
- [ ] Fichas de Ego Adjudicado y Ego Pixel Fund
- [ ] Guion de Recepción y ficha de conocimiento de Hinata
- [ ] Huecos del organigrama: quién vende ADJUDICADO, quién opera los servidores, quién lleva el diseño de marca
- [ ] Dueños de las piezas nuevas: registro de contactos (Nobara) e informe mensual (Gon)
- [ ] Hora del lote diario de los jefes
- [ ] Crear la carpeta `gedo-mazo/` con lo elegido de ECC (D-0049, D-0053)
- [ ] Revisar con Yan lo aprobado «por ahora» (D-0076)

## Capa 3 · La central: Ego y la oficina
Especificación: `docs/especificacion/ego-v1.md`. Plan: `docs/PLAN.md`. Oficina: `docs/especificacion/oficina-3d.md`.
- [x] Especificación de Ego v1 aprobada (D-0046) y su plan por fases
- [x] Ego aprende de Gregory, incluido en v1 (D-0047)
- [x] Defensa contra instrucciones ocultas en v1 (D-0051)
- [x] Edificio con plano definitivo, foto fija (D-0062, D-0064)
- [x] Personajes de los seis jefes y de los ocho agentes (D-0059, D-0065)
- [x] Pantallas del despacho y del lobby, con modo visita (D-0069 a D-0072)
- [ ] Ajustar la especificación y el plan: rastro del equipo de construcción (camino 1, D-0054) y que la araña repita el camino de Ego (D-0067)
- [ ] Construir Ego v1, fases 0 a 6 (`docs/PLAN.md`)
- [ ] v2: bandeja de aprobaciones, encargos y avisos de servidores, copias, pagos y renovaciones
- [ ] Piezas nuevas para la central: registro único de contactos, agenda y cobro del diagnóstico, informe mensual de resultados, base de conocimiento por cliente, costo por cliente
- [ ] v3: agentes de área y jefes de departamento
- [ ] Sentar a los ocho agentes en la oficina y las poses de cada personaje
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

## Capa 7 · Producción y método
- [x] Método ALOIO v1 y su kit (D-0038)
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
- [ ] Conversaciones del cerebro en `aloio-historial` desde la exportación de claude.ai (D-0080), y luego cada semana
- [ ] Pixel Fund: quitar la dirección del servidor escrita en `docs/bitacora/DECISIONES.md`
- [ ] Piloto de Gedo Mazo en la central, midiendo el contexto
- [ ] Límite mensual de gasto en IA por proyecto

## Capa 8 · Operación y cuidado
- [ ] Renovación de servidores y correo de Hostinger (primera semana de noviembre de 2026)
- [ ] Copias de seguridad automáticas
- [ ] Cambiar la clave de Pixabay que se pegó en un chat
- [ ] Revisar licencias (Uni Neue, Mistical Spring demo, música)
- [ ] Cerrar la auditoría de seguridad de ADJUDICADO
- [ ] Separar la identidad de git personal de la de ALOIO
- [ ] Registro de clientes, facturas e ingresos

## Capa 9 · Productos propios
- [ ] ADJUDICADO: empresas reales que lo prueben, para cerrar los pendientes y fijar el lanzamiento (meta: 100 usuarios de pago en el primer trimestre)
- [ ] ADJUDICADO: investigación de Gemini (falta)
- [ ] Pixel Fund: unos 200 USD reales en la parte de ETF hacia finales de noviembre, si sigue ganando (intención de Gregory del 2026-10-27, no fecha firme)
- [ ] Pixel Fund: investigación de Gemini (falta)
