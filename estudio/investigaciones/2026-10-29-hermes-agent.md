# Hermes Agent (Nous Research) · revisión rápida del 2026-10-29

Pedido por Gregory. Solo lectura de fuentes públicas; no se clonó ni se instaló.

**Qué es:** agente de IA de código abierto (licencia MIT, Python) de Nous Research, en `github.com/NousResearch/hermes-agent`. Funciona con más de 200 modelos (también Claude), habla por Telegram, WhatsApp y otras 18 vías, guarda memoria entre sesiones y crea y mejora sus propias skills con la experiencia. Versión vigente según su sitio: 0.18.2 (julio de 2026); saca versiones cada 2 semanas aproximadamente.

**Seguridad (regla de oro):** 16 vulnerabilidades publicadas en 2026 hasta junio (media 6,5 de 10) y más después (por ejemplo, en la memoria hasta la 0.16.0 y una caída del servicio hasta la 0.18.2). En varias, el fabricante no respondió al aviso. Inyección de instrucciones en la memoria y en las skills, salto de permisos en sesiones. Es una pieza grande y que cambia muy rápido.

**Qué se aprovecha para ALOIO (ideas, sin instalar):**
- Ciclo de aprendizaje: convertir lo que funciona en skills reutilizables (encaja con Ego que aprende de Gregory, D-0047, y con Gedo Mazo, D-0053).
- Búsqueda rápida en conversaciones pasadas (encaja con el historial, D-0039 y D-0080).
- «Terminado» solo con evidencia (encaja con «Terminado significa» del método).
- Tablero Kanban con varios agentes y un orquestador (encaja con Ego repartiendo encargos y los jefes de departamento).
- Llaves fuera de archivos de texto (gestor de secretos) y avisos al teléfono cuando termina un trabajo.

**Qué no:** reemplazar a Ego por Hermes. Ego está diseñado como código propio, pequeño y con lo justo (D-0041, D-0046), por la misma razón que se descartó Rowboat (D-0043): menos superficie de ataque y control total. Hermes tiene acceso a la terminal y más de 70 herramientas.

**Pendiente:** decisión de Gregory. Si quiere, revisión a fondo del código (como se hizo con OpenReply) o prueba aislada después de la etapa cero.
