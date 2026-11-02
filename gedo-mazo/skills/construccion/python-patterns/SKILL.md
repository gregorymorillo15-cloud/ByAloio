---
name: "construccion:python-patterns"
description: "Cómo ANBU 5 (Revisor de Python) revisa que el código en Python sea claro, con tipos completos y con las costumbres de la casa: Python 3.12, solo biblioteca estándar en Ego, dataclasses, pathlib, context managers, nada de valores mágicos y lo propio de ALOIO en la configuración. Usar al revisar o escribir código en Python."
origen: "ECC (affaan-m/ECC), skill python-patterns, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "central/CLAUDE.md (stack, reglas que no se negocian, código en inglés y lo que lee Gregory en español), central/pyproject.toml (ruff E, F, W, I, B, UP, S; mypy estricto; línea de 110), PEP 8"
limites: "ANBU 5 revisa y propone; no reescribe el código por su cuenta. No cambia la configuración de ruff o mypy para que algo pase. Proponer una biblioteca nueva es nivel 1 y pasa por la regla de oro."
escaneo: "gedo-mazo/escaneos/construccion/python-patterns.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Costumbres de Python en ALOIO

Las herramientas revisan lo mecánico: `uv run ruff check .`, `uv run ruff format --check .` y `uv run mypy .` (estricto). El revisor mira lo que las herramientas no ven.

## Principios
1. **Se lee antes de que se escriba.** Nombres que dicen qué es; una función hace una cosa. Mejor claro que ingenioso.
2. **Explícito.** Nada de efectos escondidos: si una función escribe en disco o habla con la red, se ve en su firma (recibe la ruta o el transporte).
3. **Lo propio de ALOIO va en la configuración**, no escrito en el código (nombres de proyectos, umbrales, horarios). Así se puede replicar en otra empresa (idea Kage Bunshin, `estudio/ideas/`).

## Tipos
- Todas las funciones con tipos completos; mypy estricto no deja pasar lo que falte.
- Tipos modernos: `list[str]`, `dict[str, int]`, `X | None`.
- `Any` solo donde de verdad no se sabe la forma (por ejemplo, un JSON recién leído), y se valida enseguida.
- `Protocol` para lo que se pueda cambiar por un doble en las pruebas (un transporte, un reloj).

## Datos
- `@dataclass(frozen=True)` para valores que no cambian (un resultado de cálculo, una fila leída).
- `Enum` o constantes con nombre en lugar de números o textos sueltos (`Light.RED`, no `"rojo"` regado por el código).
- `pathlib.Path` para rutas, nunca texto armado a mano.
- Fechas con zona horaria (`zoneinfo`), nunca fechas «ingenuas» comparadas con otras que sí la tienen.

## Recursos
- `with` para archivos, conexiones SQLite y todo lo que haya que cerrar.
- Generadores para recorrer listas grandes sin cargarlas enteras.
- `"".join(partes)` en lugar de sumar textos dentro de un ciclo.

## Lo que se señala en una revisión

| Gravedad | Qué | Arreglo |
|---|---|---|
| Crítico | Llave, contraseña o dirección de servidor en el código | Variable de entorno; avisar a ANBU 9 |
| Crítico | `except:` o `except Exception: pass` que se traga el error | Atrapar el error concreto y decirlo (ver `construccion:error-handling`) |
| Crítico | Consulta SQL armada con f-string | Consulta con parámetros (`?`) |
| Crítico | `subprocess` con `shell=True` o texto de afuera en una orden | Lista de argumentos, sin shell |
| Alto | Función pública sin tipos | Tipos completos |
| Alto | Argumento por defecto que cambia (`def f(x=[])`) | `None` y crear dentro |
| Alto | Función de más de 50 líneas, más de 5 parámetros o más de 4 niveles de sangría | Partirla; agrupar parámetros en una dataclass |
| Alto | Código repetido | Una sola función |
| Medio | `print()` para avisos internos | El canal de registro de Ego |
| Medio | `== None`, `type(x) ==`, `from x import *`, nombres que tapan los de Python (`list`, `id`) | `is None`, `isinstance`, importaciones explícitas, otro nombre |

## Cómo se entrega la revisión
Por cada hallazgo: gravedad, archivo y línea, qué pasa y qué cambiar. Al final, la decisión: **aprobado** (sin críticos ni altos), **con avisos** (solo medios) o **devuelto** (algún crítico o alto). La revisión la recibe Kakashi.
