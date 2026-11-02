---
name: "construccion:search-first"
description: "Cómo ANBU 1 (Planificador) busca lo que ya existe antes de proponer algo nuevo: primero en el propio repositorio, el cerebro, Gedo Mazo y los otros proyectos de ALOIO, después en la biblioteca estándar de Python, y solo al final en paquetes de terceros, que pasan por la regla de oro. Usar antes de planear una función, una utilidad o una integración nueva."
origen: "ECC (affaan-m/ECC), skill search-first, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "CLAUDE.md global (regla de oro: fallos conocidos antes de instalar), central/CLAUDE.md (sin bibliotecas de terceros para funcionar; piezas de Pixel Fund para estudiar), INDICE.md, gedo-mazo/CATALOGO.md, lección activa E-0009 y E-0019 (WEB) en docs/bitacora/ERRORES.md"
limites: "Buscar y recomendar es nivel 3. Instalar cualquier paquete es nivel 1: antes se investigan sus fallos conocidos y Gregory lo aprueba. No decide cambiar la arquitectura aprobada. Si un canal de búsqueda no estuvo disponible, lo dice; no reporta «no hay nada» sin haber buscado."
escaneo: "gedo-mazo/escaneos/construccion/search-first.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob"
---

# Buscar antes de construir

Antes de escribir algo nuevo, se busca si ya existe. En ALOIO el orden importa, porque cada paquete de terceros es un riesgo que hay que revisar y explicarle a Gregory.

## Orden de búsqueda

1. **El repositorio abierto.** `rg` (o Grep) por nombres de funciones, módulos y pruebas parecidas. En `central/`, mirar `ego/` y `tests/fakes.py` antes de crear otra pieza igual.
2. **El cerebro y Gedo Mazo.** `INDICE.md` primero, después `docs/bitacora/DECISIONES.md` (¿ya se decidió?) y `gedo-mazo/CATALOGO.md` (¿hay una skill para esto?). Es la lección activa de E-0009: antes de decir que algo falta, revisar todas las fuentes.
3. **Los otros proyectos de ALOIO.** Lo que ya se resolvió en Pixel Fund, ADJUDICADO o J-ROD se estudia y se adapta (por ejemplo, `central/CLAUDE.md` nombra las piezas de Telegram y de IA de Pixel Fund). Se toma la idea, no se copia a ciegas.
4. **La biblioteca estándar de Python.** Ego funciona sin bibliotecas de terceros (`dependencies = []`): fechas (`datetime`, `zoneinfo`), configuración (`tomllib`), base de datos (`sqlite3`), red (`urllib`), pruebas (`unittest.mock`).
5. **Paquetes de terceros, solo si nada de lo anterior sirve.** Entonces se aplica la regla de oro completa: fallos conocidos (CVE, avisos de GitHub, OSV), protección para cada uno, versión fija con dos semanas de uso, y explicación en llano a Gregory antes de instalar.

## Cómo se decide

| Lo que se encontró | Qué se hace |
|---|---|
| Ya existe en el repositorio | Se reutiliza o se extiende; no se duplica |
| Existe en otro proyecto de ALOIO | Se adapta, citando de dónde salió |
| Lo cubre la biblioteca estándar | Se usa, con una capa fina propia si hace falta |
| Solo existe como paquete de terceros | Se propone a Kakashi con su revisión de fallos; decide Gregory |
| No existe nada | Se construye, pequeño y con pruebas |

## Lo que se entrega
Una nota breve dentro del plan: qué se buscó, dónde, qué se encontró y la recomendación. Si un canal no se pudo revisar (por ejemplo, un repositorio sin acceso), se dice.

## Errores que se evitan
- Escribir una utilidad sin mirar si ya existe en el repositorio.
- Decir «no hay nada» cuando un lugar no se revisó.
- Meter un paquete grande para una función pequeña.
- Proponer una instalación sin la revisión de fallos conocidos.
