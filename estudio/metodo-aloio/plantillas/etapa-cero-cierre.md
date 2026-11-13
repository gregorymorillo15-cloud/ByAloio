# Cierre de la etapa cero · (nombre del proyecto)

_Las 6 puertas (D-0183 y D-0189 del cerebro). Se revisan al terminar la fase 5. Si una no pasa, se vuelve a la pieza que falla. Cada casilla, con quién la revisó y la fecha._

- [ ] **G1 · Nada abierto cambia el producto.** Puede quedar alguna pregunta, pero ninguna que cambie lo que se construye; investigar más ya no cambia decisiones; ningún requisito usa palabras sin medida («rápido», «fácil»): llevan número. · Revisó: · Fecha:
- [ ] **G2 · Lo dudoso está probado.** Cada servicio de afuera dudoso tiene una prueba rápida que funcionó, y las cuentas de costo y tiempo cuadran con P04. · Revisó: · Fecha:
- [ ] **G3 · Todo tiene su tarea y su prueba.** Cada función, cada regla del negocio y cada protección tiene una tarea en `docs/PLAN.md` y al menos una prueba (en IA, sus casos de P10). · Revisó: · Fecha:
- [ ] **G4 · Revisión en frío.** Un revisor aparte que no participó (subagente nuevo) lee todo y no tiene preguntas que cambien el producto; después lo verifica Gregory. · Revisó: · Fecha:
- [ ] **G5 · Las protecciones funcionan.** Se rompe una prueba a propósito y se intenta tocar un archivo protegido: los ganchos frenan al agente. · Revisó: · Fecha:
- [ ] **G6 · El cliente firma.** Aprueba por escrito los objetivos, lo que no se hará, el papel de cada uno con los datos personales y los costos de operar. En un producto propio, aprueba Gregory. · Revisó: · Fecha:

## Las 12 piezas
| Pieza | Fase | Dónde quedó | ¿Completa? |
| --- | --- | --- | --- |
| P01 Propósito, meta y lo que no se hará | 0 | especificación §1 | |
| P02 Cómo funciona hoy el negocio | 0 | especificación §2 | |
| P11 Repositorio base con sus protecciones | 1 | repositorio | |
| P03 Funciones | 2 | especificación §3 | |
| P04 Velocidad, disponibilidad y costo | 2 | especificación §4 | |
| P06 Datos y privacidad | 2 | especificación §6 | |
| P07 Amenazas y protecciones | 2 | `docs/cumplimiento-iso.md` | |
| P08 Servicios de afuera | 2 | especificación §8 | |
| P10 La IA del producto (si lleva IA) | 2 | especificación §10 y `evals/` | |
| P05 Arquitectura y contratos | 3 | especificación §5 y `DECISIONES.md` | |
| P09 Pantallas | 4 | especificación §9 y maquetas | |
| P12 Plan, pruebas y operación | 5 | `docs/PLAN.md` y `docs/planes/` | |
