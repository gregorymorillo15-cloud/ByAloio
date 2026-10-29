# Historia de construcción

Cómo se construyó ADJUDICADO, fase por fase. Sirve para que Gregory revise en el futuro cómo lo hizo y para la metodología y el portafolio. Se reconstruyó el 2026-10-28, al aplicar el método ALOIO v1. Desde entonces se completa al cerrar cada fase.

**Fuentes usadas:**
- El historial de cambios de git: 909 cambios en 26 días, del 2026-09-23 al 2026-10-27.
- El §16 de `PROYECTO.md` (sesiones 1 a 21).
- Las notas de las sesiones locales (`docs/memoria-claude/`).
- Las decisiones de `PROYECTO.md` y los diseños y planes de `docs/superpowers/`.
- Las conversaciones de Claude Code. La copia completa está en el repositorio privado `aloio-historial`, carpeta `adjudicado/`. **Solo se conservan dos**: la del arranque del 2026-09-21 y la de la sesión 21. Las de las sesiones 1 a 19 se hicieron en la PC Linux anterior y no pasaron a la PC Windows.
- El chat de la etapa cero en claude.ai no está en la PC.

**Ritmo:** casi todo se construyó entre el 2026-09-23 y el 2026-10-17, con días de 40 a 90 cambios. Después hubo una pausa de tres días (cambio a la PC Windows) y otra del 2026-10-21 al 2026-10-28.

## Etapa cero
- **Fechas:** 2026-09-17 a 2026-09-21.
- **Dónde:** chat de claude.ai (17 al 19 de septiembre) y un primer arranque en Claude Code el 2026-09-21, en la PC Windows, sobre la carpeta de copias de seguridad.
- **Qué se decidió:**
  - El producto: ciclo completo para proveedores del Estado dominicano. Va desde descubrir la licitación en la DGCP hasta cobrar, pasando por la oferta, la firma digital y la factura electrónica.
  - Los diferenciadores frente a LicitaHoy, Participa.do y Coraxis: inventario cruzado por UNSPSC, firma digital en el equipo del usuario, checklist que avanza solo y e-CF integrado.
  - Todo quedó escrito en `PROYECTO.md` y `ESPECIFICACION_TECNICA.md`, incluida la rutina de sesión y la bitácora de errores.
- **El primer arranque (2026-09-21):** Gregory dijo «iniciemos este proyecto». Pidió seguir sin instalar Docker y avisó que la carpeta de copias de seguridad era de otro proyecto. La sesión terminó por el límite de uso de la cuenta. El trabajo real empezó al día siguiente, en la PC Linux.

## Fase 0 · Arranque del proyecto (2026-09-22 y 23)
- **Qué se construyó:**
  - El monorepo con el backend (NestJS), la web (React Router) y los tipos compartidos.
  - El registro y el inicio de sesión.
  - El instalable de escritorio (Tauri), donde se entra con el mismo usuario de la web.
  - El repositorio en GitHub con su CI.
  - Las skills del proyecto: Superpowers, Impeccable, UI UX Pro Max, Context Mode y GSD.
- **Decisiones que marcaron el camino:**
  - La dirección visual «Verde adjudicado», elegida por Gregory.
  - El mundo visual «El planificador de pared», con el logo de Gregory.
  - React Router en modo framework.
  - La validación del RNC con su dígito verificador.
  - Los roles de sistema sembrados desde el primer día.
- **Errores importantes y lección:**
  - Las dependencias de un workspace no se guardaban. Lección: instalar siempre desde la raíz y comprobarlo.
  - El backend no arrancaba porque esbuild no emite la metadata de NestJS. Lección: arrancarlo de verdad, no fiarse solo de las pruebas.
  - Hubo dos copias de NestJS instaladas a la vez.
  - `TRUNCATE CASCADE` borró los roles sembrados.
- **Qué se aprendió para el método:** un registro de errores leído al inicio de cada sesión evitó repetirlos desde la primera semana.

