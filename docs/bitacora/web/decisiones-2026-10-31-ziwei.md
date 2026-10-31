# Decisiones de ALOIO del 31 de octubre de 2026: ziwei-doushu (D-0128 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0127 (WEB), a las 12:20 del 2026-10-31). Rama `ampliar-agentes`.

## D-0128 (WEB) · 2026-10-31 · ziwei-doushu: solo referencia; tres ideas para los productos y el diagnóstico
Gregory: «sí». Repositorio `github.com/Renhuai123/ziwei-doushu`, commit 495b79e del 2026-10-31. Código MIT; datos CC BY 4.0; las citas de Ni Haixia que trae, CC BY-NC-SA 4.0 (solo uso no comercial).

**Qué es:** el motor abierto de un sitio de astrología china (Zi Wei Dou Shu, ouranic.cn), en TypeScript con Next.js y React. Calcula la carta natal y trae una base de 674.976 cartas ya interpretadas (8,7 millones de textos) y textos clásicos. Lo valioso queda cerrado: la biblioteca de reglas de interpretación, las instrucciones de la IA, el servidor, las cuentas y los pagos.

**No se adopta nada como herramienta ni entra a Gedo Mazo:** su tema no tiene relación con ALOIO ni con sus productos, y lo útil está cerrado. Revisión de seguridad: no ejecuta nada al instalarse y solo llama a sus propias rutas (que no vienen incluidas); nada sospechoso.

**Se toman tres ideas (solo la idea, sin código):**

1. **Regalar el motor y cobrar por lo valioso** (sugerencia, no decisión). Lo gratis atrae; se cobra el análisis, la personalización y el servicio. Casos de uso:
   - **Diagnóstico de 50 USD:** una calculadora gratis en la web de ALOIO («¿cuántas horas pierde tu negocio en tareas repetitivas?»), que termina ofreciendo el diagnóstico.
   - **ADJUDICADO:** búsqueda pública y gratis de licitaciones abiertas; se cobran alertas a la medida, el análisis de cuáles convienen y la preparación de la oferta.
   - **J-ROD:** anotar el partido, gratis; se cobra la transmisión con marcador y los reportes de temporada.
   - Se decide producto por producto, como decisión de negocio (nivel 1).
2. **Textos con reglas, no con IA.** Una biblioteca de reglas y plantillas arma la mayor parte del texto; la IA entra solo para lo que las reglas no cubren o para personalizar. Cuesta casi nada, sale igual para el mismo caso y cada frase se puede revisar. Casos de uso:
   - **Sakura (diagnóstico):** cada hallazgo de la revisión con Lightpanda (falta la descripción para Google, no aparece en Google Maps…) sale con su texto fijo: qué falta, por qué importa y cómo se arregla; la IA escribe solo el resumen personalizado.
   - **ADJUDICADO:** la ficha de cada licitación (monto, plazo, requisitos, documentos que faltan) se arma con reglas.
   - **Ego:** las frases del resumen diario salen de plantillas (confirma el «calcula con código» de D-0046 y cuida el tope de D-0042).
   - **Servicio a clientes:** correos repetidos (cotizaciones, recordatorios de pago, confirmaciones) con plantillas y reglas en vez de IA por cada uno.
3. **Páginas para Google hechas con datos.** Una página por cada combinación con datos reales, con datos estructurados. Casos de uso:
   - **Best Vacations Tours:** una página por destino y excursión.
   - **ADJUDICADO:** una página por institución pública con sus licitaciones abiertas, al día con la API de la DGCP.
   - **J-ROD:** una página por jugador y por equipo.
   - **CASBI:** una página por sector y tipo de inmueble. **Espera a que CASBI se reencauce** (ver abajo).
   - **Servicio a clientes:** «tu catálogo convertido en cientos de páginas que salen en Google» (ANBU 14, con las skills de SEO de Orkas, D-0127 (WEB)).
   - **Cuidado:** Google castiga páginas vacías o casi iguales. Solo se crea una página si tiene datos reales y distintos.

**Detalle de método:** quitaron toda cita que no se pudiera rastrear y cada cita lleva episodio y minuto. Ya está cubierto por la regla de fuentes citadas (D-0096) y por `reporte-sin-adivinar` (D-0122 (WEB)); se agrega a esa skill como ejemplo del nivel de exactitud (Cheadle cita el artículo de la ley; Ijichi, la norma de la DGII con número y fecha).

**¿Sirve a una idea a futuro?** No a ALOIO Academy ni a Kage Bunshin.

**CASBI (dicho por Gregory el 2026-10-31):** CASBI es, por ahora, un **proyecto fallido que hay que reencauzar**. Es importante tenerlo pendiente. El cerebro no tenía ficha de CASBI: se crea `proyectos/casbi.md`.

**Para aplicar en VS Code:**
- Agregar CASBI a la tabla de proyectos y a «Decisiones pendientes» de `docs/bitacora/ESTADO.md`: «Reencauzar CASBI (proyecto fallido por ahora)». Revisar si CASBI tiene repositorio y si debe entrar al cerebro en vivo (D-0079).
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/reporte-sin-adivinar/SKILL.md`: agregar el ejemplo de citas exactas.
- Fichas: Sakura (idea 2, hallazgos con texto fijo); ANBU 14 (idea 3, con su cuidado); Ging: ziwei-doushu queda como caso revisado de Desmonte, sin uso.
- `estudio/servicios-y-precios.md`: anotar como posibles servicios las páginas hechas con datos y las plantillas con reglas (precio y alcance: FALTA).
