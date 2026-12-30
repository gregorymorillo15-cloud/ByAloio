# Decisiones de ALOIO del 30 de diciembre de 2026: Soup como proyecto personal después de CS50 AI (D-0196 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (rama `main`, commit `db3dd41`; última de la PC D-0195; última de la web D-0192 (WEB)).

## D-0196 (WEB) · 2026-12-30 · Intención de Gregory: usar Soup para crear y entrenar un modelo propio, como proyecto personal, al terminar CS50 AI
Gregory volvió a ver Soup (un video de redes que lo presenta como «Entrena tu propia IA en un portátil de 4 GB»), pidió revisarlo por fuera y por dentro, y después: «Agrega a mi repositorio de ALOIO al cerebro mis intenciones de en el futuro usar este repositorio luego de terminas el curso de Harvard para crear y entrenar un modelo propio como proyecto personal».

**La intención (palabras de Gregory):** en el futuro, **después de terminar el curso de Harvard** (CS50's Introduction to Artificial Intelligence with Python), usar Soup **para crear y entrenar un modelo propio, como proyecto personal**. No tiene fecha ni plan todavía; es una intención, no un proyecto.

**Lo que se vio hoy de Soup** (solo lectura, nada instalado ni ejecutado):
- `MakazhanAlpamys/Soup` (`soup-cli` 0.78.0), Apache 2.0, Python 3.11 a 3.13. El propio `pyproject.toml` lo marca como **«Development Status :: 3 - Alpha»**.
- Proyecto muy grande y muy activo: unos 750 archivos de Python (unas 320 mil líneas) y más del doble en pruebas, que corren en Linux, Windows y Mac; un mantenedor principal con unos 30 colaboradores.
- **Entrenar 8B en una tarjeta de 4 GB** (`stream_layers: true`) sigue en **BETA**: el modelo base queda en la memoria RAM y la tarjeta gráfica recibe una capa a la vez, con dos espacios que se turnan; si no cabe en RAM, lee del disco (más lento). Solo acepta familias de modelos probadas (Llama, Qwen, Mistral, Gemma, Phi, DeepSeek V3, OLMoE) y un solo proceso. Tuvo un error que entrenaba mal sin avisar, ya corregido en la 0.73. Un estudio aparte (arXiv 2612.03585, otros autores) encontró calidad casi igual y hasta unas 5 veces más tiempo con lote de 1.
- Seguridad, vista en el código: no ejecuta código de los modelos descargados por defecto, abre los archivos de pesos de forma segura y el envío de datos de uso viene apagado.
- Para empezar sin equipo: trae un cuaderno para Google Colab gratis (`notebooks/proof-4gb.ipynb`).

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): sí, a `estudio/ideas/modelos-propios.md`. Este proyecto personal sería el primer caso real de esa idea (pieza 6, «un caso propio que mostrar»), aunque Gregory lo plantea como suyo, no de ALOIO. También puede servir de material para sus clases de IA.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0196 (WEB).
- `estudio/ideas/modelos-propios.md`: ya tiene la sección «Proyecto personal de Gregory» y la fila de la revisión del 2026-12-30 (hechas en esta sesión web).
- Nada que cambiar en `docs/PLAN.md` ni en la especificación de Ego.