## Fase 1 · Radar y tablero (2026-09-23 y 24)
- **Qué se construyó:**
  - El cliente de la API de la DGCP, con sus 25 servicios.
  - La sincronización por ventana de 120 días.
  - Búsquedas con afinidad por rubro.
  - Elegibilidad, tomar un proceso y el tablero tipo kanban.
  - Planifica (las compras del PACC).
  - Avisos de una compra planificada que se publica.
  - El Centro de Habilitación.
- **Decisiones que marcaron el camino:**
  - El radar primero cada hora y después cada 9 minutos.
  - El PACC una vez al día.
  - El tablero es solo el kanban.
  - «Lo tuyo primero» en búsquedas y Planifica.
- **Errores importantes y lección:**
  - El esquema de la DGCP, armado con datos recientes, rechazaba el 99 % de los procesos viejos. Lección: perfilar una API externa contra todo su historial.
  - Fechas sin zona corridas 4 horas. Lección: toda fecha se cuenta en hora de RD.

## Fases adelantadas: varias empresas e IA (2026-09-24 y 25)
- **Qué se construyó:**
  - Multiempresa, adelantada de la Fase 4.
  - El motor de IA con relevo entre modelos.
  - **EGO**, el asistente con IA (desde el 2026-10-28, «Ego Adjudicado»).
  - La barra lateral plegable.
- **Decisiones que marcaron el camino:** el motor de IA sin Cerebras ni Mistral, y el Modo Guiado aplazado. Las tomó Gregory.

## Fase 2 · Documentos con IA, inventario y checklist (2026-09-25 a 10-01)
- **Qué se construyó:**
  - El inventario en tres entregas: productos, almacenes, kardex, importar desde Excel, características, stock apartado y lotes.
  - La lectura del pliego con IA y el expediente del proceso.
  - El checklist por modalidad y el archivo documental.
  - La ficha técnica.
  - Los formularios oficiales de la DGCP en dos entregas. Son 17 documentos: los SNCC.F idénticos a la plantilla oficial, declaraciones, cartas, el poder especial y la oferta técnica en un solo PDF.
- **Decisiones que marcaron el camino:**
  - Los formularios oficiales salen iguales a la plantilla de la DGCP y solo se llenan los datos.
  - El perfil de la empresa se llena desde el RPE y la persona confirma.
- **Errores importantes y lección:**
  - Pruebas que fallaban en el CI por la zona horaria.
  - Migraciones que usaban un valor nuevo de un enum en la misma transacción.
  - `prettier --write` reformateó un archivo entero. Lección: no usar Prettier en este repositorio.
- **Hubo un desvío:** el 2026-09-30 se intentó desplegar en Vercel apagando las protecciones de TypeScript. Se revirtió entero. Lección: nunca forzar un build para desplegar.

## Fases 3, 3.5, 3.6 y 4 · Firma, cotizaciones, después de ganar y equipo (2026-10-01 y 02)
- **Qué se construyó:**
  - **Firma digital:** cada empresa elige firmar a mano o con firma digital, y el certificado puede quedar guardado cifrado.
  - **Cotizaciones:** directorio de proveedores, solicitudes, envío por correo desde ADJUDICADO, comparador con margen, cotización combinada y órdenes de compra.
  - **Después de ganar:** contrato leído por IA, garantía de fiel cumplimiento, entregas, facturas y la pantalla Cobros.
  - **Equipo:** invitaciones, permisos por rol, roles a medida, historial del proceso, precios de referencia y verificación en dos pasos.
- **Decisiones que marcaron el camino:** el certificado guardado en ADJUDICADO (cambia el §4.7) y un solo buzón para enviar y recibir cotizaciones, para ahorrar.

## Fase 4.5 · Panel de administración y primera puesta en producción (2026-10-02 a 05)
- **Qué se construyó:**
  - El panel de administración, versión 1, con 46 funciones.
  - El portal del proveedor.
  - La ficha del comprador con indicadores.
  - La entrega 1 de Planifica.
  - Planes de procesos por lotes.
- **Producción:**
  - Primer despliegue en el VPS de Hostinger el 2026-10-02, con el dominio `adjudicado.tech`.
  - En producción el 2026-10-05.
  - Desde el 2026-10-07 el dominio principal es `adjudicadoapp.com`.
