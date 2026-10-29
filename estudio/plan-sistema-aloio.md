# Plan del sistema ALOIO (siete capas)

Versión editable con casillas. Copia del documento «Sistema ALOIO · plan completo» (2026-10-26).

## Capa 0 · Formalización (antes de definir paquetes)
Decisión del 2026-10-26: primero se registra la empresa, los servicios y la marca; **después** se definen y presentan los paquetes.
- Estado: **nada formalizado todavía** (2026-10-26). Guía con pasos, costos y fuentes: `estudio/formalizacion.md`.
- [x] Decidir la forma legal: **SRL**, Gregory 90 % y Yan Hernández 10 % (D-0028)
- [ ] Redactar estatutos con el abogado y registrarla
- [ ] Obtener el RNC y definir cómo se factura (en República Dominicana la facturación electrónica es obligatoria; ver la investigación de ADJUDICADO)
- [ ] Registrar el nombre comercial y la marca «ALOIO STUDIOS» y la firma «ByAloio» (consultar si corresponde ONAPI)
- [ ] Abrir una cuenta para cobrar los proyectos y los diagnósticos
- [ ] Definir el catálogo final de servicios
- [ ] Solo entonces: definir los paquetes y sus precios (capa 4)
- Nota: la meta de 30 días no depende de los paquetes; se puede avanzar con diagnósticos y soluciones personalizadas.

## Capa 1 · Cerebro y memoria (la araña)
- [x] Crear el repositorio central (este)
- [ ] Entrevista ARAÑA para completar `CLAUDE.md` (hoy hay FALTA)
- [ ] Guardar en `voz/` cinco textos de Gregory
- [ ] Cargar el cerebro en el Proyecto ALOIO de Claude y en Claude Code
- [ ] Probar con las cuatro preguntas de la guía (que cite de qué documento sale cada dato)
- [ ] Revisión semanal programada

## Capa 2 · Control de proyectos
- [x] Plantilla única de estado (`proyectos/_plantilla-estado.md`)
- [x] Fichas de los cuatro proyectos
- [ ] Aplicar la plantilla de estado dentro de Reels Studio y J-ROD
- [ ] **Ego** (agente central, D-0030) con lectura de los cinco repositorios: plan de conexión aprobado (D-0036), falta construirlo
- [ ] Informe semanal en español llano con semáforo por proyecto
- [ ] Tarea programada que lo genere en `tablero/`
- [ ] Tablero visual (Command Center)
- [ ] **Panel visual de ALOIO** (idea de Gregory, 2026-10-27; se construye más adelante con Claude Code en Visual Studio Code). Tres piezas:
  - **La oficina:** plano con los seis departamentos aprobados «por ahora» (Comercial y marca, Clientes y entrega, Finanzas, Legal y registro, Tecnología, Estudio y método), un puesto por agente y la dirección arriba. Boceto en el chat del 2026-10-27; agentes propuestos en `estudio/agentes-por-departamento.md`.
  - **Estilo de la oficina (dicho por Gregory el 2026-10-27):** el concepto es el de la oficina de Pixel Fund (EGOS), pero **no en pixel art**: un corte isométrico realista en 3D, como una maqueta de edificio vista desde arriba (salas con paredes bajas, escritorios de madera, sala de control con pantallas, servidores, sala de reuniones, recepción y entrada). Es «la central de ALOIO». La imagen de referencia es un modelo 3D que un amigo de Gregory está construyendo (el nombre que lleva es suyo, no de una empresa real; programa por confirmar): se toma el estilo, y su modelo solo se usaría con el permiso de su autor. Nombres y colores salen de la identidad visual de ALOIO, aún por decidir.
  - **Herramienta (2026-10-27):** Gregory ya usa **Blender** (lo usó para la oficina en pixel art de Pixel Fund), así que la central de ALOIO se modela en Blender. Blender exporta a un formato que las páginas web pueden cargar, y se puede manejar con scripts de Python desde Claude Code. Dos caminos por decidir: (a) **3D en tiempo real en la página**, con agentes que se mueven y se encienden, aspecto más sencillo; (b) **imágenes renderizadas en Blender** con zonas que se tocan encima, aspecto de maqueta realista como la referencia, pero fijo. Antes de instalar o usar cualquier herramienta o complemento nuevo, revisar sus fallos conocidos. Si el amigo de Gregory usa otro programa, se confirma con él.
  - **Personajes (2026-10-28):** hechos y aprobados los seis jefes, sobre el Business Character Kit de Envato (estilo caricatura 3D, con esqueleto). Sus modelos pesan cerca de un millón de triángulos cada uno: sirven para el camino (b); para el (a) habría que aligerarlos. Falta Ego y las cinco poses de oficina de cada jefe. Detalle: `central/oficina/personajes/LEEME.md` (D-0059, D-0060).
  - **La bandeja «Te necesitan»:** lo que los agentes dejan listo para aprobar. Hoy aprueba Gregory todo (D-0018); después, una persona por departamento, con cuentas y permisos por departamento. Lo delicado sigue siendo de Gregory (lista por definir).
  - **Hecho (2026-10-28, D-0061):** página animada aprobada en `central/oficina/cerebro/` (los documentos forman un cerebro de puntos y la araña lo recorre); falta que se actualice sola (con Ego). Referencia transcrita: `estudio/referencias/arana-cerebro.md`.
  - **El grafo del cerebro con la araña:** cada documento es un punto, cada cita entre documentos es un enlace, los documentos con FALTA llevan anillo naranja y la araña recorre los enlaces. Versión de prueba hecha en el chat (41 documentos, 62 enlaces, 53 marcas FALTA). Versión final: página propia con brillo, patas animadas, hilo de seda, nombre al pasar el dedo y un panel de cobertura por sección (con las marcas FALTA reales). Debe leer el repositorio y actualizarse sola.
  - Referencias: dos videos que Gregory compartió (oficina de agentes y grafo con araña). Se toma la idea, no el diseño ni la marca. El aspecto final sigue la identidad visual que Gregory decida.
  - Opcional: abrir la carpeta del cerebro en Obsidian para explorar el grafo; antes, revisar sus fallos conocidos y dejar apagados los complementos de terceros.
