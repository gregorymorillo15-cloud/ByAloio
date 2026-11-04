---
name: "construccion:react-testing"
description: "Cómo ANBU 4 (Guía de pruebas) prueba las pantallas en React como las ve y usa una persona: buscar por papel y etiqueta, interactuar como un usuario, esperar lo que aparece sin tiempos fijos, simular lo de afuera en el borde (en Electron, el puente del preload) y no mirar las tripas del componente. Usar al escribir pruebas de componentes de Reels Studio, ADJUDICADO, J-ROD o Pixel Fund."
origen: "ECC (affaan-m/ECC), skill react-testing, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 4 y skills-construccion.md (D-0102); documentación oficial de Testing Library (testing-library.com, prioridad de consultas y user-event); construccion:tdd-workflow; D-0057"
limites: "ANBU 4 nunca desactiva, salta ni borra una prueba. Agregar Vitest, Testing Library u otra biblioteca de pruebas a un proyecto es instalar: nivel 1 y regla de oro, con versión fija. Las pruebas de punta a punta de la app entera son de ANBU 13."
escaneo: "gedo-mazo/escaneos/construccion/react-testing.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write, Edit"
---

# Pruebas de pantallas en React

**Principio:** se prueba lo que la persona ve y hace, no cómo está hecho por dentro.

Una prueba **sí**: dibuja el componente con los mismos proveedores que en la app; lo usa por papel y etiqueta; comprueba lo visible y los efectos que se notan (se llamó al motor, salió el aviso).
Una prueba **no**: mira el estado interno, las propiedades que pasa a sus hijos ni qué hooks usó; no simula React; no cuenta redibujos.

## Herramientas
- Proyectos con Vite (Reels Studio, J-ROD, Pixel Fund): **Vitest** con **Testing Library**. Si el proyecto no los tiene, se proponen con su versión fija y su revisión de fallos (nivel 1); mientras tanto, se dice que las pantallas no tienen pruebas de componente.
- Una sola herramienta por tipo de prueba en cada proyecto.
- Lo que necesita la app entera (Electron con su proceso principal) lo prueba ANBU 13 con Playwright.

## Cómo buscar en la pantalla (en este orden)
1. Por papel y nombre: `getByRole` con el papel «button» y el nombre visible «Renderizar»; `getByLabelText` con la etiqueta «Carpeta del video».
2. Por texto alternativo o título.
3. `getByTestId` solo como último recurso.
- `getBy…` cuando debe estar; `queryBy…` para comprobar que **no** está; `findBy…` para lo que aparece después de esperar.

## Interactuar
- `userEvent` (simula la secuencia real del navegador), siempre con `await`, creado una vez por prueba. Mejor que `fireEvent`.

## Esperar
- `findBy…` o `waitFor`; nunca `setTimeout` y una comprobación: sale inestable.

## Lo de afuera, en el borde
- En una página web: simular la red en la capa de red, y que **cualquier pedido no simulado haga fallar la prueba** (un pase silencioso es peor que un rojo).
- En Electron: la pantalla habla con el proceso principal por el puente del `preload` (`window.api…`). En la prueba se reemplaza ese puente por un doble con la misma forma del contrato (`construccion:contract-first`), incluidos los casos de error.

## Proveedores
Un `renderConProveedores` en `test-utils.tsx` que envuelve con los mismos contextos de la app.

## Accesibilidad en la prueba
Buscar por papel ya prueba buena parte; si el proyecto tiene un analizador automático, una prueba por pantalla.

## Instantáneas
No para pantallas que cambian seguido: se rompen por cualquier cosa y nadie las lee. Solo para salidas chicas y estables.

## Lo que se señala
- Pruebas que miran las tripas del componente.
- Tiempos fijos para esperar.
- Pedidos sin simular que pasan en silencio.
- Una prueba saltada o con `.only` olvidado.

## Lo que se cambió del original y por qué
- Se agregó el puente de Electron, que es lo que necesita Reels Studio.
- La simulación de red con MSW queda como opción para proyectos web; agregarla es nivel 1.
- Se quitaron los objetivos de cobertura del original: en ALOIO los fija el plan de cada proyecto.
