---
name: "construccion:design-system"
description: "Cómo ANBU 7 (Revisor web) arma o revisa el sistema visual de un proyecto: saca de lo que ya existe los colores, letras, espacios, esquinas y sombras, los propone como variables con su porqué, califica la pantalla en diez dimensiones y señala lo que delata un diseño hecho por IA. Usar al empezar las pantallas de un proyecto, antes de un rediseño o cuando algo «se ve raro» sin saber por qué."
origen: "ECC (affaan-m/ECC), skill design-system, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 7; construccion:frontend-design-direction; CLAUDE.md sección 6 (lo visual se muestra dibujado antes de construirlo)"
limites: "ANBU 7 propone; el sistema visual de un cliente lo aprueba Gregory y respeta la marca que dio el cliente. No visita sitios de la competencia con un navegador automático ni baja nada de internet para inspirarse sin que la tarea lo pida."
escaneo: "gedo-mazo/escaneos/construccion/design-system.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Sistema visual

## Modo 1 · Armarlo
1. Buscar en el código lo que ya se usa: colores, letras, tamaños, espacios, esquinas, sombras, puntos de quiebre.
2. Juntarlo en una escala corta: espacios de 4 y 8 en 8, unos pocos tamaños de letra, una paleta con nombre (`--color-fondo`, `--color-acento`, `--color-error`).
3. Escribir cada decisión con su porqué en `DESIGN.md` del proyecto y las variables en un solo archivo (CSS o `brand.json` en Reels Studio).
4. Hacer una vista previa sencilla para que Gregory la vea antes de aplicarla.

## Modo 2 · Calificar una pantalla (de 0 a 10 cada una)
1. Colores de la paleta, no sueltos.
2. Jerarquía de títulos y textos.
3. Ritmo de espacios.
4. Lo parecido se ve parecido.
5. Se adapta a tamaños de ventana.
6. Modo oscuro completo (si existe).
7. Movimiento con propósito.
8. Accesibilidad: contraste, foco, áreas de clic.
9. Densidad de información.
10. Pulido: estados al pasar el ratón, de carga, vacíos y de error.

Cada nota con un ejemplo y su arreglo con archivo y línea.

## Modo 3 · Señales de diseño hecho por IA
Degradados en todo, morado-azul por defecto, tarjetas de «vidrio» sin motivo, esquinas redondas donde no van, animaciones al desplazar, portada centrada sobre degradado, letra sin personalidad. Cada señal se reporta con dónde está.

## Lo que se cambió del original y por qué
- Se quitó el paso de investigar tres sitios de la competencia con un navegador automático: no está aprobado como herramienta y no hace falta para revisar.
- Se quitaron las órdenes de ejemplo de otra herramienta (`/design-system …`): en ALOIO se pide por tarea.
- Se agregó `brand.json` de Reels Studio como lugar de la marca del cliente y la vista previa para Gregory.
