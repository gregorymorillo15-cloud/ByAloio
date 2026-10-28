# Estado del proyecto

_Última actualización: 2026-10-27 23:15 · por: sesión de etapa cero en la nube (Claude)_

- **Proyecto:** ALOIO HQ: el cerebro de ALOIO STUDIOS y la central (Ego)
- **Repositorio:** `gregorymorillo15-cloud/ByAloio`
- **Tipo:** interno de la empresa
- **Agente del proyecto:** Ego (el central), por construir
- **Fase del ciclo ALOIO (0 a 8):** etapa cero de la central completa (D-0048). Ego v1 ya tiene especificación y plan; **no se construye hasta definir todos los agentes y el organigrama**
- **Fase del plan (`docs/PLAN.md`):** en espera hasta cerrar la etapa cero completa
- **Semáforo:** verde (avance hoy: especificación de Ego aprobada; etapa cero de la central en curso)

## Qué funciona hoy
- Cerebro con reglas, metas, decisiones D-0001 a D-0047, método ALOIO v1 y su kit.
- Kit e instrucciones de regularización subidos a los cuatro proyectos.
- Este repositorio ya trabaja con el método ALOIO v1 (arranque automático y comandos).
- Ego: especificación aprobada (`docs/especificacion/ego-v1.md`), plan por fases (`docs/PLAN.md`) y reglas del código (`central/CLAUDE.md`).

## Qué se hizo desde la última revisión
- Sesión del 2026-10-27 (noche): ver `docs/bitacora/sesiones/2026-10-27-noche.md`.

## Próximos pasos
1. **Gregory, en su PC (urgente):** agregar `"cleanupPeriodDays": 3650` en `.claude/settings.json` de su usuario (D-0039).
2. **Próxima sesión (etapa cero, en la nube):** organigrama completo y todos los agentes con sus funciones y especialidades, agentes jefe y sus nombres, lista de lo delicado (D-0048). Partir de `estudio/agentes-por-departamento.md` y `estudio/organigrama-y-panel.md`.
2b. Después: ajustar `docs/PLAN.md` por entregas y recién entonces construir en VS Code.
2c. Pendiente urgente de negocio: meta del primer cliente antes del 25-nov-2026 (diagnóstico, propuesta, contrato, prospectos, mensajes). Gregory decide cuándo se trabaja.
3. Regularizar los cuatro proyectos desde la PC, en este orden: J-ROD, Reels Studio, ADJUDICADO, Pixel Fund («trae lo nuevo de GitHub y aplica el método ALOIO»).
4. Crear el repositorio privado `aloio-historial` (D-0039).
5. Esperar las demás partes de la investigación de Gemini y filtrarlas.
6. Gregory mostrará su repositorio con el ecosistema de trabajo en Claude: revisarlo para el kit v2 del método.

## Bloqueos
- Ninguno para empezar la fase 0. Las fases 1, 3, 4 y 6 de Ego necesitan algo de Gregory (llave de GitHub, bot de Telegram, clave de omniroute, servidor); está anotado en cada fase.

## Decisiones pendientes de Gregory
- Nombre de los agentes jefe de departamento.
- Si Jan aporta capital o trabajo a la SRL.
- Lista de lo delicado que siempre sube a Gregory.
- Siguen de antes: identidad visual (la piensa con calma), permiso de Best Vacations para mostrarlo, montos de mantenimiento y paquetes.

## Riesgos y errores abiertos
- Clave de Pixabay expuesta en un chat: regenerarla.
- Fechas de facturación electrónica y de la Ley 30-26 sin confirmar (`estudio/formalizacion.md`).
- Consultas al abogado: estatutos de la SRL y límites laborales del panel.

## Pruebas
- Aún no hay código. Se comprobó que el arranque automático carga este estado.

## Gasto en IA del mes
- FALTA (Ego medirá el suyo; tope 50 USD/mes, D-0042)

## Dónde está todo
- Plan: `docs/PLAN.md` · Especificación: `docs/especificacion/ego-v1.md` · Historia: `docs/bitacora/historia.md`
- Diseño de Ego: `estudio/ego.md` · Método: `estudio/metodologia.md` · Kit: `estudio/metodo-aloio/`
