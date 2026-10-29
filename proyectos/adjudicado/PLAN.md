# Plan del proyecto · ADJUDICADO

Cada fase termina solo cuando se cumple su **«Terminado significa»**. No se empieza una fase sin cerrar la anterior, salvo que Gregory lo autorice. Una tarea se marca `[x]` solo cuando su prueba pasó.

Esta es la **vista por fases** (la que lee Ego). Las tareas finas, con sus casillas, siguen en [`PROYECTO.md`](../PROYECTO.md): cada fase enlaza a su sección. El porcentaje sale de contar las casillas marcadas en esa sección (cuenta del 2026-10-28).

ADJUDICADO es un producto propio: no hay hitos de cobro a cliente. Las fases no se construyeron en orden estricto. Gregory fue autorizando adelantar partes de fases posteriores (por ejemplo, la 3.5 y la 4 antes de la 1.5).

## Fases de construcción

### Fase 0 · Setup inicial · 100 %
Sección: `PROYECTO.md` §5 «FASE 0 — Setup inicial». 12 de 12 tareas. Cerrada el 2026-09-23.

**Terminado significa**: un usuario puede registrarse, iniciar sesión desde la web, e iniciar sesión con las mismas credenciales desde el instalable compilado localmente. ✅ Comprobado por Gregory.

### Fase 1 · MVP: Radar y tablero básico · 100 % de casillas
Sección: `PROYECTO.md` §6 «FASE 1 — MVP: Radar + Pipeline básico». 15 de 15 tareas.

**Terminado significa**: un usuario puede ver licitaciones reales o de prueba, filtrarlas, tomar una, y verla moverse en el tablero.

### Fase 1.5 · Cobro de membresías (Stripe) · 0 %
Sección: `PROYECTO.md` §6.5. 0 de 12 tareas. No iniciada.

**Terminado significa**: una empresa puede suscribirse, pagar, y tener acceso a la app activado automáticamente; si el pago falla o se cancela, el acceso se ajusta solo, sin intervención manual.

### Fase 1.6 · Facturación electrónica (e-CF) · 0 % en `PROYECTO.md`
Sección: `PROYECTO.md` §6.6. 0 de 13 casillas marcadas. Hay un avance fuera del plan principal: la rama `facturacion-ecf` tiene el motor, el servidor y las pantallas hechos en local, sin desplegar y con 3 decisiones pendientes (ver `docs/memoria-claude/ecf-xml-plantilla.md`).

**Terminado significa**: cualquier empresa cliente puede emitir un e-CF real y válido ante DGII desde ADJUDICADO, cumpliendo la Ley 32-23, sin necesidad de que los módulos de inventario, IA o firma digital estén terminados todavía.

### Fase 2 · Documentos con IA, inventario UNSPSC y checklist · 96 %
Sección: `PROYECTO.md` §7. 24 de 25 tareas. Falta descontar el inventario al facturar (espera la Fase 1.6).

**Terminado significa**: al tomar una licitación, el sistema genera automáticamente un porcentaje alto del paquete de oferta y muestra un checklist que avanza solo en los pasos que le corresponden.

### Fase 3 · Firma digital local · 67 %
Sección: `PROYECTO.md` §8. 4 de 6 tareas. Faltan la solicitud de fianza automática y el conector RNC/TSS (y probar con un certificado real).

**Terminado significa**: un usuario puede llevar un proceso desde tomado hasta firmado sin salir de la aplicación, salvo los puntos manuales ya documentados (presentación en el portal SECP, aprobación de la firma, emisión de la fianza por la aseguradora).

### Fase 3.5 · Solicitud de cotización a proveedores · 87 %
Sección: `PROYECTO.md` §9.5. 26 de 30 tareas. Faltan: correo desde la cuenta propia del usuario, WhatsApp Business, estado de entrega por proveedor y el archivo completo de cada solicitud.

**Terminado significa**: un usuario puede tomar un proceso sin tener stock propio, generar y enviar una solicitud de cotización segmentada a sus proveedores de confianza por el canal que elija, recibir cotizaciones sin que se vean entre sí, comparar rentabilidad, y generar la orden de compra ganadora, todo sin salir de la aplicación salvo la aprobación explícita de envío.

### Fase 3.6 · Cierre del ciclo después de ganar · 88 %
Sección: `PROYECTO.md` §9.6. 14 de 16 tareas. Faltan: firmar el contrato con la firma digital y la factura automática al marcar una entrega conforme (espera la Fase 1.6).

**Terminado significa**: un proceso puede seguirse de principio a fin, desde el descubrimiento hasta que el dinero está efectivamente cobrado, con el checklist reflejando el avance real en cada tramo, incluido el post-adjudicación.

### Fase 4 · Roles, varias empresas, auditoría y precios · 100 %
Sección: `PROYECTO.md` §10. 10 de 10 tareas. Cerrada el 2026-10-02.

**Terminado significa**: el producto está funcionalmente completo según el diseño acordado (en lo que toca a esta fase).

### Fase 4.5 · Panel de administración · 50 %
Sección: `PROYECTO.md` §10.5. 10 de 20 tareas. La versión 1 está hecha (46 funciones). Faltan la versión 2, la 3 (con Stripe), los tiquetes con agente de IA y los borradores de políticas.

**Terminado significa** (versión 1): una persona del equipo, con sus dos pasos, puede atender a un cliente de punta a punta sin tocar el código ni la base: encontrarlo, ver qué usa, crearle la cuenta, devolverle el acceso, suspenderlo, cambiarle el plan y responderle un reporte; y sabe de un vistazo si algo de la plataforma se cayó.

## Trabajo transversal (no es una fase que se cierra)

- **Web pública e instalable** (`PROYECTO.md` §1.1). La landing es una versión funcional; su rediseño está propuesto como siguiente paso. **Terminado significa**: un usuario en Windows y uno en Mac descargan cada uno su instalador desde el mismo sitio, lo instalan sin advertencias del sistema operativo e inician sesión con el mismo usuario de la web.
- **Seguridad** (`PROYECTO.md` §12 y `auditoria-seguridad/CONTINUAR.md`). La auditoría encontró 24 fallas: las 24 están corregidas y las 5 pistas resueltas, todo en producción (`auditoria-seguridad/run-1/REPORT.md` §10). La Fase A y Escanor están en producción desde el 2026-10-15. Pendientes: la frase de paso de las llaves (falta la USB), mudar el vigía fuera de Hostinger (~noviembre) y el buzón alertas@.
- **Orden de construcción aprobado por Gregory** (líneas 0 a 10): ver `docs/memoria-claude/seis-piezas-usuario-normal.md`.

## Ideas para después (no comprometidas)
- Unlimited-OCR como pre-lector de escaneos (`docs/memoria-claude/unlimited-ocr.md`).
- Prueba con agentes que simulan usuarios en producción (`docs/memoria-claude/pendiente-prueba-carga.md`).
