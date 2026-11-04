---
name: "construccion:prompt-caching-strategy"
description: "Cómo ANBU 2 (Arquitecto) arma las llamadas a la IA para reaprovechar la parte que se repite (instrucciones, herramientas, ejemplos) y pagar menos: parte fija primero y parte que cambia al final, cada cliente y cada proyecto separados, y el ahorro comprobado con los contadores reales de la respuesta. Usar al diseñar una pieza que llama a la IA muchas veces con las mismas instrucciones."
origen: "ECC (affaan-m/ECC), skill prompt-caching-strategy, commit 159e3899 (2026-10-16)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Guía oficial de caché de instrucciones de Claude (platform.claude.com/docs, prompt caching) y de cada proveedor que se use; D-0129 (WEB) (el ahorro solo donde no arriesga la calidad); D-0042 (llaves y caminos de IA separados); ego:cost-aware-llm-pipeline"
limites: "No da precios, mínimos ni tiempos de vida de memoria: salen de la documentación oficial vigente del proveedor, con su fecha, nunca de memoria. La caché no reemplaza los permisos: un cliente nunca reaprovecha la parte de otro. No se rellena una llamada con texto de más solo para alcanzar el mínimo de la caché."
escaneo: "gedo-mazo/escaneos/construccion/prompt-caching-strategy.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Reaprovechar lo que se repite

Ejemplo: Reels Studio va a clasificar decenas de tomas con las mismas instrucciones largas. Si las instrucciones van idénticas y al principio de cada llamada, el proveedor las guarda un rato y las cobra más barato desde la segunda vez.

## Cómo se arma la llamada
- **Parte fija al principio:** herramientas aprobadas, instrucciones, ejemplos estables y material de referencia. Tiene que ser idéntica byte por byte; un cambio (una fecha, un espacio, otro orden de herramientas) rompe el reaprovechamiento desde ese punto.
- **Parte que cambia al final:** la pregunta del momento, la toma que se clasifica, la hora, los datos recién leídos.
- En Claude el orden es: herramientas, después instrucciones de sistema, después mensajes.
- Solo el contexto que hace falta: no se agrega texto para llegar al mínimo de la caché sin justificar su costo y su efecto en la calidad.

## Separación de clientes y proyectos
- Se comprueba el permiso **antes** de reaprovechar algo.
- Lo guardado se separa por cliente, proyecto, cuenta del proveedor, modelo y versión del contenido.
- Una llave de caché es una etiqueta para cobrar y encontrar, **no** una barrera de seguridad.
- No se guardan en registros los textos privados de las llamadas.

## Comprobar el ahorro (sin suponerlo)
Se anotan los contadores que devuelve el proveedor en cada llamada. En Claude: `input_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens` y `output_tokens`. Con la lista de precios oficial vigente (con su fecha) se calcula:
- costo sin caché;
- costo con caché (la primera escritura puede costar más que una lectura normal);
- ahorro real en una semana de uso.
Si el contador de lectura sale en cero, la parte fija no se está reaprovechando (es más corta que el mínimo, o cambió algo).

## Verificación
1. Dos llamadas seguidas con la misma parte fija.
2. La segunda debe mostrar lectura de caché.
3. Cambiar a propósito un byte de la parte fija y ver que deja de reaprovecharse (así se sabe que la prueba mide de verdad).

## Lo que se cambió del original y por qué
- Se quitaron las tablas de OpenAI y Gemini y la calculadora con precios: los precios cambian y en ALOIO se toman de la página oficial del día. Si un proyecto usa otro proveedor, se va a su guía oficial.
- Se agregó el ejemplo de Reels Studio y la regla de no rellenar.
