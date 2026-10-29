# Decisiones del proyecto

Las toma Gregory (o el cliente, en lo suyo). Añadir las nuevas al final.

Formato:

```markdown
### D-0001 · AAAA-MM-DD · título corto
- **Contexto**: qué problema había.
- **Decisión**: qué se eligió y quién lo decidió.
- **Alternativas**: qué se descartó y por qué.
- **Consecuencias**: qué implica a futuro.
```

### D-0001 · 2026-10-28 · método ALOIO v1 aplicado
- **Contexto**: ADJUDICADO llevaba su memoria repartida: `PROYECTO.md` (rutina, tareas, histórico y decisiones), `VITACORA_ERRORES.md` y las notas de `docs/memoria-claude/`. Los demás proyectos de ALOIO usan una estructura común que Ego puede leer.
- **Decisión**: Gregory pidió aplicar el método ALOIO v1 completo en una sola sesión (D-0038 del cerebro). `PROYECTO.md` se queda como especificación y fuente de tareas. La rutina de inicio y cierre pasa a `/iniciar-sesion` y `/cerrar-sesion`. La memoria nueva vive en `docs/bitacora/` y la vista por fases en `docs/PLAN.md`.
- **Alternativas**: partir `PROYECTO.md` en varios archivos. Se descartó porque rompía enlaces y quitaba contexto sin ganar nada.
- **Consecuencias**: `VITACORA_ERRORES.md`, el §16 de `PROYECTO.md` y `docs/memoria-claude/` quedan como archivo histórico, con enlaces desde lo nuevo. Las sesiones se registran en `docs/bitacora/sesiones/`.

### D-0002 · 2026-10-28 · GSD se probó y se quitó
- **Contexto**: GSD estaba instalado en `.claude/` (72 comandos, 64 agentes, 30 ganchos y su motor, unos 800 archivos). Nunca se usó: no existe carpeta `.planning/`, y duplica lo que hace el método ALOIO.
- **Decisión**: quitarlo, por decisión de Gregory (D-0045 del cerebro). Antes se comprobó que nada de la app, de las pruebas ni de `.claude/settings.json` dependía de él.
- **Alternativas**: dejarlo sin usar. Se descartó porque llenaba la lista de comandos y podía confundir a los agentes.
- **Consecuencias**: el kit queda en Superpowers, Context Mode, security-audit, Impeccable, UI UX Pro Max y taste-skill, más los comandos de sesión.

### D-0003 · 2026-10-28 · el asistente de la app pasa a llamarse «Ego Adjudicado»
- **Contexto**: el agente de IA de la app se mostraba como «EGO». Ego es el agente central de ALOIO, y cada producto propio tiene su «Ego + proyecto».
- **Decisión**: el nombre visible pasa a «Ego Adjudicado» (D-0035 del cerebro, aprobada por Gregory). Solo cambian los textos que ve la gente y la documentación.
- **Alternativas**: renombrar también los nombres internos del código y de los datos. Se descartó porque no aporta nada al usuario y puede romper datos guardados.
- **Consecuencias**: las pruebas que buscan el texto visible se actualizan junto con él.

## Índice de decisiones anteriores (2026-09-22 a 2026-10-10)

Están completas en `PROYECTO.md`, sección «Decisiones tomadas por el agente», de la más nueva a la más vieja. Aquí solo va la fecha y el título, en el mismo orden, para encontrarlas:

- 2026-10-10 — Procesos por lotes, entregas 2 a 4
- 2026-10-10 — Procesos por lotes, entrega 1 «saber que existe»
- 2026-10-09 — Avisos que se notan y tablero que avanza solo
- 2026-10-08 — Correcciones tras la segunda simulación
- 2026-10-07 — Calificación de proveedores
- 2026-10-07 — Entregado contra contratado (spec y plan del 2026-10-07)
- 2026-10-07 — Ayuda: glosario, errores comunes y «Para poder licitar» (spec y plan del 2026-10-07)
- 2026-10-07 — Pruebas: cliente de Prisma propio (`test/prisma-pruebas.ts`)
- 2026-10-03 — Un solo buzón para enviar y recibir cotizaciones (decisión del humano, para ahorrar)
- 2026-10-03 — IAs desde el panel: decisiones menores
- 2026-10-03 — Lectura completa del pliego: decisiones menores
- 2026-10-02 — Eliminar una empresa: decisiones menores
- 2026-10-02 — Confirmar el correo al registrarse: decisiones menores
- 2026-10-02 — Panel de administración: decisiones menores
- 2026-10-02 — Lo que no dependía de nadie (firma guardada, proveedores más usados, combinada, cobros)
- 2026-10-02 — Seguridad de las cuentas: decisiones menores
- 2026-10-02 — Cotizaciones por correo: decisiones menores
- 2026-10-01 — Firma digital (Fase 3): queda a decisión del humano antes de construirla
- 2026-10-01 — Importar proveedores: decisiones menores
- 2026-10-02 — Repaso de seguridad: lo que sigue pendiente
- 2026-10-02 — Modo Guiado: decisiones menores
- 2026-10-02 — Lectura del contrato con IA: decisiones menores
- 2026-10-02 — Permisos por rol: decisiones menores
- 2026-10-02 — Equipo e invitaciones: decisiones menores
- 2026-10-02 — Certificado guardado en ADJUDICADO (decisión del humano; cambia la sección 4.7)
- 2026-10-02 — Firma: decisiones menores
- 2026-10-01 — Historial del proceso (auditoría): decisiones menores
- 2026-10-01 — Contrato, garantía y entregas: decisiones menores
- 2026-10-01 — Precios de referencia: decisiones menores
- 2026-10-01 — Solicitud de cotización: decisiones menores
- 2026-10-01 — Proveedores de confianza: decisiones menores
- 2026-10-01 — Solicitud de la garantía de seriedad: decisiones menores
- 2026-10-01 — Adjuntos del proceso: decisiones menores
- 2026-10-01 — Formularios, entrega 2 (tareas 6 a 14): decisiones menores
- 2026-09-25 — Documentos de la oferta: decisiones menores
- 2026-09-26 — Formularios oficiales (entrega 1): decisiones menores
- 2026-09-26 — Ficha técnica: decisiones menores
- 2026-09-26 — Archivo documental: decisiones menores
- 2026-09-26 — Inventario entrega 3 (características, stock apartado y lotes): decisiones menores
- 2026-09-26 — Perfil desde el RPE (pedido del humano: «que se llene lo que se pueda y el usuario confirme»)
- 2026-09-25 — Checklist por modalidad: decisiones menores
- 2026-09-25 — Lo tuyo primero en toda la pared (corrección pedida por el humano)
- 2026-09-25 — Sistema en vivo (decisiones del humano y del agente)
- 2026-09-25 — Lectura del pliego con IA y expediente del proceso (decisiones del humano y del agente)
- 2026-09-24 — Motor de IA con relevo (decisiones del humano y del agente)
- 2026-09-24 — EGO, el asistente con IA
- 2026-09-24 — Logo oficial nuevo y barra lateral plegable (pedido del humano)
- 2026-09-24 — Búsquedas y Planifica: primero lo que te interesa (pedido del humano)
- 2026-09-24 — Radar cada 9 minutos (pedido del humano)
- 2026-09-24 — Motor de IA sin Cerebras ni Mistral (decisión del humano)
- 2026-09-25 — Inventario, entrega 2 de 3: importar desde Excel (decisiones del humano y del agente)
- 2026-09-25 — Inventario, entrega 1 de 3 (decisiones del humano y del agente)
- 2026-09-24 — Multiempresa (decisiones del humano y del agente)
- 2026-09-24 — Modo Guiado aplazado (decisión del humano)
- 2026-09-24 — Centro de Habilitación (decisiones del humano y del agente)
- 2026-09-24 — Avisos: cómo se reconoce una compra del PACC publicada
- 2026-09-24 — Medición del ritmo de la API
- 2026-09-23 — El tablero es solo el kanban (pedido del humano)
- 2026-09-23 — Planifica: entregables (Entrega A)
- 2026-09-23 — Radar cada hora y botón «Actualizar» (pedido del humano)
- 2026-09-23 — PACC una vez al día, no en los 4 horarios
- 2026-09-23 — Cómo se guarda el PACC
- 2026-09-23 — Indicador de elegibilidad (decisiones del humano en el diseño)
- 2026-09-23 — Detalles de la elegibilidad
- 2026-09-23 — Tablero de procesos (decisiones del humano en el diseño)
- 2026-09-23 — Desvíos menores del plan del tablero
- 2026-09-23 — Piezas compartidas del radar
- 2026-09-22 — Node.js instalado en espacio de usuario
- 2026-09-22 — Context Mode instalado sin git, como marketplace local
- 2026-09-22 — GSD instalado desde su nuevo paquete
- 2026-09-22 — Sinapsis descartada por el humano
- 2026-09-22 — Impeccable agregada como 5ª skill por pedido del humano
- 2026-09-22 — Los MD de control quedan en la raíz, no en `/docs`
- 2026-09-22 — Versiones del stack
- 2026-09-22 — npm bloquea scripts de instalación por defecto
- 2026-09-22 — Diseño de la sesión (sección 12, A04/A07)
- 2026-09-22 — Ajustes al modelo de datos (sección 3)
- 2026-09-22 — Roles de sistema sembrados desde la Fase 0
- 2026-09-22 — Validación de RNC con dígito verificador
- 2026-09-22 — `scripts/generar-env.mjs`
- 2026-09-22 — Dirección visual "Verde adjudicado" (opción B, elegida por el humano)
- 2026-09-22 — `PRODUCT.md` creado con `/impeccable init`
- 2026-09-22 — React Router 8 en modo framework en lugar de `vite-react-ssg`
- 2026-09-22 — `/registro` directo en la Fase 0
- 2026-09-22 — Instalable: el `index.html` es el shell SPA
- 2026-09-22 — Migración inicial generada sin base de datos
- 2026-09-23 — Nueva marca: logo del humano y mundo "El planificador de pared"
- 2026-09-23 — Filtro `franja` en `GET /licitaciones`
- 2026-09-23 — Afinidad por rubro
- 2026-09-23 — Capturas y revisión visual
- 2026-09-23 — Fase del radar (`FaseRadar`)
- 2026-09-23 — Sincronización por ventana de 120 días
- 2026-09-23 — BullMQ 6.3.6 + ioredis 6.0.0
- 2026-09-23 — `read-excel-file` para las tablas `.xlsx` (en lugar de SheetJS)
- 2026-09-23 — Cliente DGCP
- 2026-09-23 — Repositorio y CI
- 2026-09-22 — UI UX Pro Max agregada como 6ª skill por pedido del humano

