# Decisiones de ALOIO del 1 de noviembre de 2026: construir listos para las ISO (D-0145 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0144 (WEB), a las 21:05 del 2026-11-01). Rama `ampliar-agentes`.

## D-0145 (WEB) · 2026-11-01 · ALOIO y todo lo que construye para clientes, listos para ISO 27001, 42001 y 27701
Gregory: «Quiero, aunque no [certificarnos todavía], construir pensando en estar capacitados para las ISO que necesitamos.» Y después: «Debemos estar pendientes siempre en nuestra construcción de construirnos capacitados para las ISO, y cuando construyamos para clientes, lo mismo. Si un día nos llega un cliente que quiere el paquete completo, o sea una empresa como ALOIO, debemos construírsela de manera que quede capacitada para las ISO.»

**Lo investigado (2026-11-01):**
- La certificación ISO se le da a la **empresa** (a su sistema de gestión), no a un programa. Antes hace falta la SRL registrada.
- **ISO/IEC 27001** (seguridad de la información): en RD hay pocas; cuando el Ministerio de Energía y Minas y el OC-SENI la recibieron, la Presidencia informó solo cinco certificados en el país (fuente: presidencia.gob.do). Aenor Dominicana certifica en el país.
- **ISO/IEC 42001** (gestión de la IA, publicada en diciembre de 2023): la única norma de IA que se puede certificar; se integra con 9001 y 27001.
- **ISO/IEC 27701** (privacidad): amplía la 27001 y va de la mano con la Ley 172-13 (Asociación Cibao la tiene).
- **Costo de referencia** para una empresa de 1 a 10 personas: entre 6.000 y 12.000 USD el primer año (consultoría y auditoría, fuente: Factorial 2026), más revisiones anuales y recertificación completa a los 3 años. Toma de 3 a 6 meses. No es realista con el presupuesto actual (menos de 500 USD).

### 1. La regla
- **ALOIO se construye alineado** con ISO/IEC 27001, 42001 y 27701. Cada pieza nueva (Ego, agentes, productos) se diseña pensando en lo que pedirían esas normas.
- **Todo lo que ALOIO construye para un cliente** sale igual, con su propio mapa de cumplimiento (plantilla nueva del método).
- **El paquete completo** (replicar ALOIO en otra empresa, idea Kage Bunshin) se entrega **listo para las tres normas**. Pasa a ser pieza imprescindible de esa idea.
- **Nunca se dice «certificado»** hasta tener el certificado de una entidad acreditada; sí se puede decir «diseñado siguiendo los requisitos de ISO 27001 e ISO 42001». Decir otra cosa dañaría la confianza que vende ALOIO.
- **Certificar ALOIO:** cuando haya ingresos o un cliente grande lo pida; primero 42001, o 27001 si el cliente pide seguridad. Es gasto: nivel 1.

### 2. Lo que se creó
- **`estudio/cumplimiento-iso.md`:** el mapa de ALOIO. Lo que ya existe (10 requisitos cubiertos: liderazgo y roles, control de acceso, registro, incidentes, respaldos, proveedores, desarrollo seguro, mejora continua, control de documentos, IA responsable) y las **12 piezas que faltan**, con su norma y su dueño:
  1. alcance escrito; 2. tres políticas firmadas por Gregory (seguridad, IA y privacidad); 3. inventario de activos con niveles; 4. inventario de sistemas de IA; 5. registro de riesgos; 6. evaluación de impacto de la IA; 7. plan de continuidad con prueba de restaurar respaldos; 8. registro de datos personales y acuerdos de encargado; 9. plazos de guarda y borrado; 10. proveedores críticos; 11. auditoría interna anual y revisión de la dirección (Gregory y Yan); 12. objetivos medibles y capacitación.
  - **Dueños:** Kurapika (políticas y privacidad), Gojo (riesgos y continuidad), Netero (auditoría interna y mejora).
  - **Se reutiliza para la DGII:** las piezas 2, 7, 8 y la bitácora son las que pide la DGII para ser proveedor de facturación electrónica (D-0078).
- **`estudio/metodo-aloio/plantillas/cumplimiento-iso.md`:** plantilla para cada proyecto de ALOIO o de un cliente.
- **Idea a futuro `estudio/ideas/preparacion-iso-para-clientes.md`:** servicio para dejar a las empresas listas para certificarse (ALOIO prepara; no certifica). Pieza que falta: una credencial personal de Gregory, como «Lead Implementer» de 27001 o 42001.
- **Kage Bunshin:** pieza nueva «entregar la empresa lista para ISO».

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): sí, a Kage Bunshin y a la auditoría de agentes de IA; y da origen a la idea de preparación ISO.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0145 (WEB).
- `CLAUDE.md` del cerebro: una línea en «Cómo decido» o en las reglas: «Todo se construye listo para ISO 27001, 42001 y 27701 (mapa en `estudio/cumplimiento-iso.md`); nunca decir "certificado" sin certificado».
- `estudio/metodologia.md` y kit del método: la plantilla `cumplimiento-iso.md` se copia a cada proyecto nuevo y se pone al día al cerrar cada fase (junto con la subida de versión de D-0137 (WEB)).
- `docs/PLAN.md` y `estudio/plan-sistema-aloio.md`: las 12 piezas como tareas, empezando por las que también pide la DGII (2, 7, 8).
- Especificación de Ego: el inventario de sistemas de IA (pieza 4) sale del registro de construcción de agentes (D-0137 (WEB)).
- Fichas: Kurapika, Gojo, Netero y Cheadle, con sus piezas.
