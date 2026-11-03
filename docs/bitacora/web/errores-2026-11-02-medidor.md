# Errores de la web del 2 de noviembre de 2026: el medidor de contexto (E-0041 (WEB))

Para copiar a `docs/bitacora/ERRORES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última E-0040, a las 22:03 del 2026-11-02).

### E-0041 (WEB) · 2026-11-02 · resuelto (falta comprobarlo en la PC)
- **Síntoma**: el medidor de contexto (D-0153 (WEB)) marcó 94 % y 100 % en las sesiones de la PC, y Gregory sentía que subía «muy rápido».
- **Contexto**: sesiones en el panel de Claude Code dentro de VS Code.
- **Causa raíz**: dos fallos del cálculo de respaldo de `scripts/contexto.js`, más una suposición que no se comprobó:
  1. El panel de VS Code **no ejecuta la barra de estado** (`statusLine` solo funciona en la terminal de Claude Code; hay pedidos abiertos a Anthropic para que el panel la tenga). Sin barra, el aviso nunca recibe el porcentaje que calcula Claude Code y usa el cálculo de respaldo.
  2. Ese respaldo suponía una ventana de 200 mil tokens. Si el modelo de Gregory tiene la ventana grande, de 1 millón, el porcentaje salía hasta cinco veces más alto. Que marcara 100 % sin que Claude Code resumiera la sesión indica que pasó de 200 mil, cosa imposible en una ventana de 200 mil.
  3. El respaldo sumaba también los tokens de salida; Claude Code no los cuenta.
- **Arreglo**: el respaldo cuenta como Claude Code (sin salida) y busca el tamaño de la ventana en este orden: lo que da Claude Code, la variable `ALOIO_VENTANA_CONTEXTO`, un modelo con «[1m]» y lo aprendido (un modelo que alguna vez pasó de 200 mil tokens queda guardado con la ventana de 1 millón). Tres pruebas nuevas: 10 de 10 en `scripts/contexto.test.js` (29 de 29 con las de Gedo Mazo). Copiado también al kit del método.
- **Falta**: confirmar en la PC el tamaño real de la ventana con `/context` (dice «de 200k» o «de 1M»). Si es 1 millón, fijar `ALOIO_VENTANA_CONTEXTO=1000000` para que acierte desde el primer mensaje, sin esperar a aprenderlo.
- **Lección**: antes de entregar una pieza que depende de una función de Claude Code, comprobar en qué superficies funciona (terminal, panel de VS Code, web) y probar el camino de respaldo con datos reales, no solo con los de la prueba.
