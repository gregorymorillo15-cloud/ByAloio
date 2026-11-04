---
name: "construccion:frontend-design-direction"
description: "Cómo ANBU 7 (Revisor web) revisa que una pantalla tenga una dirección de diseño propia y adecuada a quien la usa, y no parezca hecha por IA: propósito, público, tono, un detalle memorable y sus límites, decididos antes de programar. Usar al diseñar o revisar una pantalla nueva o un rediseño."
origen: "ECC (affaan-m/ECC), skill frontend-design-direction, versión v2.2.3 (commit c05b2d66), rescatada por ECC de la propuesta #1659 de linus707"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 7 (calidad de las pantallas: que no parezcan hechas por IA); CLAUDE.md sección 6 (lo visual se le muestra dibujado a Gregory antes de construirlo); sección 7 (decide al ver un piloto terminado y elige por partes)"
limites: "ANBU 7 revisa y propone; no decide el diseño. La dirección visual la elige Gregory al ver bocetos o un piloto (nivel 1 para lo que ve un cliente). No inventa la marca de un cliente: usa la que el cliente dio (por ejemplo brand.json de Reels Studio) o escribe FALTA."
escaneo: "gedo-mazo/escaneos/construccion/frontend-design-direction.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Dirección de diseño

## Antes de programar, se decide por escrito
1. **Propósito:** qué trabajo hace la pantalla.
2. **Público:** quién la repite cada día y qué necesita ver primero.
3. **Tono:** de herramienta (densa, tranquila, para escanear), editorial, técnica, juguetona… uno, dicho con palabras.
4. **Detalle memorable:** una sola idea que haga sentir que alguien lo pensó.
5. **Límites:** tecnología, accesibilidad, rendimiento, tamaños de pantalla y el sistema de diseño que ya exista.

Una herramienta de trabajo diario (como el editor de Reels Studio, D-0028 del proyecto) es densa, sobria y fácil de escanear; una página de presentación puede ser más expresiva. No se le pone cara de página de ventas a una herramienta.

**Regla de ALOIO:** con esa dirección se hacen 2 o 3 bocetos y Gregory elige antes de construir. Si toma una referencia de otra herramienta (por ejemplo Drift en Reels Studio), se toma la idea de organización, no su código ni su aspecto exacto (ver `desmonte:desmonte-en-limpio`).

## Al construir
- La primera pantalla es la herramienta que se usa, no una portada.
- Primero los componentes, colores e íconos que el proyecto ya tiene; un sistema visual nuevo solo con motivo.
- Imágenes reales del tema cuando la pantalla depende de ellas (en Reels Studio, los fotogramas del video), no relleno.
- Colores y medidas en variables (`--color-…`), para que todo quede coherente.
- Medidas estables: barras de herramientas, rejillas, contadores y botones no saltan al pasar el ratón ni al cambiar un texto.
- El texto cabe en pantalla chica y grande; lo largo se parte o se reduce, no se desborda.

## Lo que delata una pantalla hecha por IA (se señala)
- Degradados morados o azules por defecto, manchas de adorno, tarjetas enormes, frases vagas de portada, imágenes de banco que no dicen nada.
- Tarjetas dentro de tarjetas.
- Un solo adorno repetido en todo, cuando el tema pide sobriedad.
- Explicar en la pantalla lo que los controles ya dicen solos.
- Una biblioteca nueva solo para un adorno.

## Lista de revisión
- [ ] La primera vista dice al momento qué es y qué se hace.
- [ ] La jerarquía visual ayuda a escanear y a repetir el trabajo.
- [ ] Los textos caben y no se montan sobre otros.
- [ ] Hay contraste y la paleta no es de un solo tono.
- [ ] Íconos conocidos para acciones conocidas.
- [ ] Medidas estables en rejillas, barras y contadores.
- [ ] El movimiento orienta; no tapa lentitud.
- [ ] Sigue las costumbres del proyecto, salvo motivo claro.

## Lo que se cambió del original y por qué
- Se agregó la regla de ALOIO de bocetos antes de construir y la elección de Gregory.
- Se agregó cómo usar una referencia de otra herramienta sin copiarla.
- Se quitó la recomendación de instalar la skill `frontend-design` de Anthropic: instalar es nivel 1 y no está aprobada.
