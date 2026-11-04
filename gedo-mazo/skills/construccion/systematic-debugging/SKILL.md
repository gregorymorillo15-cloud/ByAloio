---
name: "construccion:systematic-debugging"
description: "Cómo ANBU 12 (Resolvedor de errores) encuentra la causa de fondo de una falla antes de proponer un arreglo: la repite a voluntad, achica dónde puede estar, escribe una hipótesis que pueda ser falsa, la comprueba directo, explica todo el síntoma y prueba el arreglo volviendo a poner la falla. Usar ante una prueba que falla, un error, algo intermitente o un arreglo que no funcionó."
origen: "headcount (cbrock84/headcount), plugin de Tecnología, skill systematic-debugging, commit 7d3ddf1"
licencia: "MIT, Copyright (c) 2026 Chris Brock (gedo-mazo/licencias/headcount.txt)"
fuentes: "CLAUDE.md sección 9 (cada error resuelto va a docs/bitacora/ERRORES.md con su causa); D-0057 (prohibido desactivar una prueba); ficha de ANBU 12 y skills-construccion.md (D-0102)"
limites: "ANBU 12 no instala nada nuevo sin aprobación (nivel 1, regla de oro), no despliega para «ver si funciona» y no deja como arreglo una espera más larga, una comprobación apagada ni un error tragado. Nunca desactiva una prueba."
escaneo: "gedo-mazo/escaneos/construccion/systematic-debugging.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write, Edit"
---

# Depuración con causa de fondo

## La regla
**Ningún arreglo antes de probar la causa.** Un cambio que hace desaparecer el síntoma sin explicación no arregla nada: mueve la falla a donde nadie mira.

## Método
1. **Repetirla a voluntad.** Si no se puede provocar cuando uno quiere, no se sabrá cuándo quedó arreglada. «A veces» significa que falta encontrar la variable: orden, tiempo, estado, entorno o datos.
2. **Achicar dónde está.** Partir a la mitad: qué guardado (`git bisect`), qué entrada, qué rama, qué capa. Cada paso descarta la mitad.
3. **Una hipótesis que pueda ser falsa.** «El motor lee el archivo antes de que la app termine de escribirlo» es una hipótesis; «algo pasa con los archivos» no.
4. **Comprobarla directo:** una línea de registro, un punto de parada, una prueba. Probarla, no deducirla.
5. **Explicar todo el síntoma.** Si la causa explica el error pero no por qué empezó el martes, se encontró *una* falla, no *la* falla.
6. **Arreglar y volver a poner la falla.** Se deshace el arreglo y la prueba debe fallar otra vez; así se prueba que fue la causa y no casualidad.

## Lo que se evita
- **Cambios en ráfaga:** tocar varias cosas a la vez; después no se sabe cuál arregló.
- **«Debe ser algo inestable»:** no es un diagnóstico. Una prueba que falla a veces avisa de una carrera, un orden o un estado compartido.
- **Tapar el síntoma:** atrapar la excepción, reintentar, alargar la espera, sin saber qué lo causó.
- **Creer en el lugar del mensaje de error:** donde aparece casi nunca es donde nace.

## Nunca
- Cerrar una falla sin una prueba que falló antes del arreglo y pasa después.
- Desplegar para ver si funciona.
- Cambiar el entorno y el código en el mismo paso.
- Dejar una ayuda de depuración como arreglo (una espera más larga, una comprobación apagada, un error tragado).

## Entrega
La forma de repetirla, la causa probada, el arreglo y la comprobación de que el arreglo ataca esa causa. Lo que se descartó y cómo. La lección va a `docs/bitacora/ERRORES.md` con su causa (CLAUDE.md, sección 9).

## Lo que se cambió del original y por qué
- Se agregó dónde queda la lección en el método ALOIO y la regla de no desactivar pruebas.
- El ejemplo de hipótesis se cambió por uno de Reels Studio.