- **Errores importantes y lección:** el inicio de sesión de producción se cayó tras un despliegue (502). Lección: comprobar desde afuera después de cada despliegue.

## Simulaciones, pliego en cualquier formato y lotes (2026-10-04 a 10)
_Este tramo no tiene entradas en el §16 ni conversaciones guardadas. Se reconstruyó desde git y las notas._
- **Qué se construyó:**
  - **Primera y segunda simulación** con un agente que usa la app como un proveedor real. La segunda dejó 29 hallazgos, todos corregidos.
  - **El pliego en cualquier formato:** Word, Excel, fotos, ZIP, RAR y escaneos pesados, con herramientas aisladas y topes de tiempo.
  - **Limpieza nocturna** de procesos viejos de la DGCP.
  - **Respaldo remoto** cifrado y probado.
  - **Calificación de proveedores**, entregado contra contratado, y la ayuda con su glosario.
  - **Avisos que se notan y tablero que avanza solo:** la DGCP confirma cada 3 horas si la oferta se presentó, se ganó o se perdió.
  - **Procesos por lotes**, entregas 1 a 4, en producción el 2026-10-10.
- **Decisiones que marcaron el camino:**
  - El orden de construcción en líneas 0 a 10, con la seguridad al final (`docs/memoria-claude/seis-piezas-usuario-normal.md`).
  - Lo del usuario normal primero.
  - Las decisiones visuales se muestran dibujadas en el navegador antes de construir (2026-10-10).

## Facturación electrónica, en rama aparte (2026-10-11 y 12)
- **Qué se construyó:** en la rama `facturacion-ecf`, el motor del e-CF, el servidor y las pantallas (clientes, numeración, ítems en dos pisos y el interruptor apagada, en pruebas o activa).
- **Estado:** hecho en local, sin desplegar, con 3 decisiones pendientes de Gregory.

## Seguridad (2026-10-12 a 15)
- **Qué se hizo:**
  - Auditoría completa con la skill security-audit de Cloudflare: 24 fallas confirmadas, 5 pistas y 1 descartada. Se pausó en la PC local y se terminó en la nube (sesión 16).
  - Las 24 fallas están corregidas con su prueba.
  - La IP y los datos de entrada de los servidores salieron del repositorio. Desde entonces se entra por apodos de SSH y el CI vigila que no vuelvan.
  - La Fase A de endurecimiento quedó en producción.
  - **Escanor**, el vigilante que avisa por el panel, el correo y el teléfono.
- **Decisiones que marcaron el camino:**
  - No reescribir el historial de git.
  - La **regla de oro** (2026-10-15): revisar los fallos conocidos de todo lo que se instale y explicarlo en llano antes de instalar.

## Rediseño y documentos desde la DGCP (2026-10-16 a 21)
- **Qué se construyó:**
  - El rediseño completo del panel y del proceso por dentro.
  - Tu historial en la DGCP: contratos ganados, ofertas presentadas y la tasa de éxito («Win rate»).
  - Seis ajustes posteriores a la remodelación.
  - Traer los documentos de la empresa desde los ZIP públicos de la DGCP al archivo documental, sin IA: reglas fijas y Tesseract en una caja aislada. Los faltantes se suben en la misma fila.
- **Dónde:** la sesión 20, la primera en la nueva PC Windows, con el entorno local completo.
- **Estado:** en GitHub, sin desplegar.

## Método ALOIO (2026-10-27 y 28)
- **Qué se hizo:**
  - Se aplicó el método ALOIO v1: bitácora en `docs/bitacora/`, plan por fases en `docs/PLAN.md`, arranque automático y comandos `/iniciar-sesion` y `/cerrar-sesion`.
  - Se quitó GSD, que nunca se usó.
  - El asistente pasó a llamarse «Ego Adjudicado».
- **Decisiones:** D-0001, D-0002 y D-0003.
- **Qué se aprendió para el método:**
  - Un proyecto grande que ya tenía su propia rutina se adapta sin partir su especificación: se dejan enlaces de lo viejo a lo nuevo.
  - Las conversaciones de una PC anterior se pierden si no se copian antes de cambiar de equipo.
