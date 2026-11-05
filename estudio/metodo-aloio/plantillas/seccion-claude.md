## Método ALOIO (v1)

Este proyecto trabaja con el método ALOIO de ALOIO STUDIOS. Si algo de este archivo lo contradice, manda esta sección; si una skill lo contradice, mandan esta sección y el resto de este archivo.

- **Idioma:** todo a Gregory en español llano; él no lee JSON ni inglés.
- **Memoria:** vive en `docs/bitacora/` (`ESTADO.md`, `DECISIONES.md`, `ERRORES.md`, `historia.md`, `sesiones/`). No guardar memoria en otros sitios.
- **Plan:** `docs/PLAN.md`, por fases con «Terminado significa». Una tarea se marca `[x]` solo cuando su prueba pasó.
- **Inicio:** `/iniciar-sesion` (el arranque automático ya carga el estado). No escribir código antes de que Gregory confirme el objetivo.
- **Durante:** cada error resuelto va a `ERRORES.md` en el momento, con su causa; cada decisión, a `DECISIONES.md`.
- **Investigaciones con Gemini Deep Research (D-0182 del cerebro):** cuando una tarea necesite información de afuera que no esté en el cerebro ni en el proyecto (leyes, mercado, sector del cliente, comparar herramientas), proponlo sin esperar a que Gregory lo pida y dale el prompt listo para pegar en Gemini, guardado en `docs/investigaciones/AAAA-MM-DD-prompt-<tema>.md` (contexto de ALOIO, qué investigar, fuentes oficiales primero y cada dato con su fuente). Cuando traiga el resultado, se guarda como `…-gemini.md` y se filtra contra lo decidido en `…-filtro.md` (qué se usa y qué no).
- **Cierre:** `/cerrar-sesion` cuando Gregory lo pida o diga «cerramos». No dar la sesión por cerrada sin completarlo.
- **«Trae lo nuevo de GitHub»:** revisar cambios sin subir (si los hay, preguntar), traer, y si llegó una actualización del método, seguir `docs/metodo-aloio/README.md`.
- **Aprobación:** nada sale en nombre de Gregory sin su aprobación (mensajes, precios, publicaciones, dinero, documentos, cierre de proyectos). Confirmación antes de desplegar, borrar o tocar producción.
- **Seguridad:** revisar fallos conocidos antes de instalar algo y explicarlo en llano; cero claves y cero direcciones de servidores en el repositorio; nunca desactivar una prueba para que pase.
- **Ego:** Ego, el agente central de ALOIO, lee `ESTADO.md`, el plan y los últimos cambios de este repositorio para los resúmenes de Gregory. Mantener `ESTADO.md` al día es parte del trabajo.
