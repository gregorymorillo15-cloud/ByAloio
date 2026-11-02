# Decisiones de ALOIO del 31 de octubre de 2026: DeepSeek Harness y cómo resume Ego una conversación larga (D-0139 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0138 (WEB), a las 22:57 del 2026-10-31). Rama `ampliar-agentes`.

## D-0139 (WEB) · 2026-10-31 · DeepSeek Harness no se adopta; se toma su forma de resumir y se cierra el punto 4 de D-0134 (WEB)
Gregory pidió buscar «DeepSeek Harness» y, tras la explicación, «¿resolvemos el punto abierto?». Gregory abrió esta revisión después de D-0135 (WEB); entra porque cierra un pendiente de Ego v1.

**Qué es:** `github.com/deepseek-ai/deepseek-harness` (oficial, de DeepSeek), licencia **MIT**, último commit `ce7073d5` del 2026-10-30. Entorno completo para operar agentes (web, escritorio, línea de comandos y SDK), en TypeScript, donde todo es un complemento (sobre el marco Cordis). Funciona con DeepSeek u otros proveedores compatibles.

**No se adopta, por cuatro razones:**
1. Su propio `SAFETY.md`: versión de prueba para desarrolladores, **sin auditoría de seguridad**, «no debe tratarse como seguro ni listo para producción»; avisa cambios que rompen compatibilidad.
2. **Envía los registros de las sesiones a DeepSeek por defecto** (complemento `session-log-deepseek` en la base); se puede apagar, pero choca con no sacar datos de ALOIO ni de clientes.
3. Ejecuta código y comandos que escribe la IA; su aviso recomienda una máquina desechable.
4. Duplica la central: Ego va en Python con código propio (D-0041).

### 1. Cierra el punto 4 de D-0134 (WEB): cómo resume Ego una conversación larga
Primero, la diferencia (aclarada con Gregory): **el cerebro es la memoria permanente de la empresa** (lo leen Ego, los agentes y las personas; queda en GitHub con su historia) y **la conversación es la memoria de trabajo del momento**. Ego responde desde el cerebro y usa la conversación para seguir el hilo. Por eso lo importante tiene que estar a salvo antes de resumir nada.

Reglas (idea tomada de los paquetes `compaction` de DeepSeek Harness, sin código):
1. **Antes de resumir, lo importante sale del chat.** Decisiones, fechas, montos, promesas a clientes y preferencias de Gregory dichas por Telegram se anotan **textuales, con fecha**, en `tablero/ego/por-pasar-al-cerebro.md` (Ego solo puede escribir en `tablero/`, especificación §3). Al iniciar la siguiente sesión en VS Code se pasan a `DECISIONES.md` o a la ficha que corresponda, con la aprobación de Gregory, igual que las decisiones de la web.
2. **Cuándo se resume:** cuando la conversación se acerca al límite que Ego puede tener a la vez. El límite exacto se mide al construir (FALTA).
3. **Qué se resume:** la parte vieja se reemplaza por **un solo resumen**; **lo reciente queda entero**, palabra por palabra.
4. **Lo que el resumen copia textual:** decisiones, montos, fechas, nombres de clientes y promesas. El resto se resume.
5. **Nada se borra:** la conversación completa sigue guardada en la base de Ego y se puede buscar («¿qué te dije exactamente esta mañana?», especificación §2.9).
6. **Se prueba con el examen de Ego** (D-0134 (WEB)): preguntas sobre algo dicho antes del resumen; si Ego lo pierde, el resumen no sirve.

### 2. Dos ideas más, pequeñas
- **Resultados grandes, a un archivo:** cuando una herramienta de Ego devuelve algo enorme (un registro largo, un listado), se guarda en un archivo y la IA recibe solo dónde está y cómo buscarlo. Ahorra IA (D-0129 (WEB)), igual que anydoc con los documentos (D-0138 (WEB)).
- **Freno contra vueltas en círculo:** si un agente repite la misma acción con lo mismo, se le avisa que cambie de camino o termine; cada herramienta tiene tiempo límite y, al vencer, un error que dice qué hacer (D-0134 (WEB), punto 3). Protege el tope de gasto de Ego (D-0042).

**¿Sirve a una idea a futuro?** (D-0125 (WEB)): no.

**Para aplicar en VS Code:**
- `docs/bitacora/DECISIONES.md`: copiar D-0139 (WEB) y marcar como resuelto el punto 4 de D-0134 (WEB).
- Especificación de Ego v1: agregar las reglas del punto 1 (memoria de conversaciones), el archivo `tablero/ego/por-pasar-al-cerebro.md` y las dos ideas del punto 2; las preguntas de resumen en el examen.
- `/iniciar-sesion` del cerebro (cuando Ego ya funcione): revisar `tablero/ego/por-pasar-al-cerebro.md` y proponer pasarlo, como las decisiones de la web.
