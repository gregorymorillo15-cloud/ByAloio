# Guía «How to Build a 24/7 AI Trading System With Jev» → Egos Pixel Fund

Revisión del 2026-11-03 de un PDF de 13 páginas que mandó Gregory («Analiza esto pa el Pixel»). Comparado con `Egos-Pixel-Fund` (`docs/01`, `03`, `04`, `12`, `13` y `docs/bitacora/ESTADO.md` del 30-oct). **No hay decisión tomada: es una propuesta.** No se instaló nada.

## Qué es el PDF
Una guía de una comunidad de pago (Skool, «raycfu»; el PDF es en parte publicidad) para armar un **robot que opera las 24 horas** en mercados de criptomonedas «en cadena», haciendo de creador de mercado (pone órdenes de compra y de venta a la vez y gana la diferencia). La IA que usa es **Jev**, de TypeSafe AI (lanzada el 15-sep-2026; empresa real, confirmada por InfoQ y Fortune).

**Jev no escribe texto:** le mandas números y preguntas cerradas, y devuelve en menos de medio segundo una respuesta con su probabilidad: sí/no («¿este movimiento viene de gente informada?» → 0,83), una opción de una lista («¿tendencia, lateral o caos?») o una nota en una escala. Cuesta 0,042 USD por millón de palabras de entrada y la salida es gratis: casi nada.

## La regla central del PDF ya es la nuestra
El PDF dice: «nunca le pidas a la IA que opere». Cuatro capas: **el código calcula, la IA opina, el código decide con sus umbrales, el motor de riesgo tiene la última palabra**. Es exactamente Pixel Fund (`CLAUDE.md` del fondo, reglas 2 a 7; `docs/03`): los indicadores los calcula el código, los agentes solo opinan y solo pueden reducir, la regla de consenso está en código y el Gestor de Riesgo, sin IA, veta. **Pixel Fund es incluso más estricto** (la IA no puede subir ningún peso). Confirma lo decidido; no hay que cambiar nada de fondo.

## Lo que no sirve para Pixel Fund
- **El robot en sí.** Opera cada 0,3 segundos, 24 horas, en cripto, como creador de mercado. El fondo decide una vez al día (16:30 NY) y rebalancea una vez al mes sobre ETF; el laboratorio prohíbe «24/7», apalancamiento y cripto (`docs/12`, regla 4). La velocidad de Jev, que es su gran ventaja, al fondo no le aporta nada.
- **La fórmula de creador de mercado (Avellaneda-Stoikov)** y todo el bucle por bloque: es otro negocio.

## Lo que sí se aprovecha (de más a menos)

| # | Qué | Dónde en Pixel Fund | Cómo está hoy | Cuánto mejora |
| --- | --- | --- | --- | --- |
| 1 | **Comprobar la calibración**: cuando un agente dice «confianza 0,6», ¿acierta 6 de cada 10 veces? Se grafica lo que dijo contra lo que pasó | Regla de consenso (`risk/consensus.py`) y `overlay_outcomes` | La regla usa «confianza ≥ 0,6» como si fuera verdad, pero esa confianza la escribe un modelo de texto y nadie mide si es real. `docs/08` solo lo deja para dentro de 6–12 meses (meta-labeling) | **Mediano.** Es solo código sobre datos que ya se guardan. Ejemplo: si el Técnico dice 0,7 y solo acierta el 40 %, hoy puede recortar QQQ sin motivo y nadie lo ve. Necesita meses de datos para dar un resultado confiable; se puede dejar montado ya |
| 2 | **Fijar la versión exacta del modelo y anotarla en cada decisión** | `config/agents.yaml`, `agent_runs` | Se guarda el modelo, pero las rutas gratuitas de omniroute pueden cambiar de modelo sin avisar (D-0066) | **Pequeño pero barato.** Si un día los recortes cambian de golpe, se sabrá si fue el modelo |
| 3 | **Probar Jev como analista en sombra** (como Kronos): el Técnico y el Macro ya contestan «apoya / neutral / preocupa» con una confianza; Jev contesta lo mismo con una probabilidad real | Analistas (`docs/03`) | Hoy el fondo vive de rutas gratuitas que fallan o desaparecen (bloqueo de `ESTADO.md`) | **Mediano, sin probar.** 42 llamadas al mes costarían centavos. Pero Jev **no explica por qué** (el contrato exige motivos y Telegram los muestra), falla con datos largos o ruidosos (no sirve para Noticias) y su calibración la midió su propia empresa, no nadie de afuera |
| 4 | **Escalera de respaldo explícita** (sano / poca confianza / respuesta tarde / IA caída / límite roto) | Ciclo diario | Ya existe casi entera: si la IA falla, el ciclo sigue sin overlay; el motor de riesgo falla cerrado | **Poco.** Solo faltaría «poca confianza → recortar menos», y la regla de consenso ya lo hace en parte |
| 5 | **Umbrales según lo que cuesta equivocarse** (más exigente para lo caro) | Regla de consenso | Ya es así: recortar más del 50 % exige dos analistas | **Ninguno.** Lo confirma |

## Sala de Polymarket
El PDF dice que esto funciona en mercados de predicción con diferencias amplias. La sala tiene 3 mesas libres (D-0055), pero su regla 3 dice «ningún LLM elige apuestas». Jev podría opinar y el código decidir, como en el fondo, pero eso **lo decide Gregory** y sería solo en simulación. Prioridad baja: la estrategia de diferencias amplias ya se retiró porque no funcionaba.

## Cuidados si se prueba Jev
- **Revisar fallos conocidos antes de instalar** su librería `typesafe-sdk` (regla de oro). El PDF también manda instalar un complemento de TypeSafe para Claude Code: es una skill nueva y pasa por SkillSpector (D-0094).
- **Solo datos públicos de mercado**: los datos se mandan a una empresa de EE. UU. y no se encontró qué hace con ellos. Nunca saldos ni cuentas.
- **Lo que dice la prensa:** «no puede alucinar» es exagerado (puede dar un valor equivocado con formato correcto, InfoQ); la velocidad real que miden los usuarios es unas 7 veces mayor, no 193 veces.
- **Su propio aviso:** Jev no encuentra la ventaja ni convierte una estrategia perdedora en ganadora. Las comisiones se comen a la mayoría de estos robots.
- **Nada con dinero real**: `TRADING_MODE` sigue en práctica (regla 1 del fondo).

## ¿Sirve a una idea a futuro?
Toca de lado **Modelos de IA propios** (`estudio/ideas/modelos-propios.md`): uno de sus usos es clasificar barato. Jev es la versión alquilada de eso. No cubre ninguna pieza en falta (la idea es entrenar los nuestros). No se anota.

## Recomendación
1. **Sí, ya:** calibración (punto 1) y versión fijada (punto 2). Es código propio, no instala nada y encaja con la prueba de 10 días de la Fase 3.
2. **Más adelante, con el «sí» de Gregory:** Jev en sombra como un analista más, con su revisión de fallos y sin tocar decisiones, igual que Kronos.
3. **No:** el robot del PDF.

Fuentes: el PDF de Gregory; [InfoQ, lanzamiento de Jev](https://www.infoq.com/news/2026/10/typesafe-ai-jev-released/); [Fortune, 8-oct-2026](https://fortune.com/2026/10/08/jev-an-ai-for-making-quick-decisions-has-been-a-viral-hit-in-silicon-valley-but-openai-is-hot-on-its-heels/); [The Rundown](https://www.therundown.ai/news/typesafe-jev-ai-decisions-software).
