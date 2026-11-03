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
| Incidentes | Tengen y Gojo; escalamientos al jefe y a Ego | D-0085, D-0149 (WEB) |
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
| 2 | Las políticas de la empresa y del sistema (lista completa abajo); primero las de prioridad 1, firmadas por Gregory | todas | Kurapika | falta |
| 3 | Inventario de activos (servidores, repositorios, cuentas, datos de clientes) con dueño y nivel: pública, interna o confidencial | 27001 | Gojo y Komugi | falta |
| 4 | Inventario de sistemas de IA (Ego y cada agente: modelo, proveedor y para qué) | 42001 | Netero | falta (el registro de construcción, D-0137 (WEB), es la base) |
| 5 | Registro de riesgos con su tratamiento (y, al certificar, la declaración de aplicabilidad) | 27001 | Gojo | falta |
| 6 | Evaluación de impacto de la IA: a quién afecta si Ego o un agente se equivoca | 42001 | Gojo y Kurapika | falta |
| 7 | Plan de continuidad (servidor caído, PC perdida, falla de Anthropic) y **prueba de restaurar** los respaldos | 27001 | Gojo y Tengen | falta |
| 8 | Registro de tratamiento de datos personales y acuerdo de encargado con cada cliente | 27701 y Ley 172-13 | Kurapika y Cheadle | falta |
| 9 | Plazos de guarda y borrado de cada tipo de información | todas | Kurapika | falta (ya era FALTA en D-0118 (WEB)) |
| 10 | Lista de proveedores críticos (Hostinger, Anthropic, Google, GitHub, Telegram) y qué datos ve cada uno | 27001 y 42001 | Kurapika | falta |
| 11 | Auditoría interna una vez al año y revisión de la dirección (Gregory y Yan) con acta | todas | Netero | falta |
| 12 | Objetivos medibles de seguridad e IA, y capacitación de las personas que se contraten (forma prevista: la entrega 1 de ALOIO Academy, formación interna con registro de quién se formó, D-0168 (WEB)) | todas | Netero | falta |

**Se reutiliza para la DGII:** las piezas 2, 7, 8 y la bitácora de eventos son las mismas que pide la DGII para ser proveedor de facturación electrónica (`estudio/formalizacion.md`, D-0078). Se escriben una sola vez.

## Políticas de la empresa y del sistema (D-0147 (WEB))
Lista completa (2026-11-02). «Regla» = ya existe como regla en el cerebro y falta escribirla como política. **Prioridad 1** = antes del primer cliente y de la SRL (sirven a la vez a clientes, DGII e ISO). Las de privacidad, términos, propiedad del trabajo y encargado de tratamiento las revisa un **abogado dominicano** antes de publicarse.

### 1. Seguridad e IA (ISO 27001 y 42001)
| Política | Estado | Prioridad | Base sugerida |
| --- | --- | --- | --- |
| Seguridad de la información (la principal) | falta (la pide la DGII) | **1** | JupiterOne (`program`, `corp-gov`) |
| Uso de IA y de agentes (qué hace la IA sola, qué aprueba un jefe, qué aprueba Gregory) | regla (D-0057) | **1** | Propia |
| Continuidad y contingencia | falta (la pide la DGII) | **1** | JupiterOne (`bcdr`) |
| Control de acceso y claves | regla | 2 | JupiterOne (`access`) |
| Incidentes | parcial | 2 | JupiterOne (`ir`, `breach`) |
| Respaldo y recuperación, con prueba de restaurar | parcial (la pide la DGII) | 2 | JupiterOne (`bcdr`) |
| Registro de actividad (bitácora de eventos) | existe (la pide la DGII) | 2 | Propia (D-0067, D-0116 (WEB)) |
| Desarrollo seguro y cambios | regla | 2 | JupiterOne (`sdlc`) |
| Proveedores y software de terceros | parcial | 2 | JupiterOne (`vendor`) |
| Clasificación de la información | falta | 2 | JupiterOne (`data-mgmt`) |
| Guarda y borrado | falta | 2 | JupiterOne (`data-mgmt`) |
| Uso aceptable de cuentas y equipos | falta | 3 | JupiterOne |

