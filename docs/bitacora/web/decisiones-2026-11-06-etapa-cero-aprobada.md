# Decisiones de ALOIO del 6 de noviembre de 2026: la etapa cero completa entra al método (D-0189 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`; última de la PC D-0186; última de la web D-0188 (WEB), del mismo día, a las 22:30 del 2026-11-06). Completa D-0183.

## D-0189 (WEB) · 2026-11-06 · La etapa cero completa: piezas por fase, texto para el método y regla propia de pruebas de IA
Gregory leyó la comprobación de fuentes (`estudio/investigaciones/2026-11-06-etapa-cero-comprobacion.md`) y la propuesta (`docs/propuestas/2026-11-06-etapa-cero/metodologia-etapa-cero.md`). Gregory: «Bien, apruebo tu trabajo».

1. **Se aprueba el reparto de las 12 piezas por fase**:
   - fase 0: P01 y P02;
   - fase 1: P11;
   - fase 2: P03, P04, P06, P07, P08 y P10;
   - fase 3: P05;
   - fase 4: P09;
   - fase 5: P12;
   - las 6 puertas se revisan al cerrar la fase 5.
   Se aprueba también el texto propuesto para `estudio/metodologia.md`.
2. **Se aprueban los cuatro cambios del kit:** plantilla de especificación (P01 a P10), lista de cierre de las 6 puertas, plan con «archivos que toca», «comandos que la comprueban» y «cómo se deshace», y los dos ganchos de protección (frenar si falla una prueba y proteger archivos), que pasan por ANBU 9.
3. **Regla propia de ALOIO para productos con IA:** al menos **20 casos de prueba** antes de abrir el producto a usuarios reales, sacados de fallos reales y de las pruebas a mano, y uno más con cada error nuevo. Se dice siempre como regla de ALOIO: Anthropic recomienda **empezar** con 20 a 50, pero no exige un mínimo.
4. **Sigue pendiente, sin apuro:** si el diagnóstico de 50 USD entrega las primeras piezas (P01, P02 y P04). Se decide después de revisar los dos kits de diagnóstico que le regalaron a Gregory (`estudio/investigaciones/2026-11-06-kits-diagnostico.md`).
- **Provisional:** sí, «por ahora», como todo lo aprobado.

**Para aplicar en VS Code** (con su rama de trabajo, D-0159):
- `docs/bitacora/DECISIONES.md`: copiar D-0189 (WEB) y marcar el punto 3 de D-0183 como hecho.
- `estudio/metodologia.md`: agregar la sección «La etapa cero completa» con el texto de la propuesta y subir la versión del método.
- Kit del método: las plantillas nuevas y el cambio de `PLAN.md` y del gancho, con las pruebas de ANBU 4 y la revisión de ANBU 9; llega a los proyectos con la próxima versión del kit.
- `docs/bitacora/ESTADO.md`: quitar el pendiente 4 (etapa cero) de la próxima sesión, salvo aplicar esta decisión.
