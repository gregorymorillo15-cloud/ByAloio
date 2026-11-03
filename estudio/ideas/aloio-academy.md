# Idea a futuro: ALOIO Academy

_Guardada el 2026-10-31 (D-0125 (WEB)). Nombre: «ALOIO Academy»; el 2026-11-02 Gregory la llamó también «ByAloio Academy» (dictado: «Bayaloyo Academy») y se corrigió a «ALOIO Academy». FALTA: cuál de los dos queda._

## La idea (Gregory, 2026-10-31)
Un proyecto propio en el que lleva tiempo pensando, sin nada redactado todavía. Una **academia viva** que evoluciona, **totalmente impulsada por IA**: estudia las nuevas tendencias, crea lecciones con ellas y arma currículums completos, tipo universidad, con diplomados. Ejemplo de Gregory: si mañana sale un modelo de IA totalmente nuevo (por ejemplo, que calcule con luz en vez de con un procesador), la academia, sola y con sus agentes, investiga todo lo que sale sobre él y prepara lecciones bien estructuradas para enseñar su lógica. Es una **universidad activa de agentes**: los profesores son agentes que elaboran clases continuamente en distintos formatos. También serviría a la comunidad.

## Las entregas (Gregory, 2026-11-02, D-0168 (WEB))
La academia grande queda como meta; **primero se construye por entregas**:

1. **Entrega 1, solo para ALOIO (formación interna):** «un método de explicación y entrenamiento en lo que es ALOIO STUDIOS, para empleados». Ejemplo de Gregory: si mañana contrata a un humano como encargado del departamento de Construcción (por encima de Kakashi y los ANBU), en una sesión en la academia aprende **todo ALOIO: la filosofía, las políticas, cómo funciona el sistema y cómo operar los agentes**.
2. **Entrega 2, para los clientes:** después de crear una solución para una empresa (por ejemplo, un sistema de gestión), **enseñar a los usuarios de esa empresa a usar el software que diseñamos**.
3. **Después, la academia abierta:** la universidad viva de agentes de la idea original (ingenierías, IA, desarrollo de software, para todos).

### Piezas de la entrega 1
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| E1-1 | El contenido: filosofía, políticas, sistema, agentes y método | lista (como material) | El cerebro: `CLAUDE.md`, `estudio/empresa.md`, `estudio/organigrama-empresa.md`, `estudio/fichas/`, `estudio/metodologia.md`, `estudio/cumplimiento-iso.md` (políticas) |
| E1-2 | Convertir ese contenido en lecciones por puesto (encargado de Construcción, de Ventas…) | encontrada | `teach` de `mattpocock/skills` (D-0130 (WEB)), DeepTutor y OpenMAIC (abajo) |
| E1-3 | Comprobar que la persona aprendió (preguntas y práctica con los agentes) | encontrada | DeepTutor (preguntas y camino de dominio); el examen de los ANBU con 3 a 5 preguntas (D-0136 (WEB)) como modelo |
| E1-4 | Que las lecciones se pongan al día solas cuando cambia el cerebro | encontrada | Ego ya lee solo lo que cambió (fase 1, D-0119) |
| E1-5 | Acceso solo para personal de ALOIO: el material es interno y confidencial | falta | Cuentas y permisos; Kurapika |
| E1-6 | Registro de quién se formó, cuándo y con qué resultado | falta | Es evidencia para la ISO: la pieza 12 de `estudio/cumplimiento-iso.md` pide capacitar a las personas que se contraten |

### Piezas que añade la entrega 2
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| E2-1 | Lecciones de cada solución, hechas desde su documentación y su código | encontrada | Cada proyecto tiene su bitácora y su plan (método ALOIO); OpenMAIC y DeepTutor leen documentos |
| E2-2 | Videos que muestran el software funcionando | encontrada | Recordly (revisado el 2026-11-02, sin decisión) y Reels Studio |
| E2-3 | Espacio separado por cliente: un cliente nunca ve lo de otro | falta | Kurapika; ISO 27701 |
| E2-4 | Cómo se cobra: incluida en el proyecto o aparte | falta | FALTA de Gregory |

## Piezas necesarias

### Imprescindibles
| # | Pieza | Estado | Qué hay |
| --- | --- | --- | --- |
| 1 | Vigilar novedades y distinguir una tendencia real del ruido | encontrada | Kite y su vigilancia (D-0081); `lectura-web-ligera` con Lightpanda (D-0121 (WEB)); el ciclo de aprendizaje aplicado a temas (D-0124 (WEB)) |
| 2 | Investigar a fondo, con fuentes citadas | encontrada | Kite con `deep-research` y `grounded-citations` (Gedo Mazo); `busqueda-en-tres-pasos` (D-0150 (WEB)) |
| 3 | Armar currículums completos (cursos, rutas, diplomados) | encontrada | OpenMAIC: agente que planifica currículos de varias lecciones (en reserva) |
| 4 | Producir clases en varios formatos (diapositivas, voz, video, pizarra, preguntas) | encontrada | OpenMAIC (clases interactivas, exportación a PowerPoint o HTML); voces de agentes con Voicebox y Pipecat (D-0077); Reels Studio (motor propio de video); Diagram Design (D-0095) |
| 5 | Revisión de exactitud antes de publicar | encontrada (falta definir quién revisa los temas grandes) | `reporte-sin-adivinar` y la revisión desde cero de los jefes (D-0034); sugerencia: un experto humano para los temas grandes |
| 6 | Profesores como agentes con identidad propia | encontrada | `equipo-desde-archivo` (D-0149 (WEB)); personajes 3D del método de la oficina (D-0059 a D-0066) |
| 7 | Plataforma para alumnos (cuentas, avance, pagos) | encontrada (salvo los pagos) | DeepTutor: cuentas de alumno y de tutor (padre o encargado), varios usuarios aislados, avance, tablero de tareas, práctica diaria y banco de preguntas. OpenMAIC guarda el avance de cada alumno. Pagos: enlace de pago en RD sin decidir (D-0099) |
| 8 | Validez de los títulos («diplomado», «universidad») en RD | falta | Pregunta legal: con qué entidad y requisitos; Kurapika y Beans |
| 9 | Derechos de las fuentes: explicar con palabras propias, sin copiar cursos ni artículos | lista (como regla) | Regla de licencias de Desmonte (D-0092); caso `devops-exercises` (fuera por licencia, 2026-10-31); Cheadle revisa |

