---
name: "construccion:blueprint"
description: "Cómo ANBU 1 (Planificador) convierte una fase o un objetivo de varias sesiones en un plan por pasos que cualquier sesión nueva puede seguir sin contexto previo: cada paso con su resumen, archivos, pruebas, órdenes de verificación y «Terminado significa». Usar al empezar una fase de docs/PLAN.md, al planear un cambio grande o una migración; no para tareas de un solo cambio pequeño."
origen: "ECC (affaan-m/ECC), skill blueprint, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "central/CLAUDE.md («Cómo trabajar»: plan detallado en docs/planes/AAAA-MM-DD-fase-N.md), docs/PLAN.md, planes ya hechos en docs/planes/2026-10-30-fase-0.md y 2026-10-30-fase-1.md, ficha de ANBU 1 (gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-construccion-seguridad-desmonte.md)"
limites: "El Planificador no escribe código ni cambia el alcance: si el plan pide algo que docs/PLAN.md o la especificación no dicen, lo sube a Kakashi y a Gregory. El plan lo aprueba Gregory antes de programar. No instala nada ni propone bibliotecas sin la regla de oro (fallos conocidos primero)."
escaneo: "gedo-mazo/escaneos/construccion/blueprint.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob"
---

# Plan por pasos que se sigue en frío

Un buen plan es el que otra sesión, sin haber visto esta conversación, puede tomar y seguir paso a paso. Gregory lo aprueba antes de que se programe una línea (sección 7 del `CLAUDE.md`: el proyecto entero definido antes de VS Code).

## Cuándo se usa
- Al empezar una fase de `docs/PLAN.md` (por ejemplo, la fase 2 de Ego: cálculos).
- Un cambio que toca varias piezas o que no cabe en una sola sesión.
- No se usa para un arreglo pequeño de un solo archivo: ahí basta con la prueba y el cambio.

## Los cinco pasos

1. **Leer antes de proponer.** La fase en `docs/PLAN.md`, la parte de la especificación que cita (`docs/especificacion/ego-v1.md`), las decisiones que nombra (`docs/bitacora/DECISIONES.md`), el código que ya existe y los planes anteriores en `docs/planes/`. Con `construccion:search-first`, comprobar qué ya está hecho.
2. **Dividir.** Entre 3 y 12 pasos, cada uno del tamaño de un cambio que se revisa de una vez. Para cada paso: de qué depende, qué archivos toca y qué riesgo tiene (bajo, medio, alto).
3. **Escribir el plan** en `docs/planes/AAAA-MM-DD-fase-N.md`, con el formato de abajo.
4. **Revisión en contra.** Antes de entregarlo, pasarlo por la lista de «Señales de alarma». Si Kakashi lo pide, un revisor nuevo lo lee buscando huecos.
5. **Entregar** a Kakashi: número de pasos, qué necesita de Gregory (llaves, instalaciones, decisiones) y qué queda FALTA.

## Formato de cada paso

```markdown
### Paso N · <nombre corto>
- **Resumen para empezar en frío:** qué se hace y por qué, en 2 o 3 líneas, sin depender de pasos anteriores.
- **Archivos:** rutas exactas que se crean o cambian.
- **Pruebas primero:** qué pruebas se escriben antes del código (nombre y qué garantizan).
- **Verificación:** órdenes exactas (por ejemplo `uv run pytest tests/test_x.py`, `uv run ruff check .`, `uv run mypy .`).
- **Terminado significa:** lo que se comprueba para darlo por cerrado.
- **Depende de:** ninguno, o el paso que haga falta.
- **Riesgo:** bajo, medio o alto, y por qué.
```

El plan empieza con un resumen de la fase, lo que pide de Gregory antes de empezar y el «Terminado significa» de la fase copiado de `docs/PLAN.md`. Termina con los riesgos y cómo se cuidan.

## Cambios al plan durante la construcción
Un paso se puede partir, agregar, saltar o reordenar, pero se anota en el mismo plan con la fecha y el motivo. Si el cambio toca el alcance de la fase, sube a Gregory antes de seguir.

## Señales de alarma (revisar antes de entregar)
- Un paso sin rutas de archivo o sin forma de verificarlo.
- Un cálculo sin pruebas antes del código (regla 1 de `central/CLAUDE.md`: los números los calcula el código y se prueban).
- Un paso que instala algo, usa una llave nueva o toca producción sin decir que es nivel 1.
- Una fase que no se puede entregar por partes: si nada funciona hasta el último paso, se reordena.
- Un dato que no está escrito en el cerebro: va como FALTA, no inventado.
- Funciones de más de 50 líneas, código repetido o valores fijos en el código que deberían ir en la configuración (lo propio de ALOIO va en la configuración, no en el código).
