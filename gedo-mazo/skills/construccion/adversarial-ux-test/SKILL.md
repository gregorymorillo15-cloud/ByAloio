---
name: "construccion:adversarial-ux-test"
description: "Cómo ANBU 13 (Probador web) se pone en el lugar de un usuario difícil (impaciente, con poca experiencia o con poca vista) para encontrar lo que molesta o confunde, y después filtra sus quejas como persona de producto: falla real, válida pero menor, ruido del personaje o idea de mejora. Usar antes de entregar una pantalla a un cliente."
origen: "Hermes Agent (NousResearch/hermes-agent), skill opcional adversarial-ux-test, versión v2026.9.24 (commit f97608f)"
licencia: "MIT, Copyright (c) 2025 Nous Research (gedo-mazo/licencias/hermes-agent.txt)"
fuentes: "Ficha de ANBU 13 y skills-construccion.md (D-0102); estudio/empresa.md (cliente ideal: PYMEs de RD y Latinoamérica); construccion:accessibility"
limites: "El personaje se inventa para probar, pero no se le atribuye a un cliente real ni se escribe con datos reales. Las quejas sin filtrar nunca se entregan como tareas. Solo en entorno de prueba."
escaneo: "gedo-mazo/escaneos/construccion/adversarial-ux-test.md (primer escaneo y segundo escaneo de esta versión, 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash, Write"
---

# Prueba con un usuario difícil

## Paso 1 · El personaje
Uno concreto, del mundo del cliente, con edad, oficio, qué herramientas usa hoy, qué tiene que hacer con la app y qué odia. Ejemplo para Reels Studio: «la encargada de redes de una agencia de viajes pequeña, 45 años, usa WhatsApp y Canva, tiene 20 minutos entre clientes para sacar un reel; si no lo entiende en 10 segundos, vuelve a Canva». Un personaje vago («un usuario cualquiera») no sirve.

## Paso 2 · Usar la app como él
Hacer su tarea de punta a punta, en su orden y con su paciencia. Anotar cada momento de duda, cada texto que no entiende, cada clic de más.

## Paso 3 · La queja, en su voz
Escribir lo que diría, sin suavizar. Sirve para que nada se escape.

## Paso 4 · El filtro (obligatorio)
Salir del personaje y clasificar cada queja:
- **ROJO, falla real:** cualquier usuario tendría el problema; o es de accesibilidad (letra chica, contraste, áreas de clic). Se arregla.
- **AMARILLO, válida pero menor:** real, solo para usuarios extremos. Se anota.
- **BLANCO, ruido del personaje:** «quiero que sea como en papel»; o arreglarlo complica la app para la mayoría. Se descarta.
- **VERDE, idea de mejora:** una buena idea escondida en la queja (por ejemplo, falta un primer paso guiado). Se propone.

Preguntas del filtro: ¿una persona competente pero ocupada se quejaría igual?, ¿es accesibilidad?, ¿es resistencia a lo digital?, ¿es un paso de más real?, ¿arreglarlo complica al resto?, ¿falta una explicación al empezar?

## Paso 5 · Tareas
Solo las ROJAS y AMARILLAS, con qué pasa, dónde, por qué importa y una propuesta. Las VERDES como propuestas para Gregory.

## Paso 6 · Informe
Personaje, quejas con su color y las tareas. Lo blanco se cuenta, no se lista.

## Lo que se cambió del original y por qué
- El nombre del paso 2 del original usa una grosería; se cambió por «usar la app como él», según la voz de ALOIO.
- Los personajes de ejemplo son del cliente ideal de ALOIO (PYMEs de RD y Latinoamérica).
- Se agregó que el personaje nunca se atribuye a un cliente real.
