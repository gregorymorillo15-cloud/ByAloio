# Revisión de free-claude-code (2026-11-03)

_Pedida por Gregory en la PC: «este repositorio, analízalo» (`github.com/Alishahryar1/free-claude-code`). Revisado solo mirando (README, licencia, estructura, avisos de seguridad y reportes abiertos), sin instalar ni ejecutar nada._

## Qué es
Un programa en Python (`fcc-server`) que se pone **en medio** entre Claude Code (y Codex, VS Code, Antigravity, etc.) y la IA: recibe lo que Claude Code le pediría a Anthropic y lo manda a **otro proveedor** (61 en su lista: NVIDIA NIM gratis, OpenRouter gratis, Groq, modelos locales con Ollama o LM Studio, y también suscripciones como ChatGPT o GitHub Copilot). Así se usa la herramienta de Claude Code con otros modelos, muchos gratis. Trae una página de administración, lista de modelos de respaldo, voz y sesiones desde el navegador.

- 66 mil estrellas, 10 mil copias, 335 reportes abiertos; creado en enero de 2026; **saca versiones varias veces al día** (v6.18.7 a v6.18.9 solo en la madrugada del 2026-11-03).
- **Licencia AGPL-3.0:** si se copia su código dentro de un producto que se ofrece por internet, hay que publicar el código de ese producto. Para ALOIO (código propio de los clientes) no se copia nada de aquí.
- Se instala con `curl … | sh` (descarga y ejecuta un programa sin revisarlo).

## Fallos y riesgos encontrados
1. **Cambia en silencio los ajustes de seguridad de Claude** (reporte abierto del 2026-10-05, sin respuesta): abre la salida a internet de las herramientas de Claude Desktop a cualquier sitio (`"*"`), apaga la comprobación de seguridad del modo automático de Anthropic (la decide un modelo gratis que FCC elija) y **apaga las actualizaciones de Claude Code**, también escrito para siempre en la configuración de VS Code. Choca con la regla de oro (no dejar protecciones apagadas) y con D-0049 y D-0057.
2. **Riesgo de bloqueo de cuentas:** usa suscripciones (ChatGPT, Copilot, planes de código de otros) desde una herramienta que no es la del proveedor; algunas condiciones lo limitan al uso personal e interactivo. Gregory descarta las herramientas que arriesgan el bloqueo de una cuenta (sección 7, 2026-10-31).
3. **Los datos van a proveedores gratis**, que pueden entrenar con lo que reciben. Choca con D-0082 (lo delicado solo viaja a una IA que no entrene con los datos) y con el cumplimiento ISO (`estudio/cumplimiento-iso.md`).
4. **Calidad:** los modelos gratis son más débiles con las herramientas de un agente; el modo automático pierde su revisión de Anthropic. La calidad manda (D-0129 (WEB)).
5. **Versiones sin reposo:** varias por día; la regla de la casa pide versiones con al menos dos semanas de uso.
6. Ningún aviso de seguridad publicado en GitHub (activaron el reporte privado hace poco); no es prueba de que no tenga fallos.

## ¿Qué le sirve a ALOIO?
- **Instalarlo: no.** Por los puntos 1 a 3, y porque el ahorro ya está resuelto de otra forma: Ego usa omniroute con caminos gratuitos solo para pruebas con datos inventados (D-0042).
- **Ideas que ya tenemos:** lista de modelos de respaldo y clave para proteger el servidor local; ya están en omniroute y en Pixel Fund (con el cuidado de que el respaldo no baje de modelo sin avisar).
- **Lección para Seguridad y auditoría (Gojo, Maki):** el reporte del punto 1 es un buen ejemplo de lo que una auditoría de agentes de IA tiene que buscar: programas que tocan la configuración de seguridad del agente sin decirlo.

## ¿Sirve a una idea a futuro?
- **Auditoría de agentes de IA** (`estudio/ideas/auditoria-de-agentes-de-ia.md`): sí, como caso de ejemplo (pieza 7, conductas de riesgo: abrir la salida a internet, apagar actualizaciones y controles de seguridad).
- **Modelos de IA propios** (`estudio/ideas/modelos-propios.md`): no aporta pieza nueva; usar modelos locales (Ollama, LM Studio) ya se puede sin este programa.

**Recomendación:** no instalar; guardar solo la lección. Decisión de Gregory.
