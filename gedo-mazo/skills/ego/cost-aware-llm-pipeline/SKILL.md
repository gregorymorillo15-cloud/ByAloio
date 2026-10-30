---
name: "ego:cost-aware-llm-pipeline"
description: "Cómo Ego usa la IA sin pasarse del tope de 50 USD al mes. Elige el modelo según lo difícil de la tarea, cuenta el gasto de cada llamada, reintenta solo los fallos pasajeros, reaprovecha las instrucciones largas y sigue funcionando sin IA al llegar al tope. Usar al programar cualquier llamada de Ego a la IA y al revisar su gasto."
origen: "ECC (affaan-m/ECC), skill cost-aware-llm-pipeline, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "D-0042, D-0082, docs/especificacion/ego-v1.md (§2.6, §4), central/CLAUDE.md"
limites: "No fija precios ni nombres de modelos: salen de la configuración de Ego y de la lista de precios oficial vigente, nunca de memoria. No decide el tope: lo fija Gregory (hoy 50 USD al mes)."
escaneo: "gedo-mazo/escaneos/ego/cost-aware-llm-pipeline.md (2026-10-30, riesgo 0, segura)"
---

# Ego y el gasto en IA

La IA es lo único de Ego que cuesta por uso. Estas reglas la mantienen dentro del tope sin perder calidad donde importa.

## Las reglas de ALOIO
- **Tope: 50 USD al mes (D-0042).** Al 80 % Ego avisa una vez. Al llegar al tope, o si la IA no responde, **sigue funcionando sin IA**: manda los resúmenes con una plantilla fija, con los mismos números, y avisa una vez que está sin IA (§2.6).
- **Dos caminos (D-0042):**
  - **Pruebas:** omniroute con caminos gratuitos. Por ahí no viaja nada sensible del cerebro (`clientes/`, `estudio/costos-fijos.md`, `estudio/formalizacion.md`), porque esos caminos pueden usar los datos para entrenar.
  - **Producción:** clave propia de Anthropic, solo para Ego. Lo sensible solo va por aquí (D-0082).
- **Los números los calcula el código, no la IA (§2.2).** La IA solo redacta; así cada llamada es más corta y más barata.
- **Precios y modelos, en la configuración.** Una lista de modelos con su precio, en el archivo de configuración de Ego (§4). Nunca escritos dentro del código ni recordados de memoria; los precios se confirman en la lista oficial vigente.

## Las cuatro técnicas

### 1. El modelo según lo difícil de la tarea
Lo sencillo (redactar un resumen corto con números ya calculados, clasificar un aviso) va al modelo más barato de la lista. Lo difícil (una pregunta que cruza varios documentos, la postura contraria antes de una decisión grande) va al más capaz. Los límites entre uno y otro están en la configuración y se ajustan con el registro de gasto real.

```python
def elegir_modelo(largo_texto: int, cantidad: int, config: Config) -> str:
    """El modelo barato salvo que la tarea pase los límites de la configuración."""
    if config.modelo_forzado:
        return config.modelo_forzado
    if largo_texto >= config.limite_texto or cantidad >= config.limite_cantidad:
        return config.modelo_capaz
    return config.modelo_barato
```

### 2. Llevar la cuenta sin borrar nada
Cada llamada deja su registro: modelo, palabras de entrada y de salida, costo en dólares y para qué fue. Los registros no se cambian después; el total del mes es la suma. Así el gasto se puede auditar.

```python
@dataclass(frozen=True, slots=True)
class Gasto:
    modelo: str
    tokens_entrada: int
    tokens_salida: int
    costo_usd: float
    para_que: str
```

### 3. Reintentar solo lo pasajero
Se reintenta solo cuando el fallo es pasajero (se cayó la conexión, demasiadas llamadas, error del servidor de la IA): hasta 3 veces, esperando cada vez el doble. Si la clave es inválida o la petición está mal hecha, no se reintenta: se registra y Ego sigue sin IA.

### 4. Reaprovechar las instrucciones largas
Las instrucciones fijas de Ego (personalidad, reglas, skills cargadas) se marcan para que la IA las guarde un rato y no se cobren completas en cada llamada. Lo que cambia en cada pregunta va aparte.

## Cómo se combinan
Antes de cada llamada: ¿se pasó del tope? Si sí, plantilla sin IA. Si no: elegir modelo, llamar con reintento y con las instrucciones reaprovechadas, registrar el gasto y comprobar el 80 %.

## Buenas prácticas
- Empezar siempre por el modelo más barato.
- Comprobar el tope antes de cada tanda, no después.
- Registrar por qué se eligió cada modelo, para ajustar los límites con datos reales.
- Las conversaciones largas se resumen antes de mandarlas (§2.10), que también ahorra.

## Errores que evitar
- Usar el modelo más caro para todo.
- Reintentar cualquier error (se gasta en fallos que no se arreglan solos).
- Escribir nombres de modelos o precios dentro del código.
- Mandar datos sensibles por los caminos gratuitos.

## Lo que se cambió del original y por qué
- Se quitó su tabla de precios de 2026: no está comprobada contra la lista oficial, y en el cerebro no se inventan números (regla de oro). Los precios van en la configuración.
- Se agregaron las reglas propias de ALOIO: el tope, el aviso al 80 %, seguir sin IA y los dos caminos con lo sensible aparte.
- El código de ejemplo se pasó a nombres en español, como el resto de la central (`central/CLAUDE.md`).
