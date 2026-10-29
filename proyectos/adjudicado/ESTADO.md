# Estado del proyecto

_Última actualización: 2026-10-28 15:45 · por: cierre de la sesión del 2026-10-28 (Claude Code, PC Windows de Gregory)_

- **Proyecto:** ADJUDICADO, la app para proveedores del Estado dominicano. Va de descubrir la licitación en la DGCP a cobrar, pasando por la oferta, la firma y la factura.
- **Repositorio:** `gregorymorillo15-cloud/adjudicado` (privado). Rama de trabajo: `claude/cool-faraday-2am4l8`, unida a `main`.
- **Tipo:** producto propio.
- **Agente del proyecto:** Ego Adjudicado.
- **Fase del ciclo ALOIO (0 a 8):** 6, construcción con pruebas. También hay partes en 8: producción en `adjudicadoapp.com` desde el 2026-10-05.
- **Fase del plan (`docs/PLAN.md`):** las fases 0, 1 y 4 están cerradas. La 2 va al 96 %, la 3.5 al 87 %, la 3.6 al 88 %, la 3 al 67 % y la 4.5 al 50 %. Las fases 1.5 (Stripe) y 1.6 (e-CF) no están empezadas en el plan principal.
- **Semáforo:** amarillo. La última tarea comprobada fue el 2026-10-21 (hace 7 días). Hoy solo se ordenó el método.

## Qué funciona hoy
- **En producción (`adjudicadoapp.com`)**, con la versión de mediados de octubre:
  - radar de la DGCP, búsquedas, Planifica y tablero que avanza solo;
  - inventario, lectura del pliego en cualquier formato y los 17 documentos de la oferta;
  - firma, cotizaciones a proveedores con su portal, y contrato, entregas y cobros;
  - varias empresas y roles;
  - panel de administración v1;
  - Escanor y el endurecimiento de seguridad (Fase A).
- **En GitHub, sin desplegar:**
  - el rediseño completo del panel;
  - el historial en la DGCP;
  - los seis ajustes de la remodelación;
  - traer los documentos de la empresa desde la DGCP al archivo documental;
  - el nombre «Ego Adjudicado».

## Qué se hizo desde la última revisión
- Se trajo de GitHub el kit del método ALOIO v1 y se aplicó completo (D-0001).
- Se quitó GSD (D-0002).
- El asistente se llama «Ego Adjudicado» (D-0003). En el celular, su botón redondo dice «Ego».
- Se escribieron `docs/PLAN.md`, la bitácora y la historia de construcción.
- Las 2 conversaciones que hay en la PC se copiaron limpias a `aloio-historial/adjudicado/` y se subieron. Desde hoy se hace en cada cierre de sesión (D-0004).
- Gregory decidió que hoy solo se ordena el flujo de trabajo para unificar la información con el cerebro: no se despliega nada.

## Próximos pasos
1. **Desplegar en producción** lo que está en GitHub (rediseño, historial DGCP, documentos desde la DGCP y Ego Adjudicado). Antes, la copia de seguridad (`adjudicado-respaldo`). Gregory pidió esperar (2026-10-28); no desplegar hasta su «sí».
2. Mirar en el navegador el botón de Ego Adjudicado en computadora y celular. Esta vez no se comprobó a simple vista.
3. Rediseñar la página pública (landing) con `taste-skill`, mostrándola dibujada antes.
4. Instalar LibreOffice y Ghostscript en la PC Windows (revisando antes sus fallos conocidos) para cerrar E-0001.

## Bloqueos
- Ninguno.

## Decisiones pendientes de Gregory
- Si se despliega ya y cuándo.
- Las 3 decisiones de la facturación electrónica (rama `facturacion-ecf`, ver `docs/memoria-claude/ecf-xml-plantilla.md`).
- Qué hacer más adelante con las ~20 skills de video (Hyperframes) de `.claude/skills/`. Por ahora se quedan (D-0005).
- Pendientes de seguridad: la frase de paso de las llaves (falta la USB), mudar el vigía fuera de Hostinger (~noviembre) y el buzón alertas@.

## Riesgos y errores abiertos
- E-0001: 30 pruebas unitarias y 2 completas fallan en esta PC por falta de LibreOffice y Ghostscript. No son regresiones: en el CI pasan.

## Pruebas
- Unitarias del 2026-10-28 (`npm test`):
  - backend: 1.792 pasan, 30 fallan (E-0001) y 12 se saltan;
  - web: 908 pasan;
  - los otros paquetes: 128 pasan.
- Completas: `npm run test:e2e -w @adjudicado/backend`. Hoy se corrieron las de IA y pliego: 69 de 71 pasan; las 2 que fallan son E-0001. Necesitan PostgreSQL y Memurai encendidos (ver E-0001).
- Tipos (`npm run typecheck`), estilo del código (`npm run lint`) y el control de datos de servidor: sin errores.

## Gasto en IA del mes
- FALTA: no se mide todavía desde la bitácora. El panel de administración tiene la pantalla de IA.

## Dónde está todo
- Plan: `docs/PLAN.md`. Tareas finas: `PROYECTO.md`.
- Especificación: `PROYECTO.md` y `ESPECIFICACION_TECNICA.md`. Producto y diseño: `PRODUCT.md` y `DESIGN.md`.
- Historia: `docs/bitacora/historia.md`.
- Diseños y planes de cada entrega: `docs/superpowers/specs/` y `docs/superpowers/plans/`.
- Seguridad: `auditoria-seguridad/run-1/REPORT.md`.
- Archivo histórico: `docs/memoria-claude/` (notas hasta el 2026-10-21), el §16 de `PROYECTO.md` (sesiones 1 a 21) y `VITACORA_ERRORES.md`.