- [x] Mapa de herramientas que sabemos crear (`estudio/capacidades.md`), con primera versión
- [ ] Que el informe semanal incluya «herramientas que ya sabemos crear» y «herramientas pedidas que aún no hemos hecho»

## Capa 3 · Marca y presencia
- [x] Nombre público: empresa ALOIO STUDIOS; firma «ByAloio» en soluciones y publicidad (D-0010)
- [ ] Identidad visual con licencias confirmadas
- [ ] Frase de posicionamiento
- [ ] Portafolio público/privado (ADJUDICADO ancla, Egos prueba del método; permiso por escrito de Best Vacations Tours)
- [ ] Web de ALOIO y cuentas de Instagram y LinkedIn

## Capa 4 · Oferta comercial
- [ ] Catálogo y paquetes ($500 a $2,000), **después de la capa 0**
- [ ] Oferta de entrada y retainers
- [ ] Plantilla del informe de diagnóstico (hallazgos) y de la propuesta con plan de implementación y cotización con el descuento de 50 USD
- [ ] Contrato modelo (revisar con profesional legal y fiscal)
- [ ] Política de cobro

## Capa 5 · Ventas
**Meta (2026-10-26):** (cliente pagado = proyecto completo contratado) 1 cliente pagado antes del 25-nov-2026 · 3 antes del 24-ene-2027 · 5 antes del 26-abr-2027.

- [ ] Perfil del cliente ideal con frases textuales
- [ ] Lista de 30 prospectos
- [ ] Guion de primer contacto y de llamada de descubrimiento
- [ ] Seguimiento del embudo: contacto, diagnóstico pagado, propuesta, proyecto contratado (indicadores en `tablero/README.md`)

## Capa 6 · Producción con agentes
- [ ] Kit base aprobado (`estudio/kits-de-herramientas.md`)
- [x] Método ALOIO y su kit v1 (`estudio/metodo-aloio/`, D-0038)
- [x] Kit e instrucciones subidos a los cuatro proyectos (2026-10-27)
- [ ] Regularizar los proyectos con el kit, desde la PC: J-ROD, Reels Studio, ADJUDICADO y Pixel Fund
- [ ] Archivo de construcción: repositorio privado `aloio-historial` y `historia.md` por proyecto (D-0039)
- [ ] Plantilla por fase
- [ ] Roles de agentes
- [x] n8n: **no** (D-0029). IA por API, no con modelos locales (Ollama fuera)
- [x] Rowboat: **fuera** (D-0043); queda en la historia
- [ ] Límite mensual de gasto en IA por proyecto

## Capa 7 · Operación y cuidado
- [ ] Copias de seguridad automáticas
- [ ] Regenerar la clave de Pixabay (se pegó en un chat compartido)
- [ ] Revisar licencias (Uni Neue, Mistical Spring demo, música)
- [ ] Cerrar la auditoría de seguridad de ADJUDICADO
- [ ] Registro de clientes, facturas e ingresos
- [ ] Separar la identidad de git personal de la de ALOIO

## Decisiones abiertas
- [ ] Tablero: ¿documento que se actualiza solo o página propia?
- [x] GSD: **se quita** (D-0045)
- [ ] ¿Qué identidad de git usar en este repositorio?

## Investigaciones para diseñar los agentes (2026-10-26)
Documento con los prompts para Gemini (Deep Research), uno por área: https://claude.ai/artifact/HYPoYdNRfPSjMmEfR116vM
Estado de cada investigación (marcar al terminar y guardar el resultado en `estudio/investigaciones/`):
- [x] Finanzas  - [x] Legal y registro  - [x] Comercial y marca  - [x] Clientes y entrega
- [x] Tecnología y seguridad  - [x] Estudio y método (vigía)  - [ ] ADJUDICADO  - [ ] Pixel Fund
- Primera parte recibida el 2026-10-27 (un solo documento para las seis áreas): `estudio/investigaciones/2026-10-27-guia-operativa-gemini.md` y su filtro. Gregory anunció más partes.
