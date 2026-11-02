# Decisiones de ALOIO del 31 de octubre de 2026: ideas a futuro y radar de ideas (D-0125 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0124 (WEB), a las 10:21 del 2026-10-31). Rama `ampliar-agentes`.

## D-0125 (WEB) · 2026-10-31 · Sección de ideas a futuro en el cerebro y un radar que las compara con todo lo nuevo
Gregory: busca continuamente repositorios, videos de Instagram, skills y novedades para ver cómo usarlos en sus proyectos. Pide una sección del cerebro para **ideas a futuro**, y que todo lo que se revise (lo que él manda y lo que encuentran los agentes) se compare **también con esas ideas**, no solo con la central y los proyectos. Así el cerebro va asimilando las herramientas que harán falta, y **cualquier agente le avisa** cuando una idea ya tenga piezas suficientes para plantear su desarrollo y su plan de implementación. Quiere un cerebro **proactivo**, que sepa lo que quiere a futuro y le sugiera cosas.

1. **Sección nueva:** `estudio/ideas/`, con `LEEME.md` (tabla de ideas, formato de cada ficha, cómo se alimenta, cuándo avisa y reglas) y una ficha por idea. Cada ficha tiene:
   - la idea en palabras de Gregory;
   - las piezas necesarias (imprescindibles y deseables), cada una «lista», «encontrada» o «falta»;
   - las piezas encontradas, con su fuente;
   - las preguntas abiertas;
   - un umbral de aviso.
2. **Primeras ideas:**
   - **ALOIO Academy** (`aloio-academy.md`): academia viva impulsada por IA, con profesores agentes que investigan lo nuevo y arman lecciones, currículums y diplomados. Nombre supuesto por la web a partir del dictado; Gregory lo confirma. Ya comparada con todo lo revisado del 29 al 31 de octubre: 7 de 9 piezas imprescindibles con algo (6 encontradas, 1 lista como regla), ninguna probada; faltan la plataforma para alumnos y la validez de los títulos en RD.
   - **Kage Bunshin** (`kage-bunshin.md`): replicar el sistema de ALOIO en otras empresas. Pasa aquí desde las decisiones pendientes de `ESTADO.md`; 2 de 5 piezas encontradas.
3. **OpenMAIC** queda en reserva como opción para el futuro, sin uso por ahora (Gregory, 2026-10-31), y es la primera pieza encontrada de ALOIO Academy.
4. **Regla para toda revisión:** cada repositorio, video, skill o herramienta que se revise (en la web, en VS Code o por un agente) termina con **«¿Sirve a una idea a futuro?»**; si sirve, se anota en la ficha de la idea.
5. **Quién:**
   - **Kite** es dueño del radar.
   - **Neji** y todo agente que lea algo de afuera también comparan.
   - **Komugi** cuida los archivos.
   - **Ego** avisa a Gregory.

   Skill en borrador: `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/radar-de-ideas/SKILL.md` (pasa por la aduana con las otras).
6. **Avisos:**
   - **Hallazgo:** algo cubre una pieza que estaba en falta; va en el resumen del día.
   - **Madurez:** todas las piezas imprescindibles listas o encontradas y sin bloqueo legal abierto. Ego escribe: «ALOIO Academy ya tiene piezas para plantear su etapa cero», con la lista y sus fuentes. Gregory decide si empieza (nivel 1).
   - **Mensual:** en el informe de Kite.
7. **Límite:** guardar una idea no compromete nada. No se programa, no se compra y no se instala nada por ella hasta que Gregory diga que empieza («profundidad antes que cantidad»). No se agrega a una idea nada que Gregory no dijo sin marcarlo como sugerencia.

**Para aplicar en VS Code:**
- Agregar `estudio/ideas/` al `INDICE.md` (se rehace solo) y al plan maestro (`estudio/plan-sistema-aloio.md`) como sección aparte.
- En `docs/bitacora/ESTADO.md`, cambiar la línea de Kage Bunshin en «Decisiones pendientes» por un enlace a `estudio/ideas/kage-bunshin.md`.
- Fichas: Kite (dueño del radar y del informe mensual de ideas), Neji, Komugi y Ego (aviso de hallazgo y de madurez).
- Especificación de Ego: el aviso de madurez y el de hallazgo entran cuando Ego tenga resumen diario (fase 4).
- Pasar `radar-de-ideas` por la aduana con las otras 13 de D-0122 (WEB) y D-0124 (WEB).
