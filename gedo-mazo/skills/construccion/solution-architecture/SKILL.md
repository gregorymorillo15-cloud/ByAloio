---
name: "construccion:solution-architecture"
description: "Cómo ANBU 2 (Arquitecto) toma y deja escritas las decisiones que cuestan caro revertir: parte de lo que de verdad limita (carga, tiempos, datos, equipo), pone las fronteras donde el cambio es independiente, presenta al menos dos opciones con lo que cada una sacrifica y registra el porqué. Usar al diseñar un sistema o pieza grande, al elegir entre opciones de arquitectura o al revisar un diseño."
origen: "headcount (cbrock84/headcount), plugin de Tecnología, skill solution-architecture, commit 7d3ddf1"
licencia: "MIT, Copyright (c) 2026 Chris Brock (gedo-mazo/licencias/headcount.txt)"
fuentes: "CLAUDE.md sección 6 (cada decisión importante con opciones, pros, contras y una recomendación; queda en DECISIONES.md), ficha de ANBU 2 y skills-construccion.md (D-0102)"
limites: "ANBU 2 propone; la decisión de arquitectura que cambia el negocio o cuesta dinero es de Gregory y la técnica pasa por Kakashi. No inventa números de carga o de tiempos: si no están, son FALTA y se preguntan. No copia el material de las fuentes externas que cita; solo las nombra."
escaneo: "gedo-mazo/escaneos/construccion/solution-architecture.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Decisiones de arquitectura

**Arquitectura es lo que cuesta caro revertir.** Lo que se cambia barato después es diseño y no necesita esta ceremonia.

## 1. Primero lo que limita
Antes de dibujar, se escriben las condiciones que de verdad atan, con números:
- cuánto trabajo y de qué forma (por ejemplo, «un render de 60 segundos, uno a la vez, en la PC del cliente»);
- qué tiempo nota la persona;
- qué disponibilidad paga el negocio;
- dónde viven los datos y cuánto se guardan;
- cada cuánto se va a cambiar;
- quién lo va a operar y qué sabe hacer.

«Que escale» no es un requisito; «20 videos por día sin pasar de X dólares de IA» sí lo es. Lo que no esté escrito en el cerebro o en el proyecto es **FALTA** y se pregunta.

## 2. Las fronteras
- Se ponen donde el cambio es independiente y donde cada dato tiene un solo dueño.
- **Prueba:** si un cambio de rutina obliga a tocar y entregar dos piezas a la vez, la frontera está mal.
- Fronteras gruesas hasta tener evidencia de que hacen falta más finas: partir en servicios convierte un fallo sencillo en problemas de red y de datos a medias.

## 3. Lo que se sacrifica, dicho
Cada opción con: qué facilita, qué complica, cuánto cuesta operarla y qué haría falta para revertirla. **Al menos dos opciones creíbles y una recomendación**, como pide la sección 6 del `CLAUDE.md`.

## 4. Se escribe
Decisión, contexto de ese momento, opciones miradas y consecuencias aceptadas. En ALOIO va en `docs/bitacora/DECISIONES.md` del proyecto (o del cerebro), con su número. No se edita: una decisión nueva reemplaza a la vieja y lo dice.

## Nunca
- Diseñar contra condiciones que nadie midió.
- Partir en servicios para que el dibujo se vea ordenado.
- Presentar una sola opción como si no se sacrificara nada.
- Dejar sin escribir una decisión cara de revertir.

## Lo que se cambió del original y por qué
- El registro de decisiones del original se cambió por `DECISIONES.md` del método ALOIO (ECC `architecture-decision-records` quedó fuera por repetirlo).
- No se copió `references/sources.md`: lista libros y normas que no se pueden reproducir; se consultan por su nombre cuando haga falta.
- Se agregó la regla de FALTA y el ejemplo de Reels Studio.
