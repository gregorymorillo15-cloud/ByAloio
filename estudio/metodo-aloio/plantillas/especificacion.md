# Especificación · (nombre del proyecto)

_Plantilla de la etapa cero (D-0183 y D-0189 del cerebro; detalle en `docs/metodo-aloio/METODO.md`, «La etapa cero completa»). Un agente no debe tener que adivinar nada que cambie el producto: si tiene que suponer un dato, un estado o qué hacer ante un fallo, falta una pieza. Lo que no se sepa se escribe FALTA. En un proyecto pequeño todo va en este archivo (8 a 15 páginas); en uno mediano se divide en `docs/especificacion/`._

## 1. Propósito, meta y lo que no se hará (P01 · fase 0)
- **Problema con su número de hoy (línea base):** (ejemplo: «45 minutos por expediente»)
- **Meta con número:**
- **Lo que el proyecto no hará** (al menos 3, aprobadas por el cliente):
  1.
  2.
  3.
- **Quién está involucrado:**

## 2. Cómo funciona hoy el negocio (P02 · fase 0)
- **Proceso validado por el cliente:**
- **Estados por los que pasa cada caso:** (ejemplo: borrador → revisado → firmado)
- **Reglas que el sistema nunca permite romper** (las controla el servidor, no solo la pantalla):

## 3. Funciones (P03 · fase 2)
_Cada función con su número, escrita como «cuando pase X, el sistema hace Y»._

### F01 · (nombre)
- Cuando pase … , el sistema hace …
- **Caso bueno:**
- **Caso raro:**
- **Caso de error:**
- **Seguridad:**

## 4. Velocidad, disponibilidad y costo (P04 · fase 2)
- Cuánto tarda (con número):
- Cuánto tiempo puede estar caído:
- Cada cuánto se respalda y cuánto se puede perder:
- **Tope de costo mensual** (servidores, servicios e IA):

## 5. Arquitectura y contratos (P05 · fase 3)
- Piezas del sistema y cómo se conectan:
- Lo que cada pieza recibe y entrega (contratos, para que los agentes no inventen nombres ni formatos):
- Cada decisión con sus alternativas descartadas y su porqué: en `docs/bitacora/DECISIONES.md`.

## 6. Datos y privacidad (P06 · fase 2)
- Qué datos se guardan y de qué tipo; cuáles son sensibles:
- **Dueño de los datos:** el cliente. ALOIO los trata por encargo.
- Cuánto tiempo se guardan y cómo se borran al terminar el contrato:
- **No se usan datos reales en pruebas** (Ley 172-13, ISO 27701).

## 7. Amenazas y protecciones (P07 · fase 2)
_En `docs/cumplimiento-iso.md` del proyecto: las amenazas (de la web y, si lleva IA, órdenes escondidas, sacar datos por una herramienta, hacer de más), la protección de cada una y la firma del cliente si decide no pagar una protección. Si lleva IA, evaluación de su impacto en las personas (ISO 42001, guía ISO 42005)._

## 8. Servicios de afuera (P08 · fase 2)
| Servicio | Costo | Límites | Cómo se entra (llaves nunca en pantalla ni en código) | Qué pasa si se cae |
| --- | --- | --- | --- | --- |
| | | | | |

## 9. Pantallas (P09 · fase 4)
_El recorrido y los campos de cada pantalla, con sus 4 estados: vacía, cargando, error y listo. Dibujo solo donde aporte; lo visual se muestra dibujado antes de construirlo._

## 10. La IA del producto (P10 · fase 2, solo si lleva IA)
- Para qué se usa y para qué no:
- Herramientas y permisos:
- Acciones que esperan aprobación de una persona:
- Cómo se defiende de órdenes escondidas:
- **Pruebas de calidad en `evals/`:** regla de ALOIO, al menos 20 casos antes de abrir a usuarios reales, sacados de fallos reales y de las pruebas a mano, y uno más con cada error nuevo.

_P11 (repositorio base con sus protecciones) vive en el repositorio y P12 (plan, pruebas y operación) en `docs/PLAN.md`. Al cerrar la fase 5: `docs/etapa-cero-cierre.md`._
