---
name: "construccion:frontend-patterns"
description: "Cómo ANBU 7 (Revisor web) revisa la estructura de una pantalla web o de escritorio: componentes compuestos, hooks propios para la lógica repetida, estado con reductor cuando crece, listas largas que no se traban, cargas por partes, animaciones con medida y, en Electron, la frontera entre la pantalla y el proceso principal. Usar al revisar pantallas en TypeScript."
origen: "ECC (affaan-m/ECC), skill frontend-patterns y agente typescript-reviewer, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 7; documentación oficial de Electron (lista de seguridad: aislamiento de contexto, sin Node en la pantalla, caja aislada, validar lo que llega por IPC); TypeScript estricto (typescriptlang.org); construccion:error-handling"
limites: "ANBU 7 revisa y propone; no reescribe. La frontera de seguridad de Electron también la revisa ANBU 9. Agregar una biblioteca (de animación, de listas, de estado) es nivel 1 y pasa por la regla de oro."
escaneo: "gedo-mazo/escaneos/construccion/frontend-patterns.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Estructura de las pantallas

## TypeScript (lo que no existe como skill aparte)
La ficha nombra `typescript-patterns`, pero **esa skill no existe en ECC** (ni en la v2.2.3 ni en el commit 159e3899; el agente `typescript-reviewer` lo dice). Lo que debía cubrir va aquí:
- `strict` encendido; un cambio que lo afloje en `tsconfig` es hallazgo alto.
- `unknown` y se estrecha, en vez de `any`. Un `as` que calla al compilador o un `valor!` sin comprobación previa es hallazgo.
- Promesas: nada de `promesa` suelta sin `await` o `.catch`; nada de `forEach(async …)`; trabajos independientes con `Promise.all`.
- `JSON.parse` dentro de `try`, y lo leído se valida con un esquema (`zod`).
- `===` siempre; `const` por defecto; funciones públicas con su tipo de salida.
- Errores: `throw new Error("…")`, nunca un texto suelto; ningún `catch {}` vacío (ver `construccion:error-handling`).
- La prueba mecánica: el `typecheck` del proyecto (`npm run typecheck`). Si no pasa, la revisión se detiene ahí.

## Componentes
- **Compuestos:** una pieza con partes que comparten estado (pestañas, línea de tiempo con pistas) se arma como `<Pestanas>` + `<Pestanas.Lista>` + `<Pestanas.Panel>`, con un contexto interno.
- **Hooks propios** para la lógica que se repite: cargar datos con su estado de carga y error, esperar a que la persona deje de escribir, recordar un valor.
- **Reductor** (`useReducer`) cuando el estado tiene varias partes que cambian juntas (por ejemplo, el estado de un render: en cola, renderizando, terminado, falló). Cada acción con nombre; el reductor no tiene efectos.

## Rendimiento visible
- Listas largas (más de 50 filas con contenido) se «virtualizan»: se dibuja solo lo que se ve.
- Lo pesado y poco usado se carga por partes (`lazy` y `Suspense`).
- Detalle en `construccion:react-performance`.

## Animación
- Solo para explicar un cambio de estado, no de adorno; respeta `prefers-reduced-motion`.
- Detalle en `construccion:make-interfaces-feel-better`.

## Teclado y foco
- Todo se puede usar con teclado; el foco se ve; un diálogo atrapa el foco, se cierra con `Escape` y lo devuelve al botón que lo abrió (ver `construccion:accessibility`).

## Electron (Reels Studio)
Una app de escritorio tiene dos lados: la **pantalla** (React) y el **proceso principal** (Node, con acceso al disco y al motor). Lo que se revisa en la frontera:
- `contextIsolation: true`, `nodeIntegration: false` y, salvo motivo escrito, `sandbox: true`. Un `sandbox: false` sin motivo es hallazgo alto.
- La pantalla habla con el principal solo por el puente del `preload` (`contextBridge`), con funciones concretas («renderizar video», «elegir carpeta»), nunca con un `ipcRenderer` entero expuesto.
- El proceso principal valida cada mensaje que le llega (forma con `zod`, rutas dentro de las carpetas permitidas) antes de tocar el disco o lanzar el motor.
- Las órdenes al motor se lanzan con lista de argumentos, sin `shell`.
- Abrir un enlace externo solo con direcciones `https:` revisadas.
- Ninguna pantalla dice «listo» si el motor no confirmó (E-0018 de Reels Studio: se quitó un éxito falso).

## Lo que se señala

| Gravedad | Qué |
|---|---|
| Crítico | `eval`, `new Function` o `innerHTML` con texto de afuera; `child_process` con texto de afuera en una orden; ruta de afuera sin contener |
| Crítico | Clave escrita en el código o en una variable que llega a la pantalla |
| Alto | Frontera de Electron abierta (ver arriba); `any` o `as` sin motivo; promesa suelta; `catch` vacío |
| Medio | `console.log` olvidado; números o textos mágicos; nombres que no siguen camelCase y PascalCase |

## Lo que se cambió del original y por qué
- Se agregó la parte de TypeScript (tomada del agente `typescript-reviewer`) porque la skill `typescript-patterns` de la ficha no existe en la fuente.
- Se agregó la frontera de Electron, que la fuente no trae y Reels Studio necesita; sale de la lista de seguridad oficial de Electron.
- Se quitaron los ejemplos largos de código y la recomendación de Framer Motion: agregar bibliotecas es nivel 1.
