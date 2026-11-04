---
name: "construccion:e2e-testing"
description: "Cómo ANBU 13 (Probador web) escribe y corre pruebas de punta a punta con Playwright, como lo haría un usuario, también en apps de Electron: recorridos importantes primero, localizadores estables, esperar condiciones y no tiempos, pruebas independientes, evidencia (capturas, trazas) y pruebas inestables que se arreglan, nunca se saltan. Usar antes de cerrar una fase con pantallas o al cambiar un recorrido importante."
origen: "ECC (affaan-m/ECC), skill e2e-testing y agente e2e-runner, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Documentación oficial de Playwright (playwright.dev: localizadores, esperas, trazas y la automatización de Electron con _electron.launch); ficha de ANBU 13 (solo en entornos de prueba, nunca en producción); D-0057 (prohibido desactivar una prueba para que pase)"
limites: "Solo en entornos de prueba y con datos de prueba, nunca en producción ni con cuentas o archivos reales de un cliente. Nunca salta, desactiva ni marca como pendiente (test.skip, test.fixme) una prueba para que la corrida pase. Instalar Playwright o sus navegadores en un proyecto es nivel 1 y pasa por la regla de oro."
escaneo: "gedo-mazo/escaneos/construccion/e2e-testing.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write, Edit"
---

# Pruebas de punta a punta

## Antes de escribir
1. **Recorridos que importan**, por riesgo: alto (dinero, datos del cliente, el resultado que se entrega: en Reels Studio, «elegir carpeta → renderizar → el video sale»); medio (navegar, buscar); bajo (detalles de aspecto).
2. Para cada uno: el camino feliz, un caso borde (carpeta vacía, nombre con tildes o espacios, archivo muy grande) y un caso de error (falta un archivo, el motor falla).
3. ¿Está Playwright en el proyecto? Si no, se propone con su versión fija y su revisión de fallos conocidos (nivel 1); mientras tanto, la prueba se hace guiada (ver `construccion:dogfood`) y se dice así.

## Al escribir
- **Localizadores estables:** primero por papel y nombre visible (`getByRole('button', { name: 'Renderizar' })`), después `data-testid`; nunca rutas de CSS frágiles.
- **Esperar condiciones, no tiempos:** nada de `waitForTimeout`; se espera a que algo aparezca, a una respuesta o a un archivo.
- **Cada prueba independiente:** prepara sus datos y los limpia; ninguna depende del orden.
- **Afirmaciones en cada paso importante**, no solo al final.
- **Objetos de página** para no repetir cómo se usa cada pantalla.

## Electron (Reels Studio)
- Se abre la app con `_electron.launch({ args: ['<carpeta de la app armada>'] })` y se toma la primera ventana.
- Se prueba la versión armada (`build`), no solo el modo desarrollo.
- Los datos de prueba van en una carpeta temporal o en los casos fijos del proyecto, **nunca** en `pruebas/` del cliente ni en su material original.
- El diálogo de «elegir carpeta» se reemplaza en la prueba por una carpeta de prueba conocida.
- Se comprueba el resultado de verdad (el archivo de video existe, dura lo esperado), no solo el mensaje de «listo» (E-0018 del proyecto: un éxito falso).

## Al correr
- Se corre 3 veces seguidas para ver si es estable.
- **Prueba inestable:** se busca la causa (carrera, espera mal hecha, animación, dato compartido) y se arregla. **No se salta ni se marca como pendiente** (D-0057). Si no se puede arreglar en la tarea, se reporta a Kakashi como hallazgo abierto con su evidencia.
- Evidencia: captura al fallar, traza en el primer reintento, video solo cuando ayuda.

## Informe
- Total, pasadas, falladas, inestables, duración.
- Por cada fallo: pasos para repetirlo, qué se esperaba, qué pasó, captura o traza.
- **Lo que no se probó y por qué** (por ejemplo, «sin Playwright en el proyecto: prueba guiada»).

## Lo que se cambió del original y por qué
- Se quitó la cuarentena con `test.fixme` o `test.skip`: en ALOIO no se desactiva una prueba (D-0057).
- Se quitaron Agent Browser (se instala global) y las pruebas de billeteras y Web3: no están aprobados ni se usan.
- Se agregó Electron, que es lo que necesita Reels Studio.
