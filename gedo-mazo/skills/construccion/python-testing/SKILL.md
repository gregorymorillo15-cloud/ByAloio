---
name: "construccion:python-testing"
description: "Cómo ANBU 4 (Guía de pruebas) escribe pruebas en Python con pytest para Ego y los proyectos en Python: estructura, fixtures, parametrize para casos extremos, dobles sin red, archivos temporales y fechas fijas. Usar al escribir o revisar pruebas con pytest."
origen: "ECC (affaan-m/ECC), skill python-testing, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "central/pyproject.toml (pytest 9.1.1 fijo, ruff y mypy estrictos), central/tests/ (fakes.py y el estilo de las pruebas de las fases 0 y 1), central/CLAUDE.md"
limites: "Solo pytest y la biblioteca estándar (unittest.mock) mientras Gregory no apruebe otra herramienta: sumar pytest-cov, pytest-asyncio u otra es nivel 1 y pasa por la regla de oro. Las pruebas nunca usan la red, llaves reales ni datos de clientes."
escaneo: "gedo-mazo/escaneos/construccion/python-testing.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Pruebas en Python con pytest

El ciclo de prueba primero está en `construccion:tdd-workflow`. Aquí va el cómo, con lo que ya usa Ego.

## Cómo se corren (desde `central/`)
- Todo: `uv run pytest`
- Un archivo: `uv run pytest tests/test_projects.py`
- Una prueba: `uv run pytest tests/test_projects.py::test_nombre`
- Parar en la primera falla: `uv run pytest -x` · Repetir solo las que fallaron: `uv run pytest --lf`

## Estructura
- Las pruebas viven en `tests/`, un archivo `test_<pieza>.py` por cada pieza de `ego/`.
- Cada prueba: preparar, actuar, comprobar. Una idea por prueba.
- Con tipos completos (mypy estricto también revisa las pruebas): `def test_x(tmp_path: Path) -> None:`.
- `assert` está permitido solo en `tests/` (ruff, regla S101).

## Casos extremos con `parametrize`
Para tablas de casos (fechas, umbrales, textos raros), una sola prueba con varios casos, cada uno con su nombre. Ejemplo con el umbral de rojo de un producto propio (más de 14 días quieto, D-0044); los nombres de la función son de ilustración:

```python
import pytest

@pytest.mark.parametrize(
    ("idle_days", "is_red"),
    [
        pytest.param(0, False, id="same-day"),
        pytest.param(14, False, id="exactly-limit"),
        pytest.param(15, True, id="over-limit"),
    ],
)
def test_own_product_red_after_14_idle_days(idle_days: int, is_red: bool) -> None:
    assert is_idle_red(idle_days, kind="producto") is is_red
```

Los umbrales salen siempre de la decisión que los fija (aquí D-0044), nunca de memoria.

## Fixtures
- `tmp_path`: carpeta temporal propia de cada prueba (bases SQLite, archivos de prueba). Nunca escribir en el repositorio real.
- `monkeypatch`: cambiar una variable de entorno o una función solo durante la prueba (por ejemplo, simular que falta `EGO_GITHUB_TOKEN`).
- Las fixtures compartidas por varios archivos van en `tests/conftest.py`; si solo las usa un archivo, se quedan en ese archivo.

## Sin red, sin llaves
- Lo que habla con afuera recibe su transporte como parámetro; en las pruebas se pasa un doble de `tests/fakes.py` (`FakeTransport` responde desde una tabla y anota cada llamada).
- Si hace falta simular algo de la biblioteca estándar: `unittest.mock` con `autospec=True`, para que el doble falle si la firma real cambia.
- Ninguna llave real en una prueba. Para comprobar que una llave no se filtra, se usa un valor centinela inventado y se afirma que no aparece en la salida, los registros ni los mensajes.

## Fechas y horas
- Nunca depender del reloj real: la función recibe «hoy» como parámetro, o se fija en la prueba.
- Las fechas de República Dominicana usan `zoneinfo.ZoneInfo("America/Santo_Domingo")`; se prueban el cambio de mes, el de año y el 29 de febrero.

## Errores
```python
def test_missing_date_says_falta() -> None:
    with pytest.raises(ValueError, match="FALTA"):
        parse_due_date("")
```
`match` comprueba el mensaje; el mensaje que lee Gregory va en español.

## Lo que no se hace
- `@pytest.mark.skip` o `xfail` para que la batería pase (prohibido).
- Pruebas que dependen del orden o de lo que dejó otra prueba.
- Pruebas que solo comprueban que «no explotó».
