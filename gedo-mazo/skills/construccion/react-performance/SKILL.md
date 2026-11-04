---
name: "construccion:react-performance"
description: "Cómo ANBU 7 (Revisor web) revisa que una pantalla en React no se ponga lenta, por orden de importancia: esperas en cadena que podían ir juntas, código de más al abrir, pedidos repetidos, redibujos de más y dibujo pesado. Siempre midiendo antes de optimizar. Usar cuando una pantalla se traba o al revisar listas largas, contadores en vivo o líneas de tiempo."
origen: "ECC (affaan-m/ECC), skill react-performance, versión v2.2.3 (commit c05b2d66); ECC la adaptó de react-best-practices de Vercel Labs (MIT, v1.0.0)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt); la parte original de Vercel Labs también es MIT"
fuentes: "Documentación oficial de React (react.dev: useMemo, useTransition, useDeferredValue, memo); herramienta Profiler de React; ficha de ANBU 7"
limites: "ANBU 7 revisa y propone; no reescribe. No optimiza sin medir: una propuesta de rendimiento trae el antes y el después medidos o se marca como sin medir. Agregar una biblioteca (de listas, de caché) es nivel 1."
escaneo: "gedo-mazo/escaneos/construccion/react-performance.md (primer escaneo del 2026-11-03; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Pantallas que no se traban

**Regla de ALOIO:** primero se mide (el Profiler de React en las herramientas de desarrollo, o el tiempo real de la acción), después se cambia, después se vuelve a medir. Un `useMemo` sin medición no es una mejora.

## Por orden de importancia

### 1. Esperas en cadena (crítico)
- Dos `await` seguidos que no dependen uno del otro van juntos con `Promise.all`.
- Las comprobaciones baratas (¿hay datos?, ¿hay permiso?) van antes de la espera cara.
- Se empieza a pedir pronto y se espera tarde, solo cuando se usa el resultado.

### 2. Código de más al abrir (crítico)
- Importar directo del archivo que hace falta, no de un «índice» que arrastra toda la biblioteca.
- Lo pesado y poco usado (un editor avanzado, un visor de gráficos) se carga cuando se abre (`lazy`).
- Rutas de importación fijas que el armador pueda leer, no armadas con variables.

### 3. Pedidos de datos
- No pedir lo mismo dos veces desde dos componentes; el dato se guarda en un solo lugar.
- Un solo oyente global (teclado, cambio de tamaño) compartido, no uno por componente.
- Oyentes de desplazamiento pasivos.
- Lo guardado en `localStorage` lleva versión y solo lo necesario.

### 4. Redibujos de más (medio)
- No suscribirse a un estado que solo se usa dentro de un manejador.
- Derivar al dibujar, nunca con un `useEffect` que copia el dato.
- Dependencias simples en los efectos (un número, no un objeto nuevo cada vez).
- Valores por defecto que no son simples (`[]`, `{}`) fuera del componente.
- Para valores que cambian muchas veces por segundo (la posición del cabezal de un video), `useRef` en lugar de estado, y se dibuja solo lo que cambia.
- Actualizaciones que no son urgentes con `startTransition`; resultados caros con `useDeferredValue`.
- Nunca definir un componente dentro de otro: se vuelve a crear en cada dibujo.
- `memo` solo cuando la medición lo justifica y las propiedades no cambian en cada dibujo.

### 5. Dibujo pesado
- Listas largas: dibujar solo lo visible (`content-visibility: auto` o una lista virtual).
- Animar el contenedor, no cada parte de un dibujo SVG; reducir la precisión de las coordenadas de un SVG grande.
- Condiciones con `? :` en vez de `&&` cuando el valor puede ser `0` (se dibuja un «0» suelto).

## Lo que se señala

| Gravedad | Qué |
|---|---|
| Alto | Esperas en cadena independientes; importar una biblioteca entera para una función |
| Alto | Componente definido dentro de otro; efecto que copia un dato derivado |
| Medio | `useMemo`/`memo` sin medición; oyentes repetidos; objetos nuevos como propiedad de un componente memorizado |

## Lo que se cambió del original y por qué
- Se quitó todo lo de servidor (componentes de servidor, acciones de servidor, caché entre pedidos, `after()`, hidratación) y las métricas de Lighthouse de páginas públicas: los proyectos de ALOIO con React son apps de escritorio o de una sola página.
- Se agregó la regla de medir antes y después y el ejemplo del cabezal de un video.
