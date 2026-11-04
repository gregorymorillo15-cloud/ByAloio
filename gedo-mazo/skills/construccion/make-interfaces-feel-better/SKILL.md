---
name: "construccion:make-interfaces-feel-better"
description: "Cómo ANBU 7 (Revisor web) revisa los detalles pequeños que hacen que una pantalla se sienta bien hecha: esquinas que encajan, íconos centrados a la vista, sombras y bordes con motivo, textos que se parten bien, números que no bailan, transiciones precisas y áreas de clic suficientes. Usar en el repaso final de una pantalla."
origen: "ECC (affaan-m/ECC), skill make-interfaces-feel-better, versión v2.2.3 (commit c05b2d66), rescatada por ECC de la propuesta #1659 de linus707"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 7; construccion:accessibility (tamaño mínimo y movimiento reducido)"
limites: "ANBU 7 revisa y propone; no reescribe. Los cambios de aspecto que ve un cliente los aprueba Gregory."
escaneo: "gedo-mazo/escaneos/construccion/make-interfaces-feel-better.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Detalles que se notan

## Principios
- **Esquinas concéntricas:** en superficies redondeadas una dentro de otra, radio de afuera = radio de adentro + relleno. Si el relleno es grande, se tratan como superficies separadas.
- **Centrado a la vista:** un triángulo de «reproducir», una flecha o una estrella centrados por medidas se ven corridos; se corrige el dibujo o se mueve un píxel.
- **Sombras y bordes con motivo:** borde para separar y para el anillo de foco; sombra suave en capas para lo que flota (menús, ventanas). Que funcionen en fondo claro y oscuro.
- **Textos:** `text-wrap: balance` en títulos cortos; `text-wrap: pretty` en descripciones; nada de eso en textos largos ni en código.
- **Números que cambian** (contadores, tiempos de un video, precios, tablas): `font-variant-numeric: tabular-nums`, para que no bailen.
- **Imágenes y fotogramas:** contorno interior muy suave en negro o blanco transparente, nunca del color de la marca.
- **Movimiento:** transiciones de CSS para cambios de estado (se pueden interrumpir); animaciones por fotogramas solo para entradas o cargas. Entrada con opacidad y un pequeño desplazamiento; salida más corta (unos 150 ms); al presionar un botón, `scale(0.96)`. Se respeta `prefers-reduced-motion`.
- **Alcance de la transición:** nunca `transition: all`; se nombran las propiedades. `will-change` solo en `transform`, `opacity` o `filter`, y nunca `all`.
- **Área de clic:** al menos 40 × 40 píxeles (mejor 44) aunque el ícono sea más chico; las áreas no se montan.

## Cómo se entrega
En filas de antes y después, con archivo y propiedad:

| Principio | Antes | Después |
|---|---|---|
| Números | El contador del tiempo salta al cambiar | `tabular-nums` |
| Transición | `transition: all` | Propiedades nombradas |

Se omiten los principios revisados que no cambiaron.

## Lista
- [ ] Esquinas coherentes.
- [ ] Íconos centrados a la vista.
- [ ] Bordes y sombras con motivo.
- [ ] Títulos sin cortes feos.
- [ ] Números tabulares donde cambian.
- [ ] Entradas y salidas cortas, sutiles e interrumpibles.
- [ ] Sin `transition: all` ni `will-change: all`.
- [ ] Controles chicos con área de clic suficiente.

## Lo que se cambió del original y por qué
- Se quitó el suavizado de letras solo para Mac: Gregory y los clientes usan Windows.
- Se agregó el respeto a `prefers-reduced-motion` y los ejemplos del editor de video.
