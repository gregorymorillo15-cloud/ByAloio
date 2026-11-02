# Decisiones de ALOIO del 31 de octubre de 2026: se cierran las revisiones y se pasa a construir (D-0135 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0134 (WEB), a las 21:12 del 2026-10-31). Rama `ampliar-agentes`.

## D-0135 (WEB) · 2026-10-31 · Fin de la etapa de agregar revisiones; construir la primera versión y probarla con trabajo real
Gregory: «según estas recomendaciones, estamos bien. En lo que nos quedemos cortos, lo vamos a aplicar, y vamos a dar por terminadas estas sesiones de agregar y agregar análisis de repositorios, skills y todo eso, para seguir solamente con la construcción y tener por lo menos lista la primera versión del sistema y probarla.»

1. **Se cierra la etapa de revisar repositorios, skills y herramientas nuevas.** Lo ya decidido (hasta D-0134 (WEB)) se aplica; no se abren revisiones nuevas mientras se construye la primera versión.
   - **Sugerencia, pendiente de confirmar por Gregory:** si aparece algo nuevo, se anota en una línea en `estudio/ideas/para-despues.md` (enlace y para qué podría servir), sin revisarlo. Se revisa después de probar la primera versión.
2. **Lo que falta según las recomendaciones (D-0134 (WEB)) se aplica**, empezando por el examen de Ego.
3. **Objetivo:** la primera versión del sistema lista y probada. Es Ego v1 según el plan por entregas (D-0108).
4. **Dónde se prueba: con el trabajo real que ya existe** (dicho por Gregory):
   - **Best Vacations Tours:** continuar su aplicación.
   - **J-ROD (Basket Stats):** la ampliación.
   - **ADJUDICADO:** seguir desarrollándolo cuando lleguen las pruebas de empresas reales.
   - Y otros trabajos pequeños que vayan saliendo.

## Aclaración · cómo se construye un agente «cuando hace falta»
Pregunta de Gregory: si mañana necesito un ANBU para una tarea, ¿se construye en ese momento y se queda construido para siempre?

Respuesta que queda como regla (aclara la línea de D-0134 (WEB), punto 1):
- **Construir un agente no es programarlo desde cero.** Su ficha ya está aprobada. Construirlo es convertir la ficha en el archivo que el sistema lee para crearlo (D-0119 (WEB), punto 6), pasar sus skills por SkillSpector (D-0094) y escribirle 3 a 5 preguntas de examen (D-0134 (WEB)). Es trabajo de una sesión corta, no de días.
- **Cuándo:** la primera vez que una tarea real lo necesita, **antes de hacer la tarea**. Lo que no se hace es construir los 41 por adelantado.
- **Después se queda:** el agente queda activo y se reutiliza en las tareas siguientes; no se construye de nuevo cada vez.
- **Los agentes no se guardan ni se apagan por falta de uso** (Gregory, 21:20: «no guardaremos los agentes, porque ya decidimos que se construyen cuando se necesiten»). Una vez construido, queda activo. Cómo se detecta que hace falta construir uno: D-0136 (WEB).

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0135 (WEB) con su aclaración.
- `docs/bitacora/ESTADO.md`: anotar que la etapa de revisiones quedó cerrada y que el foco es Ego v1, probado con Best Vacations Tours, J-ROD y ADJUDICADO.
- `CLAUDE.md`, sección 7: «(10-31) Terminó la etapa de agregar revisiones; ahora solo construir la primera versión y probarla con trabajo real.»
- `docs/PLAN.md`: en la tabla de piezas, la regla de construir cada agente la primera vez que una tarea real lo necesite.
