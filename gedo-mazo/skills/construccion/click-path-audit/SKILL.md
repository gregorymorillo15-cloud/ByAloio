---
name: "construccion:click-path-audit"
description: "Cómo ANBU 10 (Cazador de fallas silenciosas) sigue cada botón de una pantalla de punta a punta para encontrar fallas donde cada función sirve por separado pero juntas se anulan, dejan un estado final equivocado o una carrera entre esperas. Usar cuando las personas dicen que un botón «no hace nada» y las pruebas pasan, o después de un cambio grande en el estado compartido."
origen: "ECC (affaan-m/ECC), skill click-path-audit, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 10 y skills-construccion.md (D-0102); construccion:react-patterns (dónde vive el estado)"
limites: "ANBU 10 solo reporta; no cambia el código. Lee el código y, si hace falta, usa la app solo en un entorno de prueba."
escaneo: "gedo-mazo/escaneos/construccion/click-path-audit.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Seguir cada botón

Ejemplo del original: el botón «Nuevo correo» llamaba a `activarRedactar(true)` y después a `elegirConversacion(null)`. Cada una funcionaba; pero la segunda, de paso, volvía a poner `redactar` en falso. El botón no hacía nada y ninguna prueba lo vio.

## Paso 1 · Mapa de efectos del estado
Para cada almacén de estado (contexto, reductor, `useState` compartido) y cada acción:
```
acción → pone: {...}  BORRA de paso: {...}
```
Y al final, las **reinicializaciones peligrosas**: acciones que borran estado que no les pertenece.

## Paso 2 · Cada botón, en orden
```
BOTÓN: «Renderizar» en Editor.tsx:120
  al hacer clic:
    llamada 1: ponerEstado('renderizando')
    llamada 2: limpiarSeleccion()  → BORRA de paso {estado}  ← CHOQUE
  ESPERADO: la pantalla muestra «renderizando»
  REAL: vuelve a «inactivo»
  VEREDICTO: FALLA
```
Por cada llamada: qué lee, qué escribe, qué efectos tiene en el estado compartido y si borra algo.

## Patrones de falla
1. **Deshacer en secuencia:** una llamada posterior deshace a la anterior.
2. **Carrera entre esperas:** dos pedidos terminan en distinto orden y el estado final depende de cuál llega primero.
3. **Cierre rancio:** un manejador usa un valor viejo.
4. **Falta una transición:** el botón cambia el dato pero no la vista (o al revés).
5. **Camino muerto:** el botón depende de una condición que otra acción siempre deja en falso.
6. **Un efecto que estorba:** el botón pone un valor y un `useEffect` que lo vigila lo vuelve a cambiar; la persona no ve nada.

## Informe
Por falla: botón y archivo con línea, la secuencia, lo esperado, lo real, el patrón y la propuesta de arreglo. Al final, cuántos botones se revisaron y cuántos fallan.

## Lo que se cambió del original y por qué
- El ejemplo de Zustand y Redux se generalizó a cualquier estado compartido de React (Reels Studio no usa esas bibliotecas) y se agregó un ejemplo del editor de video.
