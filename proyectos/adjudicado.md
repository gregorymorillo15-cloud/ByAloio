# ADJUDICADO

> **Estado al día:** rama `estado-vivo` del cerebro (`proyectos/<proyecto>/`), escrita sola por el proyecto en cada subida (D-0079). Esta ficha guarda solo lo que no cambia.

- **Qué es:** plataforma para empresas que venden al Estado dominicano: radar de licitaciones con ponderación por rubros, documentos y contratos automáticos, firma dentro de la app, facturación electrónica, plan de pago por empresa.
- **Repositorio:** `gregorymorillo15-cloud/adjudicado` (privado)
- **Etapa cero:** chat del 17 al 19 de septiembre en Claude (investigación de licitaciones, API pública de compras, decisiones). Resultado: la especificación `PROYECTO.md`.
- **Fase del ciclo:** 6 (construcción), con auditoría de seguridad (fase 7) en curso.
- **Planes de implementación:** 58 planes en `docs/superpowers/plans/` y 49 diseños en `docs/superpowers/specs/` (del 2026-09-23 al 2026-10-20), más `PROYECTO.md`. El último plan es «documentos desde la DGCP» (2026-10-20).
- **Último movimiento visto:** 2026-10-21 13:33, «actualizar próximo paso para la sesión 21». Lleva 5 días sin cambios en GitHub.
- **Lo que consta:** Seguridad Fase A en producción el 2026-10-15 (reinicios automáticos, copias cifradas, vigilancia con avisos, fail2ban). Simulaciones con usuarios de prueba (2026-10-08). Detalle en `PROYECTO.md`, sección «Estado del Proyecto».
- **Stack:** NestJS, Prisma, React, Tauri, PostgreSQL, Redis, BullMQ, Caddy.
- **Memoria:** `PROYECTO.md` (§16 histórico de sesiones), `VITACORA_ERRORES.md`, `docs/memoria-claude/`.
- **Siguiente paso:** ver «próximo paso» en `PROYECTO.md`. Resumen: FALTA
- **Bloqueos:** auditoría de seguridad en curso (`auditoria-seguridad/CONTINUAR.md`).
- **Papel en el portafolio:** caso principal (propuesto, pendiente de confirmar).
- **Su agente:** el EGO de la app pasa a llamarse **Ego Adjudicado** (D-0035), también en los textos de la app. Se cambia al regularizar el proyecto.
- **Método ALOIO:** aplicado el 2026-10-28 desde la PC (bitácora, `docs/PLAN.md`, sin GSD). Fase del ciclo: 6 (con partes en 8, producción desde el 2026-10-05). Plan: fases 0, 1 y 4 cerradas; 2 al 96 %, 3.5 al 87 %, 3.6 al 88 %, 3 al 67 %, 4.5 al 50 %; 1.5 (Stripe) y 1.6 (e-CF) sin empezar. **Ojo:** el trabajo del método está en la rama `claude/cool-faraday-2am4l8` y, al 2026-10-29, `main` en GitHub no la tiene (4 cambios por unir), aunque su ESTADO dice que está unida.


## Planes de suscripción (según PROYECTO.md de ADJUDICADO, 2026-10-26; pueden cambiar)
- **Básico, 39 USD/mes:** radar de licitaciones + seguimiento + checklist + documentos con IA + factura electrónica mínima.
- **Pro, 79 USD/mes:** todo lo del Básico + inventario + descuento de stock al facturar + firma digital local.
- **Empresarial, 129 USD/mes:** todo lo del Pro + solicitud de cotizaciones a proveedores + roles avanzados y varias empresas + cierre de ciclo post-adjudicación + inteligencia de precios y de tiempo de cobro.
- Empresa adicional bajo la misma cuenta: 50 % del plan.
- Pendiente: crear los planes en Stripe (lo hace una persona).

## Meta y lanzamiento (2026-10-26)
- Meta: 100 usuarios en el primer trimestre tras el lanzamiento.
- Lanzamiento: sin fecha; depende de que empresas reales la prueben y de terminar los pendientes del plan.
- Siguiente paso que destraba el lanzamiento: conseguir empresas piloto (a definir).
- Los 100 son de pago; al menos 50 % en Empresarial. Ingreso mensual de referencia: 8,400 a 10,400 USD.
- «Usuario» = titular de cuenta que paga. Puede tener varias empresas (adicionales al 50 %) y un equipo invitado gratis; los invitados no cuentan para la meta.
