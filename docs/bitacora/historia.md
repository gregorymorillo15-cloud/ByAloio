# Historia de ALOIO

Cómo se construyó ALOIO, incluido lo que se intentó y no funcionó. Sirve para revisar el camino y para la metodología y el portafolio (D-0039). Se completa al cerrar cada fase.

## Los inicios (abril de 2026): Ego local con Rowboat y Ollama
- **Qué se intentó:** un entorno de IA en la PC de Gregory llamado «ALOIO Intelligence & Automation»: la plataforma de agentes **Rowboat** en contenedores Docker (sobre Windows con WSL2) y el modelo **Qwen 2.5 Coder 14B** corriendo localmente con **Ollama**, para no pagar IA por uso. Se creó un «Meta-Agente ALOIO» como director de operaciones y arquitecto de sistemas. (Ya entonces Gregory firmaba como Gregory «Ego» Morillo.)
- **Qué pasó:** los contenedores levantaron, pero Rowboat nunca logró recibir respuestas de Ollama («Something went wrong»). Se probaron cambios de configuración de red, variables de entorno y una dirección fija, sin éxito. El informe de cierre de sesión del 12 de abril de 2026 dejó el problema abierto (fuente: «Estado del Proyecto ALOIO: Reporte de Diagnóstico V1», en el Proyecto ALOIO de claude.ai).
- **Qué se aprendió:** depender de la potencia de la PC y de una plataforma de terceros difícil de configurar frenaba todo. El trabajo real avanzó por otro camino: primero Gemini en un chat (copiando y pegando código), después Claude con la etapa cero en la nube y Claude Code en VS Code.
- **Cómo terminó:** el 2026-10-26 Gregory decidió que la IA va por API y no con modelos locales; el 2026-10-27, que Rowboat queda fuera (D-0043) y que Ego se construye con código propio en Python dentro de este repositorio (D-0041).

## Otras herramientas que se probaron y se dejaron
- **n8n** (y la idea de automatizar con Make o Zapier): descartado el 2026-10-27; ALOIO construye sus automatizaciones con código propio (D-0029).
- **GSD (Get Shit Done):** instalado en ADJUDICADO el 2026-09-22 y en Pixel Fund en octubre, nunca usado de verdad; se quita (D-0045).

## Proyectos, en orden de inicio
| Desde | Proyecto | Nota |
| --- | --- | --- |
| 2026-04-18 | J-ROD | Primer proyecto en GitHub; estadísticas de baloncesto en vivo |
| 2026-09-17 | ADJUDICADO | Etapa cero del 17 al 19 de septiembre; código desde el 2026-09-23 |
| 2026-10-21 | Pixel Fund | Nace con el método que luego se volvió el método ALOIO |
| 2026-10-24 | Reels Studio | Cliente Best Vacations Tours (antes: filtro de leads, ~150 USD) |
| 2026-10-26 | Cerebro ByAloio | La central: cerebro, método y, desde el 2026-10-27, Ego |

## El cerebro y la central (octubre de 2026)
- **2026-10-26:** nace el repositorio ByAloio con la guía ARAÑA; entrevista y primeras decisiones (D-0001 a D-0021).
- **2026-10-27:** visión de empresa operada por agentes con oficina visual; diseño de Ego; método ALOIO v1 y su kit, subido a los cuatro proyectos; Ego se construirá aquí, en `central/` (D-0022 a D-0045).
- **2026-10-28:** organigrama v2 y jefes con apodos de anime (D-0055, D-0056). Primeros personajes de la oficina: los seis jefes, hechos en Blender sobre un kit comprado en Envato, con rostro inspirado en el anime y ropa de calle; Kakashi fue el piloto y Kurapika necesitó ocho versiones hasta reconocerse (D-0059, D-0060). El mismo día, la araña que inspiró el cerebro (un reel de Instagram) se volvió una página animada: los documentos reales forman un cerebro de puntos y la araña lo recorre (D-0061).
- **2026-10-29:** organigrama v3 con Seguridad y Desmonte (ocho departamentos, 41 agentes con nombre), plan maestro, cerebro conectado en vivo con los proyectos (D-0079), lo aprovechable de Hermes (D-0081), índice del cerebro (D-0083) y Gedo Mazo con SkillSpector como aduana (D-0094). Gregory aprobó todas las fichas.
- **2026-10-30, se cierra la etapa cero de la central (D-0107):** se revisaron las 680 skills de Gedo Mazo para Ego, los jefes y todos los agentes (al principio se le asignaron a Ego sin revisar todas las fuentes; Gregory lo cuestionó y quedó como E-0009). Gregory aprobó voz, Instagram y el espectro completo (D-0103 a D-0105), nombró las tres direcciones (D-0106) y pidió que Ego «represente a los socios» para incluir a Yan. Se hicieron los diagramas de «ALOIO terminado» (con nombres y por cargos) y un PDF formal de 20 páginas para presentarle la empresa al socio. Con eso la empresa quedó diseñada completa y empezó la etapa 1: construirla.
- **2026-10-30, fase 0 de Ego (D-0113):** primera vez que se programa Ego. Antes de instalar nada se revisaron en las listas públicas de fallos las tres herramientas de construcción y sus diez piezas, y se fijó la regla de no usar nada publicado hace menos de dos semanas. Ego quedó sin bibliotecas de terceros para funcionar: su configuración, su memoria con búsqueda por palabras y la forma de recibir sus llaves salen de lo que trae Python. Gregory rechazó correr las revisiones en GitHub por sus riesgos (D-0112): corren en cada sesión, en la PC. Un revisor nuevo revisó todo el código; sus 13 hallazgos, casi todos mensajes técnicos en inglés donde Gregory debía leer español, se corrigieron con su prueba. Ese día la PC y la nube trabajaron en paralelo y chocaron en el número de una decisión (E-0014). Gregory aprobó la personalidad de Ego (D-0114) y pospuso las plantillas de venta para seguir construyendo (D-0115).
- **2026-10-30 al 2026-11-02, fase 1 de Ego (D-0119, D-0155):** Ego aprende a leer. El código se escribió el 30 de octubre con 320 pruebas y revisión de cada tarea: lee por GitHub, solo mirando, el cerebro, `estado-vivo` y los cuatro proyectos, busca por palabras y detecta frases que parecen órdenes escondidas sin obedecerlas. El 2 de noviembre Gregory creó la llave de GitHub de Ego (solo lectura, sin vencimiento, por comodidad) y se hizo la lectura real: 316 documentos del cerebro, 29 avisos que resultaron falsas alarmas (documentos que hablan del propio detector) y la búsqueda de «Hinata» con el documento correcto. Tropiezo: la orden para poner la llave estaba escrita para Git Bash y la terminal de Gregory es PowerShell (E-0024); desde entonces las órdenes para su PC van en PowerShell.
