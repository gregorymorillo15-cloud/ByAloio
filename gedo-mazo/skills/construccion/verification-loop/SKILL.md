---
name: "construccion:verification-loop"
description: "Cómo Kakashi (jefe de Construcción) comprueba de verdad una entrega antes de aprobarla: corre las pruebas, la revisión de estilo y de tipos, la cobertura, busca claves y mira qué cambió, y entrega un informe con el resultado real. Usar antes de aprobar el trabajo de un ANBU, de cerrar un paso o una fase del plan, o de unir una rama de trabajo a main."
origen: "ECC (affaan-m/ECC), skill verification-loop, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "central/CLAUDE.md (comprobaciones de Ego), scripts/verificar-cerebro.sh, D-0034 (revisión desde cero), D-0057 (nunca desactivar una prueba), D-0113 (pruebas, ruff y mypy), D-0157 y D-0158 (95 % de cobertura en los cálculos), D-0159 (unir a main solo si está probado)"
limites: "Kakashi corre comprobaciones y lee resultados; no arregla el código él mismo (lo devuelve al ANBU) ni cambia la configuración de una herramienta para que algo pase. Desplegar o instalar algo nuevo es nivel 1."
escaneo: "gedo-mazo/escaneos/construccion/verification-loop.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Comprobar antes de aprobar

Un «terminado» sin el resultado de las pruebas a la vista no se acepta. Kakashi corre las comprobaciones él mismo, aunque el ANBU diga que ya las corrió, y escribe el resultado real, aunque falle.

## Cuándo
- Antes de aprobar el trabajo de un ANBU.
- Antes de marcar `[x]` un paso del plan o cerrar una fase con su «Terminado significa».
- Antes de unir una rama `trabajo/…` a `main` (D-0159).

## Las seis comprobaciones (en Ego, desde `central/`)

1. **Pruebas:** `uv run pytest`. Anotar cuántas pasan y cuántas fallan. Si alguna falla, se para aquí: DEVUELTO.
2. **Cobertura:** `uv run coverage run -m pytest -q` y `uv run coverage report`. Los módulos de cálculo de la fase 2 piden 95 % o más con ramas (D-0157); el resto se informa y no frena.
3. **Estilo:** `uv run ruff check .` y `uv run ruff format --check .` (nunca `ruff format` sin `--check` ni `prettier --write`: cambian archivos).
4. **Tipos:** `uv run mypy .` (estricto).
5. **Claves y datos:** buscar en lo cambiado claves, contraseñas, direcciones de servidores y datos de clientes (`git diff main...HEAD` y `grep`). Si aparece una, se señala sin repetir su valor y es DEVUELTO (D-0057).
6. **Lo que cambió:** `git diff --stat main...HEAD` y `git log --oneline main..HEAD`. Cada archivo cambiado tiene que ser parte de la tarea (criterio 2 de Kakashi: «hace lo que pide la tarea, y nada más»).

Para todo el cerebro: `bash scripts/verificar-cerebro.sh` (incluye las pruebas de los scripts, Gedo Mazo y el código de Ego). Los avisos de proyectos con «cambios que el cerebro no tiene» son esperados (E-0017) y no frenan; cualquier aviso de código, sí.

En otro proyecto se usan sus propias órdenes (las de su `CLAUDE.md`); si no están escritas, se dice FALTA, no se inventan.

## Lo que también se mira
- **Ninguna prueba desactivada, saltada ni borrada** (`skip`, `xfail`, una prueba que desaparece del conteo): es DEVUELTO aunque todo pase (D-0057).
- **La bitácora y la documentación** se pusieron al día en el mismo cambio (criterio 4).
- **Si toca datos, accesos, dinero o llaves**, pasó también por ANBU 9 (criterio 5).

## Informe

```
COMPROBACIÓN · <tarea> · <fecha>
Pruebas:    PASA / FALLA (X de Y)
Cobertura:  X % con ramas (módulos de cálculo: X %)
Estilo:     PASA / FALLA (X avisos)
Tipos:      PASA / FALLA (X errores)
Claves:     PASA / FALLA (X hallazgos, sin repetir valores)
Cambios:    X archivos; fuera de la tarea: ninguno / <cuáles>
Decisión:   APROBADO / DEVUELTO (<motivo>)
```

Se escribe en español llano para Gregory; los nombres de archivos y órdenes, tal cual.