### D-0004 · 2026-10-28 · el historial de conversaciones se guarda siempre en `aloio-historial`
- **Contexto**: las conversaciones de las sesiones 1 a 19 se perdieron al cambiar de la PC Linux a la Windows. Claude Code las guarda solo en la PC.
- **Decisión**: Gregory da permiso permanente. En cada cierre de sesión se copian limpias (sin capturas, claves, contraseñas ni direcciones de servidores) a `aloio-historial/adjudicado/conversaciones/` y se suben. El limpiador está en `scripts/limpiar-conversaciones.py` y es el mismo de Egos Pixel Fund. Es el paso 9b de `/cerrar-sesion`.
- **Alternativas**: copiarlas solo al cerrar cada fase. Se descartó porque una PC puede perderse antes.
- **Consecuencias**: la primera copia (2 conversaciones) se subió el 2026-10-28. El limpiador borró 12 direcciones con clave, 162 asignaciones de claves, 4 IP y 158 cadenas largas con forma de clave. La copia nunca va al repositorio del proyecto.

### D-0005 · 2026-10-28 · las herramientas de video se quedan, por ahora
- **Contexto**: en `.claude/skills/` hay unas 20 skills de video (Hyperframes, subtítulos, videos de producto y otras) que no tienen que ver con ADJUDICADO.
- **Decisión**: Gregory pide dejarlas y decidir más adelante qué hacer con ellas.
- **Alternativas**: quitarlas ya. Queda para cuando Gregory lo decida.
- **Consecuencias**: no se quitan sin que lo pida. Sigue en «Decisiones pendientes de Gregory» del `ESTADO.md`.
