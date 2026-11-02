# Decisiones de ALOIO del 30 de octubre de 2026: OpenMausBot (D-0119 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `personajes-oficina`: última de VS Code D-0115, última de la web D-0118 (WEB), a las 21:47 del 2026-10-30). Subida en la rama `ampliar-agentes`, a pedido de Gregory.

## D-0119 (WEB) · 2026-10-30 · OpenMausBot: siete piezas para ampliar a Ego y a los agentes
Repositorio `github.com/milind-soni/OpenMausBot`, de Milind Soni, revisado el 2026-10-30. Es un equipo de agentes que se manejan como contactos de un chat al estilo Telegram: cada bot es un Claude Code o Codex en la PC con su personalidad (`SOUL.md`), memoria, modelo, computadora y apps, con canales, un coordinador (Chief of Staff), tareas programadas y tarjetas de aprobación. Es lo más parecido a ALOIO revisado hasta hoy.

**No se adopta como base:** está en TypeScript con Electron y la central va en Python con código propio (D-0029, D-0041); arranca con todo en «acceso total» y su política de seguridad reconoce un hueco abierto (el terminal de un bot puede publicar en una conversación con acceso total sin aprobación); las computadoras en la nube dependen de un servicio de pago (boat.dev); la conexión desde el celular está en construcción; T3 Code ya cubre el manejo de Claude Code desde el iPhone.

**Licencia:** Apache 2.0, salvo la carpeta `enterprise/`, que tiene licencia propia (uso en producción con clave de licencia). **De `enterprise/` no se toma nada.** Lo demás se toma por Desmonte (D-0092), con nota de origen y el aviso de licencia, después de que Cheadle revise la licencia; Construcción lo rehace en Python y Seguridad lo audita.

**Las siete piezas, dónde entran y qué mejoran:**

1. **Incidentes y escalamientos al jefe.** Si el trabajo de un agente falla, se queda trabado 20 minutos o espera algo que solo una persona puede dar, el aviso llega primero a su jefe, que reintenta, corrige las instrucciones y reasigna, o sube a Ego. Ego le dice a Gregory por Telegram, en una o dos frases, qué falta y dónde contestar. Si el jefe está ocupado, el aviso queda en cola: nunca se pierde.
   - **Dónde:** los ocho jefes (Kakashi, Jiraiya, Shikamaru, Nanami, Kurapika, Netero, Gojo y Ging) y Ego por encima (amplía D-0033 y D-0034).
   - **Mejora:** nada se queda trabado en silencio; a Gregory solo le llega lo que necesita su respuesta. Los fallos por agente alimentan el informe mensual de calidad de Netero (D-0074).
2. **Vigilante sin IA (Sentinel).** Un programa aparte, sin IA, que lee los registros de la central en modo solo lectura, agrupa los errores repetidos y escribe su informe en su propia carpeta. Funciona aunque la central se caiga.
   - **Dónde:** Tengen (D-0085). Gojo revisa los informes; Ego avisa a Gregory si algo es grave.
   - **Mejora:** no gasta IA ni del tope de Ego (D-0042), sigue vigilando cuando Ego falla y no puede ser engañado por instrucciones ocultas.
3. **Memoria en archivos legibles.** Cada agente tiene una nota corta que siempre carga (`MEMORY.md`), notas por tema que abre cuando hacen falta, un archivo con lo viejo y un diario por día. Escritura segura (si algo se cae a medias, queda la versión anterior), solo el dueño puede leerla, se borra todo lo que parezca una clave y cada cambio queda registrado y se puede deshacer.
   - **Dónde:** primero Ego (D-0047); después los agentes con trato continuo: Hinata (prospectos), Gon (avance de cada cliente) y Shoko (soporte). Komugi la cuida como parte del cerebro.
   - **Mejora:** gasta menos IA porque no carga todo siempre; Gregory puede leer y corregir lo que un agente cree saber; el diario alimenta a la araña del cerebro (D-0067).
4. **Personalidad en un archivo y lectura de sus propios archivos sin pedir permiso.** La ficha y la personalidad de cada agente viven en un archivo suyo. Puede leer sus propios archivos sin aprobación, pero solo con comandos simples; un comando con algo más (tubería, variable, segundo comando) pide aprobación.
   - **Dónde:** Ego (personalidad aprobada, D-0114) y todos los agentes con ficha.
   - **Mejora:** menos aprobaciones inútiles sin bajar la seguridad; la persona que se contrate ve el mismo archivo que usa el agente.
5. **Control desde afuera con límites.** Ego puede ver, encargar trabajo, esperar el resultado e interrumpir a los demás agentes, pero **nunca** aprobar en nombre de Gregory, borrar, tocar claves ni encender cajas con terminal (D-0117 (WEB)).
   - **Dónde:** Ego sobre los agentes y la oficina 3D.
   - **Mejora:** si alguien engaña a Ego, lo peor que puede hacer es encargar trabajo. Cumple por diseño lo prohibido en D-0057 («que un Ego apruebe en nombre de Gregory»).
6. **Un equipo completo desde un archivo.** Las fichas aprobadas se escriben en un formato que el sistema lee para crear los agentes (nombre, jefe, skills, permisos, tareas programadas), con una pantalla para revisar antes de crearlos.
   - **Dónde:** Netero y Komugi (Gedo Mazo) y Kakashi (equipo de construcción).
   - **Mejora:** la ficha es el agente; no hay dos versiones que se contradigan. Resuelve llevar los 15 ANBU a `.claude/agents/` del repositorio para usarlos también desde la nube. A futuro, sirve para entregarle a un cliente su equipo de agentes en un archivo.
7. **Marca de «esto no viene de la persona».** Todo aviso automático (incidentes, escalamientos, informes de Tengen, mensajes de afuera que recibe Hinata) empieza diciendo que no lo escribió Gregory, y lo citado se trata como dato (D-0051, D-0116 (WEB) punto 6).
   - **Dónde:** todos los avisos entre agentes y hacia Ego.
   - **Mejora:** un mensaje que diga «Gregory autorizó este pago» no sirve como orden.

**Orden de entrada:**
- **Ego v1:** puntos 3, 5 y 7 (memoria segura, límites y marca desde el principio).
- **Entregas de los agentes y de Tengen:** puntos 1, 2 y 6.
- **Cuando las fichas pasen a archivos:** punto 4.

**Para aplicar en VS Code:**
- Especificación de Ego v1, versión 2 (D-0108): agregar los puntos 3, 5 y 7 si no están.
- `docs/PLAN.md`: ubicar los puntos 1, 2, 4 y 6 en sus entregas.
- Fichas (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/`): Tengen (punto 2), los ocho jefes (punto 1), Hinata, Gon y Shoko (punto 3), Netero, Komugi y Kakashi (punto 6).
- Ficha de Ging: OpenMausBot queda como caso de Desmonte, junto a Hermes Agent y OpenBot.
