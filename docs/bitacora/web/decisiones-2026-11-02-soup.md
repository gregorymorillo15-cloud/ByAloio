# Decisiones de ALOIO del 2 de noviembre de 2026: Soup, entrenar modelos propios (D-0148 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0147 (WEB), a las 08:57 del 2026-11-02). Rama `ampliar-agentes`.

## D-0148 (WEB) · 2026-11-02 · Soup se guarda como pieza de una idea a futuro: modelos de IA propios
Gregory: «Hay un repo llamado Soup, es algo de entrenamiento de IA, búscalo». Tras la revisión: «Siii, anótalo».

**Qué es:** `github.com/MakazhanAlpamys/Soup` (paquete `soup-cli`), licencia **Apache 2.0**, versión 0.77.1, último commit `9f10baa` del 2026-11-02, Python 3.11 a 3.13. Ajusta (entrena con datos propios) modelos de IA abiertos con un archivo de configuración y un comando (`soup init`, `soup train`, `soup chat`). Trae plantillas (conversación, código, experto en un tema, razonamiento, imagen, audio) y exporta el resultado para correrlo en una máquina propia (Ollama, llama.cpp). Su punto fuerte: ajusta un modelo de 8B en una tarjeta gráfica de 4 GB pasándolo capa por capa. Publica todas sus mediciones, también las fallidas.

### 1. Para Ego v1, no
Los agentes de ALOIO usan Claude y no entrenamos modelos; la etapa de revisiones está cerrada (D-0135 (WEB)) y la prioridad es construir Ego v1. Además, entrenar pide algo que todavía no hay: cientos o miles de ejemplos limpios de una misma tarea.

### 2. Se guarda como pieza de una idea nueva
Ficha nueva `estudio/ideas/modelos-propios.md` (nombre de trabajo). Tres usos:
1. **Un modelo propio de ALOIO** en nuestro servidor para tareas repetitivas y baratas (clasificar documentos, preguntas frecuentes de un cliente): ahorro de IA (D-0129 (WEB)) y datos que no salen de casa (ayuda a las ISO, D-0145 (WEB)).
2. **Servicio para clientes:** ajustarle a una empresa un modelo con su forma de hablar y sus datos, para uso privado.
3. **ADJUDICADO, J-ROD u otro producto**, cuando junten suficientes datos propios.

**Condiciones cuando se retome:** regla de oro (fallos conocidos antes de instalar, versión fija); nada de datos de clientes sin su permiso escrito; revisar que el modelo no repita datos personales o claves con los que se entrenó (Ley 172-13, ISO 27701); su skill, si se usa, pasa por SkillSpector (D-0094).

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): crea la idea de modelos propios; también a Kage Bunshin (un modelo propio para cada empresa replicada) y a Preparación ISO para clientes (IA que no saca los datos de la empresa).

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0148 (WEB).
- `gedo-mazo/reserva.md`: Soup, en espera hasta que la idea se retome.
- Nada que cambiar en `docs/PLAN.md` ni en la especificación de Ego.
