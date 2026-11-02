# Decisiones de ALOIO del 31 de octubre de 2026: dos ideas de DeepTutor para Ego (D-0126 (WEB))

Tomada en claude.ai (WEB). Para copiar a `docs/bitacora/DECISIONES.md` según `docs/bitacora/web/LEEME.md`. Número elegido después de revisar el repositorio (última de VS Code D-0115, última de la web D-0125 (WEB), a las 10:37 del 2026-10-31). Rama `ampliar-agentes`.

## D-0126 (WEB) · 2026-10-31 · Costo estimado antes de aprobar y memoria en tres capas para Ego
Gregory: «bien, aprobado». DeepTutor (`HKUDS/DeepTutor`, Apache 2.0, v1.7.0) queda en reserva como pieza de ALOIO Academy, sin uso por ahora (`gedo-mazo/borradores/web-2026-10-31/reserva-web.md`; ficha `estudio/ideas/aloio-academy.md`). De él se toman dos ideas para Ego. **No se instala nada:** Construcción las escribe en Python, desde cero y sin copiar código (aunque Apache 2.0 lo permitiría con su aviso), dentro de Ego y sin bibliotecas nuevas, como pide la fase 0 (D-0113).

1. **Costo estimado antes de aprobar.** Antes de un encargo que use IA, Ego calcula cuánto costará con el tamaño del trabajo y el precio del modelo de su configuración (nunca de memoria). Si pasa de un monto, pregunta antes: «este encargo costará unos X dólares, ¿lo apruebas?».
   - **Monto que dispara la pregunta:** FALTA; lo fija Gregory, y cambiarlo es nivel 1.
   - Se suma a `ego:cost-aware-llm-pipeline`, que hoy cuenta lo gastado y se detiene en el tope de 50 USD (D-0042). Ahora también avisa **antes** de gastar.
   - **Entra en la fase 4 de Ego v1 (la IA).**
2. **Memoria en tres capas, enlazada a su evidencia.** La memoria de Ego (SQLite, fase 0) se ordena en tres niveles:
   - **lo que pasó:** el registro de conversaciones y hechos;
   - **el resumen:** lo que se sabe de cada tema;
   - **la conclusión:** lo que Ego cree de Gregory o del negocio.

   Cada conclusión apunta a los hechos que la respaldan. Gregory puede ver de qué conversación salió algo que Ego «sabe», corregirlo o borrarlo. Se suma a `estudio-y-metodo:memoria-de-agente` (D-0122 (WEB)) y encaja con la araña del cerebro (D-0067).
   - **Entra en la fase 5b de Ego v1 (aprender de Gregory, D-0047).**

**Para aplicar en VS Code:**
- `docs/especificacion/ego-v1.md` y `docs/PLAN.md`: el punto 1 en la fase 4 y el punto 2 en la fase 5b.
- `gedo-mazo/skills/ego/cost-aware-llm-pipeline/SKILL.md`: agregar el paso «estimar antes de gastar» (cambiar una skill que ya entró la vuelve a pasar por la aduana).
- `gedo-mazo/borradores/web-2026-10-31/estudio-y-metodo/memoria-de-agente/SKILL.md`: agregar las tres capas y los enlaces a la evidencia antes de escanearla.
- Pedirle a Gregory el monto que dispara la pregunta del punto 1.
