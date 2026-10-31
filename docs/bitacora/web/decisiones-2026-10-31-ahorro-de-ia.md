# Decisiones de ALOIO del 31 de octubre de 2026: dónde se ahorra IA y dónde no (D-0129 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0128 (WEB), a las 12:35 del 2026-10-31). Rama `ampliar-agentes`.

## D-0129 (WEB) · 2026-10-31 · La calidad manda; el ahorro de IA solo donde no la arriesga
Gregory: «aprobado». Pidió priorizar la calidad del trabajo y ahorrar donde sea posible sin arriesgarla.

**Regla de fondo:** se ahorra en lo que el agente **lee, cuenta y vigila**; nunca en lo que **piensa, decide o sale a nombre de ALOIO**. Un ahorro solo se aplica si se puede medir que el resultado no empeora.

**Corrección a lo dicho en la conversación:** Ego ya elige el modelo según lo difícil de la tarea (`ego:cost-aware-llm-pipeline`). Lo que faltaba es extender esa regla a los demás agentes.

### 1. Dónde sí se ahorra
1. **Contar y calcular con código, nunca con IA:** semáforo, porcentaje de automatización, conteos de los informes de Netero y totales de Mei Mei. Aquí el ahorro además mejora la calidad.
2. **Vigilar sin IA:** el vigilante de Tengen (D-0119 (WEB)) y los guiones de Lightpanda en DGII y ONAPI (D-0121 (WEB)). Condición: si el guion no encuentra lo que busca, avisa (nunca falla en silencio), y una vez al mes se revisa con IA.
3. **Leer menos, no pensar menos:** `INDICE.md` (D-0083), búsqueda en tres pasos (D-0120 (WEB)), skills que se cargan solo cuando hacen falta (D-0030), páginas como texto ordenado y solo lo que cambió para Kite (D-0121 (WEB)).
4. **Modelo barato solo para tareas mecánicas:** clasificar avisos, ordenar datos, resumir con números ya calculados, dar formato y traducir informes de herramientas. La regla de Ego se extiende a todos los agentes.
5. **Reaprovechar las instrucciones largas** (ficha y skills que se repiten en cada llamada): misma respuesta, menos costo. Está en la skill de Ego; se lleva a todos.
6. **Plantillas con reglas** (D-0128 (WEB), idea 2): textos internos repetidos, el guion de Hinata y los hallazgos técnicos del diagnóstico.
7. **Frenos de gasto:** costo estimado antes de aprobar (D-0126 (WEB)), límites de tareas programadas (D-0116 (WEB) punto 8) y tope por llave (D-0042, D-0091).

### 2. Dónde se ahorra con condición
- **Comprimir conversaciones** (D-0081): sí en la charla general con Ego. **Nunca** lo de clientes, decisiones, montos y fechas: eso se manda a la IA completo y textual.
- **Revisión con IA de SkillSpector solo con avisos altos** (D-0123 (WEB)): sí, y además **toda skill destinada a un agente con terminal (D-0117 (WEB)) o con datos de clientes pasa siempre por la revisión con IA**, aunque salga limpia (condición nueva).
- **Caminos gratis de omniroute** (D-0042): solo pruebas con datos inventados.

### 3. Dónde no se ahorra (siempre el modelo capaz)
1. **Lo que se vende:** análisis y recomendación del diagnóstico de 50 USD (Sakura, Shikamaru), propuestas (Killua), mensajes a clientes (Nobara, Gon, Shoko, Hinata fuera de guion) y lo que se publica (Sai, Jiraiya). Las plantillas cubren solo los hallazgos técnicos.
2. **La revisión de los jefes**, desde cero (D-0034).
3. **Seguridad:** Maki, Gojo y todo lo de la línea roja (D-0123 (WEB)).
4. **Legal e impuestos:** la interpretación de Cheadle, Ijichi y Beans, con cita exacta (D-0128 (WEB)); lo dudoso va al contador o abogado humano.
5. **Las conclusiones de la memoria de Ego** sobre Gregory y el negocio (D-0126 (WEB), punto 2).
6. **Desmontes con licencia GPL o AGPL:** REA completo, no Lean REA (D-0092).
7. **Preguntas que cruzan varios documentos y la postura contraria** antes de una decisión grande (ya en la skill de Ego).

