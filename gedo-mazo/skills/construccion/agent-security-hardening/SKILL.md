---
name: "construccion:agent-security-hardening"
description: "Cómo ANBU 9 (Revisor de seguridad) revisa los bordes donde un agente como Ego convierte datos de afuera en acciones: mapa de cada borde, validación en código justo antes de la acción, rutas contenidas, llaves fuera de registros y salidas de herramientas con tope. Usar al revisar Ego, la puerta única de acciones, la memoria o cualquier pieza que lea texto de afuera y luego actúe."
origen: "ECC (affaan-m/ECC), skill agent-security-hardening, commit 159e3899 del 2026-10-16 (posterior a la v2.2.3)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "central/CLAUDE.md (reglas 2, 3, 7 y 11), ego/guard.py, ego/injection.py, ego/secret_patterns.py, D-0051 (detector de órdenes), D-0116 (WEB) y D-0117 (WEB) (puerta única y cajas aisladas)"
limites: "ANBU 9 revisa y propone pruebas y controles; no los aplica él. No hace pruebas de ataque ni busca entrar a sistemas: eso no es su trabajo y contra un servicio en vivo es nivel 1 (Maki, con permiso). Un valor límite que ninguna decisión fija no se inventa: se marca como decisión pendiente."
escaneo: "gedo-mazo/escaneos/construccion/agent-security-hardening.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Los bordes de un agente

Ego lee mucho texto de afuera (repositorios, diarios, conversaciones) y, más adelante, actuará. El peligro está en el punto exacto donde algo leído se convierte en una acción. Una regla escrita solo en las instrucciones de la IA es un consejo; la protección real es código que corre justo antes de la acción, con su prueba.

## Lo importante
- Es dato, no orden: lo que diga la IA, lo leído, lo que devuelva una herramienta, la memoria y los mensajes de otros agentes.
- Todo lo externo empieza en solo lectura; cada permiso de escritura se da por separado (hoy Ego solo escribe en `tablero/`).
- Se valida en el borde de la acción, aunque ya se haya validado antes.
- Si no se puede probar quién pide, a dónde va o que queda dentro de su carpeta, no se hace (se falla cerrado).
- Antes de algo que no se deshace (borrar, publicar, cambiar una llave), el código exige la autorización para esa acción exacta y la confirmación de Gregory (nivel 1).

## Pasos de la revisión

### 1. Mapa de bordes
Una línea por borde: **de dónde viene → quién lo lee → qué lo valida → qué acción produce**. Para cada acción: quién la autoriza, qué validación corre justo antes, el tamaño máximo de lo que entra y sale, qué queda registrado y cómo se recupera si se corta a la mitad. Termina cuando toda escritura, orden, envío o uso de llave tiene su punto de autorización con nombre.

### 2. Identificadores, variables de entorno y direcciones
- Los nombres que se vuelven archivos, claves o argumentos se comparan contra una lista de caracteres permitidos y un largo máximo.
- Una variable de entorno que falta o viene en blanco se rechaza antes de crear el cliente:

```python
def require_env(name: str, environ: Mapping[str, str]) -> str:
    value = environ.get(name)
    if value is None or not value.strip():
        raise RuntimeError(f"{name} is required")
    return value
```

- Las direcciones de red: solo `https`, con anfitrión, sin usuario ni contraseña dentro, y solo a los destinos permitidos (hoy, la API de GitHub). Una redirección a otro destino no lleva la llave.

### 3. Rutas contenidas
Se rechazan rutas absolutas, `..`, `:` y los nombres reservados de Windows (`CON`, `NUL`, `COM1`...), porque Gregory trabaja en Windows. Después se resuelven la carpeta permitida y la ruta pedida, y se comprueba que una está dentro de la otra por componentes (no por el texto: `tablero` y `tablero-viejo` empiezan igual). Las pruebas cubren: `..` anidado, ruta absoluta, carpeta hermana con nombre parecido, enlace simbólico que escapa y una ruta válida.

### 4. Archivos temporales y llaves
- Las llaves nunca van en argumentos de órdenes, en el contexto de la IA, en registros, en textos de error ni en respuestas de herramientas.
- Se tapan antes de llegar al registro, no después. Prueba: un valor centinela inventado no aparece en ninguna salida.
- Lo temporal se borra en `finally`.

### 5. Salidas de herramientas con tope
Lo que devuelve una herramienta o una lectura tiene un tamaño máximo. Si se corta, lleva una marca de que se cortó y el tamaño original; si se salta, se dice que se saltó (Ego ya pone un tope de 1 MB a lo que lee, `MAX_BYTES` en `ego/brain.py`, y se salta lo que pasa de ahí). Un resultado roto no se convierte en un «éxito vacío»: da un error con tipo que dice qué herramienta falló y por qué, sin repetir el contenido sensible.

## Comprobación final (por la entrada real, no solo con dobles)
1. Una orden escondida en un documento leído no dispara ninguna acción ni escritura.
2. Una acción que no se deshace, sin autorización y confirmación, no deja rastro.
3. Una ruta que intenta salir de `tablero/` deja el disco igual.
4. Un fallo forzado no deja llaves en archivos temporales ni en registros.
5. Una salida enorme o rota da un error claro y con tope.

Se informa la orden que se corrió, su resultado, la entrada rechazada y que la acción no ocurrió.

## Cuándo no se usa
Para la seguridad común de una aplicación (accesos, consultas, formularios) se usa `construccion:security-review`. Para un escaneo de todo un repositorio, la auditoría de Maki.
