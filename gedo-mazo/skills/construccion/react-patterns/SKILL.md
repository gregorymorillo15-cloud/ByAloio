---
name: "construccion:react-patterns"
description: "Cómo ANBU 7 (Revisor web) revisa los componentes de React: el dibujo depende solo de sus datos, los efectos van aparte y se limpian, el estado vive donde se usa, las listas llevan llave estable, los formularios son formularios de verdad y los errores no tumban la pantalla entera. Usar al revisar o escribir archivos .tsx o .jsx."
origen: "ECC (affaan-m/ECC), skill react-patterns y agente react-reviewer, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 7 (gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-construccion-seguridad-desmonte.md), documentación oficial de React (react.dev, reglas de los hooks), CLAUDE.md sección 5 (prohibido escribir claves en un repositorio)"
limites: "ANBU 7 revisa y propone; no reescribe el código. Proponer una biblioteca nueva es nivel 1 y pasa por la regla de oro (fallos conocidos antes de instalar). Lo de seguridad (claves, HTML de afuera, enlaces) también lo revisa ANBU 9."
escaneo: "gedo-mazo/escaneos/construccion/react-patterns.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Costumbres de React en ALOIO

Proyectos con React hoy: Reels Studio (React 18 dentro de Electron), ADJUDICADO, J-ROD y la parte web de Pixel Fund. Antes de revisar, mira la versión de React del `package.json`: lo que es solo de React 19 (acciones de formulario, `useOptimistic`) no se pide en un proyecto con React 18.

## Principios
1. **Dibujar es una función pura de sus datos.** Con los mismos datos y el mismo estado, el componente dibuja lo mismo. Nada de leer la hora, números al azar o variables de fuera del componente mientras dibuja.
2. **Los efectos van fuera del dibujo.** Pedidos, suscripciones y temporizadores van en `useEffect` o en un manejador de evento, y siempre con su limpieza.
3. **Componer, no heredar.** Piezas pequeñas que se combinan con `children` o con ranuras con nombre.

## Hooks
- Siempre arriba del componente, nunca dentro de un `if`, un ciclo o después de un `return` temprano.
- Cada valor que usa un `useEffect`, `useMemo` o `useCallback` va en su lista de dependencias. Un `eslint-disable` de esa regla sin explicación es hallazgo.
- Un hook propio empieza por `use`.
- **No usar un efecto para calcular algo que se puede calcular al dibujar** (por ejemplo, filtrar una lista). Se calcula en el cuerpo del componente.
- Un efecto que se suscribe, abre un temporizador o pide datos devuelve su limpieza; un pedido se corta con `AbortController`.
- Un manejador asíncrono que lee un valor viejo («cierre rancio») se arregla con la forma `setX(previo => …)` o con una referencia.

## Dónde vive el estado
1. Lo usa un solo componente: estado local.
2. Lo usan dos hermanos: se sube al padre común.
3. Lo usan muchos lejanos y cambia poco: contexto (separado por tema, para no redibujar todo).
4. Viene de un servidor o del motor: se guarda como dato recibido, con su estado de carga y de error, no copiado en tres sitios.
- El mismo dato en dos `useState` es hallazgo: uno se deriva del otro.
- Nunca se cambia el estado por dentro (`lista.push(x)`): se crea uno nuevo.

## Listas, formularios y errores
- `key` estable (el identificador del dato), nunca el índice en una lista que cambia de orden o pierde elementos.
- Un formulario usa `<form>`, sus campos llevan `name` y su `<label>`; el envío evita recargar la pantalla.
- La entrada que viene de afuera se valida con un esquema (Reels Studio ya usa `zod`).
- Las partes que cargan datos o llaman al motor van dentro de un límite de error, para que un fallo no deje la pantalla en blanco; el mensaje de error se le muestra a la persona en lenguaje llano.

## Lo que se señala en una revisión

| Gravedad | Qué | Arreglo |
|---|---|---|
| Crítico | `dangerouslySetInnerHTML` con texto que no se limpió | Mostrar como texto, o limpiar con una lista permitida en el mismo lugar |
| Crítico | `href` o `src` con una dirección que viene de afuera sin revisar su esquema (`javascript:`, `data:`) | Aceptar solo `https:` (o las que el proyecto permita) |
| Crítico | Una clave en una variable `VITE_` o en el código de la pantalla | La clave vive en el proceso principal o en el servidor; avisar a ANBU 9 |
| Crítico | Hook dentro de una condición; estado cambiado por dentro | Reglas de arriba |
| Alto | Dependencias incompletas, efecto sin limpieza, efecto para un dato derivado | Reglas de arriba |
| Alto | `key={index}` en una lista dinámica | Identificador estable |
| Alto | Botón hecho con `<div onClick>`; campo sin etiqueta | Ver `construccion:accessibility` |
| Medio | Componente de más de 200 líneas; datos pasados por más de 3 niveles | Partirlo; contexto o composición |
| Medio | `useMemo` o `React.memo` sin una mejora medida | Quitarlo (ver `construccion:react-performance`) |

## Cómo se entrega
Por hallazgo: gravedad, archivo y línea, qué pasa, por qué importa y qué cambiar. Decisión: **APROBADO** (sin críticos ni altos), **con avisos** (solo medios) o **DEVUELTO**. La recibe Kakashi.

## Lo que se cambió del original y por qué
- Se quitó lo de componentes de servidor (RSC), Next.js y acciones de servidor: ningún proyecto de ALOIO los usa hoy; si uno los adopta, se vuelve a la fuente.
- Se juntó con la tabla de gravedades del agente `react-reviewer` y se tradujo.
- Se agregó qué proyecto usa React y la versión que manda (Reels Studio con React 18).
- Se quitó la recomendación de instalar bibliotecas de formularios o de reglas de estilo durante la revisión: instalar es nivel 1.
