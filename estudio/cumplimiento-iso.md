# Mapa de cumplimiento ISO de ALOIO (D-0145 (WEB))

_Creado el 2026-11-01. Lo cuidan **Kurapika** (políticas y privacidad), **Gojo** (riesgos y continuidad) y **Netero** (auditoría interna y mejora). Se revisa en la revisión de la dirección (una vez al año) y cada vez que se termina una pieza grande del sistema._

## La regla (Gregory, 2026-11-01)
«Debemos estar pendientes siempre, en nuestra construcción, de construirnos capacitados para las ISO, y cuando construyamos para clientes, lo mismo. Si un día nos llega un cliente que quiere el paquete completo, o sea una empresa como ALOIO, debemos construírsela de manera que quede capacitada para las ISO.»

- **ALOIO no está certificado.** Se construye **alineado** con las normas. Nunca se dice «certificado» (ni en la web, ni a clientes, ni en propuestas) hasta tener el certificado de una entidad acreditada. Se puede decir «diseñado siguiendo los requisitos de ISO 27001 e ISO 42001».
- **Normas que se siguen:**
  - **ISO/IEC 27001:** seguridad de la información.
  - **ISO/IEC 42001:** gestión de la IA (la única norma de IA que se puede certificar).
  - **ISO/IEC 27701:** privacidad de datos personales (va de la mano con la Ley 172-13 de RD).
- **Certificar ALOIO:** cuando haya ingresos o un cliente grande lo pida (primero 42001, o 27001 si el cliente pide seguridad). Referencia de costo para 1 a 10 personas: entre 6.000 y 12.000 USD el primer año, más revisiones anuales y recertificación a los 3 años (fuentes en D-0145 (WEB)). Decisión de gasto: nivel 1.

## Lo que ya existe
| Requisito común | Qué tiene ALOIO | Dónde |
| --- | --- | --- |
| Liderazgo y roles | Gregory decide; niveles de aprobación; Gojo y Kurapika pueden frenar | D-0057, D-0096, `estudio/organigrama-empresa.md` |
| Control de acceso y claves | Claves cifradas (`systemd-creds`), puerta única, aprobación sellada, verificación en dos pasos en Telegram, prueba automática contra claves en el repositorio | D-0108, D-0116 (WEB), D-0117 (WEB), `central/tests` |
| Registro de actividad | Camino de cada respuesta; registro de acciones con «quién lo inició» | D-0067, D-0116 (WEB) |
| Incidentes | Tengen y Gojo; escalamientos al jefe y a Ego | D-0085, D-0119 (WEB) |
| Respaldos | El vigía avisa si un respaldo falla | `estudio/resumenes-del-vigia.md` |
| Proveedores y software de terceros | Fallos conocidos antes de instalar, revisión de licencias, SkillSpector, IA que no entrena con los datos | Regla de oro, D-0092, D-0094, D-0082 |
| Desarrollo seguro | TDD, revisiones, auditorías de seguridad | Método ALOIO, fichas de Construcción y Seguridad |
| Mejora continua | Ciclo de aprendizaje; `ERRORES.md` | D-0124 (WEB) |
| Control de documentos | Todo versionado en GitHub con su historia | Método ALOIO |
| IA responsable (42001) | Examen de Ego; aprobación humana; lo de afuera es dato; los números los calcula el código | D-0134 (WEB), D-0057, D-0051, D-0046 |

## Lo que falta
| # | Pieza | Norma | Dueño | Estado |
| --- | --- | --- | --- | --- |
| 1 | Alcance escrito del sistema de gestión (qué cubre: Ego, central, productos, servicios; qué queda fuera) | todas | Kurapika | falta |
| 2 | Tres políticas cortas firmadas por Gregory: seguridad, uso de IA y privacidad (la de privacidad ya estaba pendiente por la Ley 172-13) | todas | Kurapika | falta |
| 3 | Inventario de activos (servidores, repositorios, cuentas, datos de clientes) con dueño y nivel: pública, interna o confidencial | 27001 | Gojo y Komugi | falta |
| 4 | Inventario de sistemas de IA (Ego y cada agente: modelo, proveedor y para qué) | 42001 | Netero | falta (el registro de construcción, D-0137 (WEB), es la base) |
| 5 | Registro de riesgos con su tratamiento (y, al certificar, la declaración de aplicabilidad) | 27001 | Gojo | falta |
| 6 | Evaluación de impacto de la IA: a quién afecta si Ego o un agente se equivoca | 42001 | Gojo y Kurapika | falta |
| 7 | Plan de continuidad (servidor caído, PC perdida, falla de Anthropic) y **prueba de restaurar** los respaldos | 27001 | Gojo y Tengen | falta |
| 8 | Registro de tratamiento de datos personales y acuerdo de encargado con cada cliente | 27701 y Ley 172-13 | Kurapika y Cheadle | falta |
| 9 | Plazos de guarda y borrado de cada tipo de información | todas | Kurapika | falta (ya era FALTA en D-0118 (WEB)) |
| 10 | Lista de proveedores críticos (Hostinger, Anthropic, Google, GitHub, Telegram) y qué datos ve cada uno | 27001 y 42001 | Kurapika | falta |
| 11 | Auditoría interna una vez al año y revisión de la dirección (Gregory y Yan) con acta | todas | Netero | falta |
| 12 | Objetivos medibles de seguridad e IA, y capacitación de las personas que se contraten | todas | Netero | falta |

**Se reutiliza para la DGII:** las piezas 2, 7, 8 y la bitácora de eventos son las mismas que pide la DGII para ser proveedor de facturación electrónica (`estudio/formalizacion.md`, D-0078). Se escriben una sola vez.

## Para clientes
- **Todo lo que ALOIO construye para un cliente** se entrega con su propio mapa de cumplimiento, a partir de la plantilla `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`: qué cubre lo entregado, qué le queda a la empresa y qué pruebas deja el sistema.
- **El paquete completo** (una empresa como ALOIO, idea Kage Bunshin) se entrega **lista para ISO 27001, 42001 y 27701**: con estas mismas piezas hechas para el cliente. Es una de las piezas imprescindibles de esa idea.
- **ALOIO no certifica:** solo una certificadora acreditada puede. ALOIO deja a la empresa preparada (servicio en `estudio/ideas/preparacion-iso-para-clientes.md`).