### Deseables
| Pieza | Estado | Qué hay |
| --- | --- | --- |
| Aulas en 3D donde se vea a los profesores | encontrada | El método de la oficina en 3D (Blender y los paquetes de Envato, D-0062); OpenMausBot y la oficina en vivo como referencia |
| Memoria de cada alumno (qué vio, qué le costó) | encontrada | `memoria-de-agente` (D-0122 (WEB)); DeepTutor: memoria en tres capas que se puede ver y corregir, y «camino de dominio» que no deja avanzar sin dominar cada tema |
| Tutor personal por Telegram o WhatsApp | encontrada | DeepTutor («Partners» en 15 canales de mensajería, entre ellos Telegram y WhatsApp) |
| Que la academia aprenda de sus propios errores | encontrada | `ciclo-de-aprendizaje` (D-0124 (WEB)) |
| Comunidad (foros, preguntas entre alumnos) | falta | — |
| Lectura de documentos, audio y video para crear lecciones | encontrada | OpenMAIC (extrae texto de documentos, audio y video) |

## Piezas encontradas (fuentes)
| Fecha | Qué | Fuente y licencia | Pieza | Dónde se revisó |
| --- | --- | --- | --- | --- |
| 2026-10-31 | Orkas: agentes con skills para video (narración, presentadores IA, subtítulos, recrear un video de referencia), voz, diapositivas e imágenes, más un investigador con fuentes | `Orkas-AI/Orkas`, MIT (revisar cada skill) | 2, 4 (otra fuente) | Web, 2026-10-31 |
| 2026-10-31 | DeepTutor: tutor personal que se adapta al alumno (investigación con fuentes, libros «vivos» que se arman y actualizan, preguntas y exámenes, camino de dominio, lecciones en video narradas, resumen en audio, lectura de videos de YouTube) | `HKUDS/DeepTutor`, Apache 2.0, Python, v1.7.0 del 2026-10-28 | 2, 3, 4, 7 (salvo pagos), memoria del alumno, tutor por mensajería | Web, 2026-10-31 |
| 2026-10-31 | `teach`: enseñar en varias sesiones con el motivo del alumno, lecciones en HTML, fuentes de confianza y registros de lo aprendido | `mattpocock/skills`, MIT | 3, memoria de cada alumno (deseable) | D-0130 (WEB) (reserva) |
| 2026-10-31 | OpenMAIC: clases interactivas con profesor y compañeros IA | `THU-MAIC/OpenMAIC`, MIT | 3, 4, alumnos (7, parcial), lectura de documentos | Web, 2026-10-31 (reserva) |
| 2026-10-30 | Lightpanda: leer la web barato y con guiones sin IA | `lightpanda-io/browser`, AGPL-3.0 (solo como programa aparte) | 1 | D-0121 (WEB) |
| 2026-10-30 | Búsqueda en tres pasos y recuerdos con número y tipo | `thedotmack/claude-mem` (idea), Apache 2.0 | 2 | D-0150 (WEB) |
| 2026-10-30 | Equipo de agentes desde un archivo, incidentes al jefe | `milind-soni/OpenMausBot` (idea), Apache 2.0 | 6 | D-0149 (WEB) |
| 2026-10-29 | Voces de agentes y conversación en vivo | Voicebox, Pipecat (propuesta de D-0077) | 4 | D-0077 |
| 2026-10-31 | Lista de lecturas sobre cómo se construyen agentes (artículos de Anthropic, OpenAI, Google, Martin Fowler y otros) y plantillas: material para una lección | `ai-boost/awesome-harness-engineering`, CC0 | contenido de lecciones (deseable) | D-0134 (WEB) |
| 2026-10-31 | Reporte sin adivinar y ciclo de aprendizaje | Propias de ALOIO | 5, deseables | D-0122 (WEB), D-0124 (WEB) |

## Preguntas abiertas y riesgos
- **Exactitud en lo muy nuevo:** pocas fuentes y mucha exageración cuando algo acaba de salir; una lección equivocada daña la confianza. Necesita la pieza 5 bien definida.
- **Títulos:** si «diplomado» o «universidad» se pueden usar y con qué institución (pieza 8).
- **Costo de IA por curso** y quién lo paga: suscripción, cursos de pago o gratis para la comunidad. FALTA.
- **Público:** resuelto el 2026-11-02 (D-0168 (WEB)): primero el personal de ALOIO, después los usuarios de los clientes, al final el público general.

## Umbral de aviso
**Entrega 1:** Ego avisa cuando E1-5 y E1-6 tengan algo encontrado y ALOIO vaya a contratar a su primera persona (lo que llegue primero lo dice Gregory). Hoy: 1 lista, 3 encontradas, 2 en falta.

**Academia abierta:** Ego avisa a Gregory cuando las piezas 1 a 9 estén **listas o encontradas** y la pieza 8 (títulos) tenga respuesta. Hoy (2026-10-31, con DeepTutor): **7 de 9 encontradas, 1 lista como regla, 1 en falta (8, títulos); ninguna probada para la academia.** De la pieza 7 faltan solo los pagos.