**Respaldo entre modelos:** si el modelo capaz falla o no responde en una tarea de la lista 3, **no se pasa en silencio a uno más barato**: se reintenta, se espera o se avisa. El respaldo a un modelo más barato vale solo para las tareas de la lista 1.

### 4. Cómo se comprueba
- **Antes de aplicar un ahorro:** 10 casos reales con la versión cara y con la barata; el jefe del área los compara. Si la barata sale peor, no se aplica.
- **Cada mes:** Netero cruza el costo de cada tarea con las devoluciones de los jefes. Si las devoluciones de un área suben, el ahorro de esa área se quita. Entra al ciclo de aprendizaje (D-0124 (WEB)).

**FALTA:** la lista de modelos con sus precios para la configuración (de la lista oficial vigente, nunca de memoria); el monto desde el que Ego pregunta antes de gastar (D-0126 (WEB)).

### 5. Para aplicar en VS Code

**A. Revisar lo que ya está programado que toca este tema** (pedido de Gregory). Lo visto desde la nube el 2026-10-31 en la rama `ampliar-agentes`, para confirmar y corregir en la PC:
1. `central/config.example.toml` y `central/ego/config.py`: hoy `ai_models` es **una sola lista «en orden de preferencia»**. La skill `cost-aware-llm-pipeline` habla de un modelo barato y uno capaz, con límites en la configuración. Ver si hace falta separar «modelo barato», «modelo capaz», sus límites y los precios, y marcar qué tareas no aceptan respaldo más barato (lista 3).
2. `central/ego/db.py` (la tabla que guarda el modelo de cada llamada): comprobar que registra lo necesario para el cruce mensual de Netero: agente, tarea, modelo, tokens, costo y si se usó un respaldo.
3. `docs/especificacion/ego-v1.md` §2.10 (compresión): ya dice que los datos salen tal cual. Agregar que lo de clientes, decisiones, montos y fechas no se comprime.
4. Las piezas de Pixel Fund que se piensan reaprovechar (`engine/src/fund/agents/llm.py`, `call.py`, `store.py`: cliente por omniroute con modelos de respaldo): revisar si el respaldo baja de modelo sin avisar. Si es así, adaptarlo a la regla del respaldo antes de traerlo a Ego.
5. Buscar en `central/` y en los proyectos (ADJUDICADO, Reels Studio, Pixel Fund, J-ROD) otras llamadas a la IA ya programadas y clasificarlas en las listas 1, 2 o 3. Lo que esté en la lista 3 con modelo barato se corrige; lo que esté en la lista 1 con IA y pueda hacerse con código, se propone a Gregory.
6. Correr las pruebas de `central/` después de cualquier cambio. Lo que se encuentre se anota en `ERRORES.md` o como decisión, según corresponda.

**B. Documentos y fichas:**
- `gedo-mazo/skills/ego/cost-aware-llm-pipeline/SKILL.md`: agregar la regla del respaldo y la lista 3 (cambiar una skill que ya entró la vuelve a pasar por la aduana, D-0094).
- Fichas (`gedo-mazo/agentes/empresa/aprobado-2026-10-30/`): a cada agente, qué tareas van con modelo barato y cuáles con el capaz, según las listas 1 y 3.
- `gedo-mazo/CATALOGO.md`, paso de la aduana: la condición nueva de SkillSpector (terminal o datos de clientes, revisión con IA siempre).
- Ficha de Netero: la medición mensual de costo contra devoluciones. Ficha de Tengen: que los guiones de vigilancia avisen cuando no encuentran lo que buscan.
- `docs/especificacion/ego-v1.md` y `docs/PLAN.md`: ubicar la regla del respaldo en la fase 4 (la IA).