### 2. Privacidad (Ley 172-13 e ISO 27701)
| Política | Estado | Prioridad | Base sugerida |
| --- | --- | --- | --- |
| Privacidad pública en la web | falta (la pide la DGII) | **1** | Basecamp (`privacy`) |
| Acuerdo de encargado de tratamiento con cada cliente | falta | **1** | Propia, con abogado |
| Aviso de cookies | falta | 2 | — |
| Atención a personas que piden ver, corregir o borrar sus datos | falta | 2 | JupiterOne (`privacy`) |

### 3. Clientes y servicios
| Política | Estado | Prioridad | Base sugerida |
| --- | --- | --- | --- |
| Términos y condiciones del servicio | falta | **1** | Basecamp (`terms`) |
| Diagnóstico de 50 USD | regla | **1** | Propia (`estudio/servicios-y-precios.md`) |
| Confidencialidad con clientes | falta | **1** | Propia, con abogado |
| Propiedad del trabajo entregado (de quién es el código, qué se reutiliza) | falta | 2 | Basecamp (`ownership`) |
| Mantenimiento y garantía (arreglo contra cambio nuevo) | regla; falta revisión de abogado | 2 | Propia |
| Niveles de servicio (tiempos de respuesta y vías de asistencia) | falta (la pide la DGII) | 2 | — |
| Casos públicos solo con permiso escrito | regla | 3 | Propia |
| Términos de uso y privacidad propios de ADJUDICADO | revisar qué tiene hoy | 2 | Basecamp, cancelación y reembolsos |

### 4. Internas
| Política | Estado | Prioridad | Base sugerida |
| --- | --- | --- | --- |
| Código de ética (incluido el uso ético de la IA) | falta | 2 | — |
| Conflicto de intereses (por ejemplo, Sterling como proveedor y futura competencia) | falta | 2 | — |
| Gastos y compras | regla (nivel 1) | 3 | Propia |
| Marca y redes | regla (`voz/`, lo prohibido) | 3 | Propia |
| Equipos y trabajo remoto | falta | 3 | JupiterOne (`mdm`) |
| Riesgo de inversión de Pixel Fund | existe en sus reglas | 3 | Propia |
| Al contratar: reglamento interno, confidencialidad de empleados, propiedad intelectual y capacitación | más adelante | al contratar | GitHub (acuerdo de propiedad intelectual de empleados) |

### Repositorios de apoyo (revisados el 2026-11-02)
| Repositorio | Licencia | Para qué |
| --- | --- | --- |
| `JupiterOne/security-policy-templates` (último cambio 2025-12-09) | CC BY-SA 4.0: citar el origen; si se comparte la versión adaptada (por ejemplo, a un cliente), lleva la misma licencia | Unas 25 plantillas de seguridad: acceso, activos, continuidad, incidentes, filtraciones, datos, privacidad, riesgos, desarrollo seguro, proveedores, vulnerabilidades, auditoría, gobierno |
| `basecamp/policies` | CC BY 4.0: citar a Basecamp | Términos, privacidad, cancelación, reembolsos, seguridad, uso indebido y propiedad de los datos, en lenguaje claro |
| `github/balanced-employee-ip-agreement` | CC0: uso libre | Acuerdo de propiedad intelectual con empleados, para cuando se contrate |
| `intuitem/ciso-assistant-community` (actualizado el 2026-11-02) | AGPL-3.0: solo como programa aparte, sin modificarlo | Programa para gestionar riesgos, controles y auditorías contra más de 150 marcos (ISO 27001 entre ellos; ISO 42001 sin confirmar). Candidato para llevar este mapa y para el servicio de preparación ISO |

Todas son puntos de partida pensados para EE. UU. y Europa: se adaptan a la Ley 172-13 y a cómo trabaja ALOIO.

## Para clientes
- **Todo lo que ALOIO construye para un cliente** se entrega con su propio mapa de cumplimiento, a partir de la plantilla `estudio/metodo-aloio/plantillas/cumplimiento-iso.md`: qué cubre lo entregado, qué le queda a la empresa y qué pruebas deja el sistema.
- **El paquete completo** (una empresa como ALOIO, idea Kage Bunshin) se entrega **lista para ISO 27001, 42001 y 27701**: con estas mismas piezas hechas para el cliente. Es una de las piezas imprescindibles de esa idea.
- **ALOIO no certifica:** solo una certificadora acreditada puede. ALOIO deja a la empresa preparada (servicio en `estudio/ideas/preparacion-iso-para-clientes.md`).
