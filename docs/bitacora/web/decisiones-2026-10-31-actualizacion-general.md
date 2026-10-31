# Decisiones de ALOIO del 31 de octubre de 2026: actualización general de habilidades (D-0122 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0121 (WEB), a las 08:26 del 2026-10-31). Rama `ampliar-agentes`.

## D-0122 (WEB) · 2026-10-31 · Las habilidades de los repositorios revisados pasan a Gedo Mazo y se reparten entre los agentes
Gregory: «quiero que todas esas nuevas habilidades que hemos sacado de estos repositorios pasen al Gedo Mazo y sean aplicadas a otros agentes que también puedan sacarle provecho, mejorar algo que ya tienen diseñado. Una actualización general».

**1. Dos ideas nuevas de OpenBot para los agentes que informan** (de su catálogo de agentes de ejemplo, `examples/fintech/catalog/`, MIT; solo la idea):
- **Nombrar lo que no se encontró** (agente «research desk»): todo informe termina con «Lo que no pude encontrar», cada dato faltante como pregunta abierta, nunca rellenado con una suposición. Va con la regla de oro (FALTA).
- **No adivinar** (agente revisor de gastos): una cifra ilegible se reporta como ilegible; si una herramienta falla, se dice y se detiene; un límite «de memoria» no cuenta.

Las dos entran en la skill `estudio-y-metodo:reporte-sin-adivinar`, junto con las cuatro categorías de D-0116 (WEB) punto 13.

**2. Sakura** suma la búsqueda en tres pasos (D-0120 (WEB) idea 1), para recordar diagnósticos de clientes que vuelven o de negocios parecidos, y `reporte-sin-adivinar`.

**3. Doce skills nuevas, en borrador para Gedo Mazo** (`gedo-mazo/borradores/web-2026-10-31/`): skills propias de ALOIO escritas a partir de las ideas de OpenBot (D-0116 (WEB), D-0117 (WEB)), OpenMausBot (D-0119 (WEB)), Claude-Mem (D-0120 (WEB)) y Lightpanda (D-0121 (WEB)), sin copiar código. Con el encabezado obligatorio de `CATALOGO.md` (`escaneo: "pendiente"`); `node scripts/revisar-gedo-mazo.js` pasa.

| Skill | Para quién (resumen) |
| --- | --- |
| `estudio-y-metodo:memoria-de-agente` | Todos; la cuida Komugi |
| `estudio-y-metodo:busqueda-en-tres-pasos` | Ego, jefes, Hinata, Sakura, Killua, Gon, Shoko, Kite, Komugi |
| `estudio-y-metodo:reporte-sin-adivinar` | Jefes, Sakura, Neji, Kite, Mei Mei, Ijichi, Beans, Cheadle, Shoko, Maki, Razor |
| `estudio-y-metodo:equipo-desde-archivo` | Ego, Netero, Komugi, Kakashi |
| `estudio-y-metodo:lectura-web-ligera` | Neji, Nobara, Jiraiya, Sakura, ANBU 14, Kite, Ijichi, Beans, Maki |
| `seguridad-y-auditoria:datos-privados` | Todos |
| `seguridad-y-auditoria:sobre-de-contenido-externo` | Todos; revisa ANBU 9 |
| `seguridad-y-auditoria:vigilante-sin-ia` | Tengen, Gojo |
| `seguridad-y-auditoria:puerta-unica-de-acciones` | Ego, Gojo, Tengen, Maki, Kakashi, ANBU 2, ANBU 9 |
| `ego:incidentes-y-escalamientos` | Ego y los ocho jefes; todos levantan la bandera |
| `ego:tareas-programadas-con-limites` | Ego, Kite, Ijichi, Beans, Tengen, Netero, Komugi |
| `construccion:caja-con-terminal` | Maki, Dwun, Razor, Netero, Tengen si hace falta, ANBU 2 |

El detalle por agente, con qué mejora en lo que ya tenía diseñado, está en `gedo-mazo/borradores/web-2026-10-31/asignacion-por-agente.md`.

**Para aplicar en VS Code:**
1. Pasar cada borrador por la aduana de `CATALOGO.md`: SkillSpector en la PC (Netero), lectura de hallazgos, segundo escaneo al 100 %, registro en la tabla. Entrar a Gedo Mazo es nivel 1: Gregory lo aprueba al ver los escaneos.
2. Al entrar, mover cada carpeta a `gedo-mazo/skills/<departamento>/<skill>/`.
3. Agregar las skills a las fichas de `gedo-mazo/agentes/empresa/aprobado-2026-10-30/` según `asignacion-por-agente.md` (desde la nube no se editan, para no chocar con la PC).
4. Especificación de Ego v1, versión 2 (D-0108): ver que incluya `memoria-de-agente`, `busqueda-en-tres-pasos`, `datos-privados`, `sobre-de-contenido-externo` y los límites de Ego de `puerta-unica-de-acciones`.

La ficha de cargo de Sakura (documento en claude.ai: https://claude.ai/artifact/9DtiTyWAUchNCz1Asxkr3L) ya muestra lo que le toca.
