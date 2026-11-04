---
name: "construccion:accessibility"
description: "Cómo ANBU 7 (Revisor web) revisa que una pantalla la pueda usar cualquiera, también con teclado o con lector de pantalla, según WCAG 2.2: elementos nativos, contraste, tamaño mínimo de lo que se toca, foco visible y contenido en diálogos, errores explicados con texto y avisos de cambios que se anuncian. Usar al revisar o diseñar cualquier pantalla."
origen: "ECC (affaan-m/ECC), skill accessibility, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "WCAG 2.2 (w3.org/TR/WCAG22), WAI-ARIA Authoring Practices (w3.org/WAI/ARIA/apg), ficha de ANBU 7"
limites: "ANBU 7 revisa y propone; no reescribe. Una revisión de accesibilidad no es una certificación: nunca se dice que una pantalla «cumple WCAG» sin una auditoría completa (misma regla que con las normas ISO, D-0145 (WEB))."
escaneo: "gedo-mazo/escaneos/construccion/accessibility.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Pantallas que puede usar cualquiera

Los clientes de ALOIO son PYMEs: quien usa la app puede ser una persona mayor, con poca vista o que trabaja solo con el teclado. Una pantalla que no se entiende a la primera es un fallo, no un detalle.

## Los cuatro principios (POUR)
- **Se percibe:** contraste de **4.5:1** en texto normal y **3:1** en texto grande y en controles; texto alternativo en imágenes e íconos con significado (`alt=""` en los de adorno, sin «imagen de…»); la pantalla se reacomoda al agrandar el texto.
- **Se opera:** todo funciona con teclado; el foco se ve con claridad; lo que se toca mide al menos **24 × 24** píxeles (mejor 40 a 44); lo que se arrastra tiene otra forma de hacerse con un clic (importante en una línea de tiempo de video).
- **Se entiende:** navegación igual en todas las pantallas; los errores dicen qué pasó y cómo arreglarlo, con texto; no se pide dos veces el mismo dato.
- **Es robusto:** cada control tiene nombre, papel y valor correctos; los cambios que ocurren solos (un render que termina, un error) se anuncian con una región `aria-live`.

## Cómo se revisa un componente
1. ¿Qué es? Botón, enlace, pestaña, deslizador. Primero el elemento nativo de HTML (`<button>`, `<a>`, `<input type="range">`); un papel ARIA solo si no hay nativo.
2. ¿Se ve y se lee? Contraste, texto alternativo, etiqueta.
3. ¿Se usa con teclado? Tab, Enter, Espacio, flechas donde corresponda, `Escape` para cerrar.
4. ¿Se entiende? Mensajes y estados con palabras, no solo con color.
5. ¿Se anuncia? Estados que cambian solos, en `aria-live="polite"`.

## Lo que se señala

| Gravedad | Qué |
|---|---|
| Alto | `<div>` o `<span>` con clic, sin papel ni teclado |
| Alto | Campo sin etiqueta; botón solo con ícono y sin nombre |
| Alto | Diálogo que no contiene el foco o no se puede cerrar con `Escape` |
| Alto | Error o estado indicado solo con color (un borde rojo) |
| Medio | Foco que no se ve; objetivo menor de 24 × 24; salto de niveles de título (`h1` a `h3`) |
| Medio | Menú que no devuelve el foco al botón que lo abrió |

## Cómo se comprueba
- Recorrer la pantalla solo con el teclado.
- En la app de escritorio, abrir las herramientas de desarrollo y mirar el árbol de accesibilidad del elemento.
- Si el proyecto ya tiene `eslint-plugin-jsx-a11y`, correrlo; si no lo tiene, se propone (instalar es nivel 1).

## Lo que se cambió del original y por qué
- Se quitaron los ejemplos de iOS y Android: hoy ningún proyecto de ALOIO es una app nativa de teléfono.
- Se agregó el caso de arrastrar en una línea de tiempo (Reels Studio) y la regla de no decir «cumple WCAG» sin auditoría.
