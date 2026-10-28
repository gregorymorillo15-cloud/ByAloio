# Referencia: Agentes IA 3D (revisado el 2026-10-27)

Repositorio público de Ederland Studio: https://github.com/ederland/Agentes_IA_3D (licencia MIT, último cambio 2026-10-14, 66 archivos, unas 8.000 líneas). Gregory lo indicó como referencia del panel visual. Solo se leyó; **no se instaló ni se ejecutó nada**.

## Qué es
Oficina 3D (Three.js) con personas y agentes de IA como muñecos, pipeline de tareas con estado «Espera aprobación», chat con cada agente y de grupo, coordinador por Telegram (solo atiende al dueño), catálogo de roles y editor de video local. La app web guarda en Firebase (Google) y un motor en el PC ejecuta las tareas con Claude Code.

## Lo que sirve para ALOIO
- El concepto completo: oficina, agentes por rol, bandeja de aprobación y coordinador.
- Los agentes arrancan solo con herramientas de lectura y búsqueda (sin consola), no publican ni envían nada, y tratan los documentos como información y no como órdenes. Coincide con D-0018.
- Catálogo de roles en un archivo, separado del código.
- La escena 3D (`app/src/office/`) como ejemplo de cómo mover personajes.

## Lo que hay que corregir o decidir antes de usar algo
1. **Permisos de usuarios (hallazgo por lectura, sin probar):** las reglas de Firebase dejan a cualquier persona con sesión editar su propio documento sin limitar el campo del rol. Eso parecería permitir que alguien se ponga como administrador. En ALOIO, con datos de dinero, hay que cerrarlo.
2. Solo hay dos roles (administrador y empleado). ALOIO necesita permisos **por departamento** (D-0022).
3. Usa Firebase (nube de Google) y solo funciona con el PC encendido. ALOIO usa servidores propios.
4. Dependencias grandes (Claude Code, HyperFrames, modelos de Hugging Face): revisar fallos conocidos con `npm audit` antes de instalar nada (regla de oro).
5. Usa la suscripción de Claude en modo automático: revisar las condiciones de uso antes (no verificado).
6. Estilo: muñecos de bloques, distinto del corte realista que Gregory quiere.

## Decisión pendiente
Usarlo como referencia de diseño y construir lo nuestro (modelo en Blender), o tomarlo como base (la licencia lo permite) corrigiendo lo anterior.

## Skills de sus agentes (revisado el 2026-10-27)
- El repositorio **no trae skills propias para los agentes**. «Skills» es solo un permiso (la herramienta `Skill`) que casi todos los roles tienen: pueden usar las skills que haya instaladas en `motor/.claude/skills/`.
- La única skill incluida es `/instalar`, el asistente que entrevista al dueño y deja todo configurado.
- Recomiendan las Design Skills de typeui.sh (MIT, más de 60 estilos) para el rol de diseño web, y las skills de HyperFrames para animaciones en el editor de video. Ninguna viene dentro del repositorio.
- Lo que define a cada agente es su **misión escrita** en `roles/catalogo.json` y su lista de herramientas: 12 roles (coordinador, copies para redes, LinkedIn y X, estrategia, lanzamientos, textos y SEO, diseño web, edición de video, imágenes, automatizaciones, investigación y uno personalizado).
- Seguridad: una skill es una instrucción que corre con los permisos del agente. Antes de instalar skills de terceros, revisar su origen y su contenido (regla de oro).

## Decisión de Gregory (2026-10-27)
- Este repositorio **no es la referencia principal**: es **una referencia más**. En el momento de la construcción se evalúa qué se aprovecha de cada referencia (este repositorio, el modelo 3D del amigo, los videos, Pixel Fund de Ego).
