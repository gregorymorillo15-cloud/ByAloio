---
name: "construccion:error-handling"
description: "Cómo ANBU 5 (Revisor de Python) revisa el manejo de errores: ningún error tragado en silencio, errores con tipo propio, mensajes en español llano para Gregory sin detalles internos ni llaves, reintentos solo para fallos pasajeros y un dato que falta dicho como FALTA. Usar al diseñar o revisar errores, reintentos o mensajes de fallo."
origen: "ECC (affaan-m/ECC), skill error-handling, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "central/CLAUDE.md (reglas 5 y 7: sin IA también funciona; cero claves en registros o mensajes), CLAUDE.md (regla de oro: si un dato no está, se escribe FALTA), ego/github.py (GitHubError) y el arranque de Ego, que dice en español por qué no arranca"
limites: "ANBU 5 revisa y propone; no reescribe. Las fallas que no avisan en código ya entregado son del ANBU 10 (Cazador de fallas silenciosas) cuando esté activo; mientras tanto ANBU 5 las señala en su revisión."
escaneo: "gedo-mazo/escaneos/construccion/error-handling.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Errores que avisan

## Principios
1. **Fallar pronto y en voz alta**, donde ocurre el problema; no esconderlo para que reviente más adelante.
2. **Errores con tipo propio**, no solo un texto: cada pieza tiene el suyo (como `GitHubError`) y se atrapa por su tipo.
3. **Dos mensajes distintos:** el de Gregory, en español llano y sin detalles internos; el del registro, con el contexto completo para depurar, **sin llaves ni datos de clientes**.
4. **Nunca tragarse un error:** todo `except` lo maneja, lo vuelve a lanzar con contexto o lo registra.
5. **Un dato que falta no es un cero.** Si el `ESTADO.md` de un proyecto no trae la fecha del próximo cobro, el resultado es FALTA, no «0 días» ni un valor inventado.

## En Python

```python
class EgoError(Exception):
    """Base for errors Ego explains to Gregory."""

class MissingData(EgoError):
    """A required value is not written anywhere: report FALTA, never guess."""

def read_due_date(text: str) -> date:
    try:
        return date.fromisoformat(text.strip())
    except ValueError as exc:
        # Keep the cause for the log; the message stays plain.
        raise MissingData("FALTA la fecha de cobro") from exc
```

- `raise ... from exc` conserva la causa original.
- Atrapar el error concreto (`ValueError`, `OSError`, `sqlite3.Error`), nunca `except:` a secas.
- Lo que hay que cerrar se cierra con `with`, aunque haya error.

## Reintentos
- Solo para fallos pasajeros (red caída, tiempo agotado, un 5xx de GitHub). Nunca para un 401 o 404: reintentar no lo arregla y, con una llave mala, solo hace más ruido.
- Pocas veces (3), con espera que crece y un tope. Si se agotan, el error sube con su mensaje.
- Si GitHub no responde, Ego sigue con lo que ya tenía guardado y dice de cuándo es (regla 5: sin IA y sin red también funciona).

## Mensajes para Gregory
- En español llano: qué pasó, qué significa y qué hacer. Ejemplo: «No pude leer GitHub: la llave no está puesta. Escríbela al abrir la terminal (pasos en `docs/planes/2026-10-30-fase-1.md`).»
- Sin rastros de pila, rutas internas, JSON ni valores de llaves.

## Lista de revisión
- [ ] Ningún `except` vacío ni que solo hace `pass`.
- [ ] Cada error de una pieza tiene su tipo y su mensaje en español.
- [ ] Los registros no llevan llaves ni datos de clientes (se prueba con un valor centinela).
- [ ] Un dato ausente da FALTA, no un número.
- [ ] Los reintentos solo cubren fallos pasajeros y tienen tope.
- [ ] Hay una prueba para cada camino de error importante.
