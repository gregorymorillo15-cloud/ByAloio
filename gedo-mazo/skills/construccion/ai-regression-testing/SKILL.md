---
name: "construccion:ai-regression-testing"
description: "Cómo ANBU 4 (Guía de pruebas) evita que un arreglo hecho por IA vuelva a romperse: la IA que escribe y la que revisa comparten los mismos puntos ciegos, así que cada falla encontrada se convierte en una prueba con su nombre, se prueba que el camino de prueba y el real den lo mismo, y se revisan los patrones de regresión típicos de la IA. Usar cuando un agente cambió lógica, cuando se arregló un error o cuando hay dos caminos (doble y servicio real)."
origen: "ECC (affaan-m/ECC), skill ai-regression-testing, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 4; CLAUDE.md sección 6 (se prueba contra los servicios reales además de los dobles); D-0057 (prohibido desactivar una prueba); docs/bitacora/ERRORES.md (cada error con su causa)"
limites: "ANBU 4 escribe pruebas; nunca desactiva, salta ni borra una prueba, ni la afloja para que pase. Una prueba contra un servicio real que cuesta dinero o usa datos de un cliente necesita su aprobación (nivel 1)."
escaneo: "gedo-mazo/escaneos/construccion/ai-regression-testing.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write, Edit"
---

# Pruebas contra las regresiones de la IA

## El problema
Cuando una IA escribe un arreglo y después lo revisa, lleva los mismos supuestos a los dos pasos:
```
la IA arregla → la IA revisa → «se ve bien» → la falla sigue
```
La salida es una **prueba automática**, que no comparte esos supuestos. Por eso en ALOIO el segundo revisor de lo delicado es otro modelo (D-0173, D-0175), y cada falla deja una prueba.

## Regla de oro: probar donde ya hubo falla
1. Al encontrar una falla, **primero** se escribe la prueba que la muestra (en rojo).
2. Se arregla.
3. La prueba pasa a verde y se queda para siempre, con el nombre de la falla (`test_e0018_render_no_dice_listo_sin_archivo`).
4. La falla va a `ERRORES.md` con su causa.

## Patrones típicos de la IA

| Patrón | Cómo se prueba | Prioridad |
|---|---|---|
| **El camino de prueba y el real no coinciden** (el doble responde una forma, el servicio real otra; la herramienta manual de `tools/` y el motor hacen distinto) | La misma entrada por los dos caminos da la misma forma de respuesta | Alta |
| **Falta un campo** (se agregó al resultado pero no a la consulta o al lector) | Todos los campos obligatorios están en la respuesta | Alta |
| **El estado de error queda pegado** | Después de un error, el estado se limpia | Media |
| **Cambio optimista sin deshacer** | Si el servicio falla, se vuelve al estado anterior | Media |
| **Un `as` o un `Any` esconde un vacío** | El campo no viene vacío ni indefinido | Media |
| **Éxito falso** (dice «listo» sin resultado) | Se comprueba el resultado real, no el mensaje | Alta |

## Dos caminos: doble y real
- Las pruebas rápidas usan dobles (sin red, sin costo).
- Además, una prueba marcada aparte corre contra el servicio real **con datos inventados** (CLAUDE.md sección 6); en Reels Studio, la IA de NVIDIA autorizada para pruebas (D-0027 del proyecto).
- La prueba de igualdad compara la **forma** de las dos respuestas, no el texto exacto que da la IA.

## Revisión de errores después de un cambio
1. Correr las pruebas (obligatorio, primero).
2. Revisión del código.
3. Por cada falla arreglada, su prueba de regresión.

## Hacer y no hacer
- Hacer: la prueba enseguida de encontrar la falla; probar la forma de la respuesta, no cómo está hecho por dentro; pruebas rápidas; nombre de la falla en la prueba.
- No hacer: confiar en la auto-revisión de la IA en lugar de pruebas; saltarse el camino de prueba porque «son datos falsos»; perseguir un porcentaje de cobertura en vez de evitar regresiones.

## Lo que se cambió del original y por qué
- Se quitaron los ejemplos de Next.js, Supabase y su modo «sandbox»: ningún proyecto de ALOIO los usa. Se cambiaron por el doble frente al servicio real, que es la regla de ALOIO.
- Se quitó la orden `/bug-check` de otra herramienta.
- Se agregó el patrón de éxito falso (E-0018 de Reels Studio).
