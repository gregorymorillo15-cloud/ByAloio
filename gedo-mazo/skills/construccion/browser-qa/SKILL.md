---
name: "construccion:browser-qa"
description: "Cómo ANBU 13 (Probador web) revisa una pantalla en uso, en cuatro fases: humo (errores en la consola y pedidos fallidos), interacción (cada enlace, formularios con datos buenos y malos), aspecto en varios tamaños contra una base guardada y accesibilidad con teclado. Siempre en modo de solo lectura salvo entorno de prueba. Usar antes de mostrar una pantalla o de cerrar una fase."
origen: "ECC (affaan-m/ECC), skill browser-qa, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 13; construccion:accessibility (WCAG 2.2); construccion:e2e-testing"
limites: "Nunca recorre un camino que cambia datos (pagar, borrar, enviar a un cliente) en producción. Usa cuentas y datos de prueba, nunca los reales; tapa claves y datos personales antes de guardar una captura. Un análisis automático de accesibilidad no basta para decir «accesible»."
escaneo: "gedo-mazo/escaneos/construccion/browser-qa.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Revisar una pantalla en uso

## Primero, el alcance del daño
Por defecto, **solo mirar**. Un recorrido que cambia algo (renderizar sobre una carpeta, borrar, pagar, enviar) se hace solo en un entorno de prueba y con datos de prueba. Las capturas no muestran claves ni datos personales.

## Fase 1 · Humo
1. Abrir la pantalla.
2. Mirar la consola: errores reales (se apartan los avisos de terceros).
3. Pedidos sin fallas (ningún 4xx o 5xx; en Electron, ningún error del proceso principal o del motor en su registro).
4. Captura en el tamaño normal y en uno chico.
5. En páginas públicas: tiempos de carga (LCP < 2,5 s, CLS < 0,1, INP < 200 ms).

## Fase 2 · Interacción
1. Cada enlace y botón de navegación lleva a donde dice.
2. Formularios con datos buenos: se ve el éxito.
3. Formularios con datos malos o vacíos: se ve el error, con palabras.
4. Los recorridos importantes (ver `construccion:e2e-testing`).

## Fase 3 · Aspecto
1. Capturas en tres anchos (en escritorio: ventana chica, normal y grande).
2. Se comparan con capturas base guardadas. **Sin base, el resultado es SIN CONCLUSIÓN, nunca «pasó».**
3. Se señalan saltos de más de 5 píxeles, elementos que faltan y textos desbordados.

## Fase 4 · Accesibilidad
1. Un análisis automático (como axe) si el proyecto lo tiene.
2. Recorrido completo solo con teclado y orden del foco.
3. El análisis automático cubre más o menos un tercio de WCAG: un resultado limpio es necesario, no suficiente.

## Informe
```
Revisión de <pantalla> · <fecha>
Humo: errores de consola (críticos / avisos), pedidos fallidos
Interacción: [✓] o [✗] por cosa probada
Aspecto: diferencias con la base, o SIN CONCLUSIÓN si no hay base
Accesibilidad: hallazgos y lo que se revisó a mano
No se probó: … y por qué
```

## Lo que se cambió del original y por qué
- Se traducen los nombres de las fases y se agrega Electron (registro del proceso principal y del motor).
- Se quita la mención a herramientas de navegador concretas: se usa la que el proyecto tenga aprobada.
