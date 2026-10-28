# Estado del proyecto

_Última actualización: 2026-10-28 12:40 · por: sesión de personajes en la PC (Claude)_

- **Proyecto:** ALOIO HQ: el cerebro de ALOIO STUDIOS y la central (Ego)
- **Repositorio:** `gregorymorillo15-cloud/ByAloio`
- **Tipo:** interno de la empresa
- **Agente del proyecto:** Ego (el central), por construir
- **Fase del ciclo ALOIO (0 a 8):** etapa cero de la central completa (D-0048). Ego v1 ya tiene especificación y plan; **no se construye hasta definir todos los agentes y el organigrama**
- **Fase del plan (`docs/PLAN.md`):** en espera hasta cerrar la etapa cero completa
- **Semáforo:** verde (avance hoy: organigrama v2, jefes con nombre, lista de lo delicado, fichas de dos departamentos, personajes de los seis jefes y el cerebro con la araña aprobados)

## Qué funciona hoy
- Cerebro con reglas, metas, decisiones D-0001 a D-0061, método ALOIO v1 y su kit.
- **El cerebro con la araña:** página animada aprobada (D-0061) en `central/oficina/cerebro/`; se abre con doble clic y se pone al día con `node central/oficina/cerebro/construir.js`.
- **Personajes de la oficina:** los seis jefes (Kakashi, Jiraiya, Shikamaru, Nanami, Kurapika y Netero) aprobados por Gregory, con modelo de Blender, fotos y programa cada uno, en `central/oficina/personajes/` (D-0059, D-0060). Falta Ego.
- Organigrama v2 (D-0055), jefes con nombre (D-0056), lista de lo delicado (D-0057) y fichas en `estudio/fichas/` (D-0058).
- Base de la biblioteca Gedo Mazo definida a partir de ECC (D-0049, D-0053); la carpeta `gedo-mazo/` está por crear.
- `aloio-historial` creado; Pixel Fund ya sube ahí sus conversaciones.
- Kit e instrucciones de regularización subidos a los cuatro proyectos.
- Este repositorio ya trabaja con el método ALOIO v1 (arranque automático y comandos).
- Ego: especificación aprobada (`docs/especificacion/ego-v1.md`), plan por fases (`docs/PLAN.md`) y reglas del código (`central/CLAUDE.md`).

## Qué se hizo desde la última revisión
- Sesión del 2026-10-28: ver `docs/bitacora/sesiones/2026-10-28-0859.md`.
- Sesión del 2026-10-28 (personajes, en la PC): ver `docs/bitacora/sesiones/2026-10-28-1130.md`.

## Próximos pasos
1. Hecho (2026-10-28): Gregory configuró en su PC que Claude Code guarde las conversaciones 10 años (`cleanupPeriodDays`, D-0039).
2. **Próxima sesión (etapa cero, en la nube):** revisar las fichas de Finanzas y Legal; escribir las de Estudio y método y Construcción; especialidades propias de Ego; guion de Recepción.
3. Después: ajustar la especificación de Ego v1 y `docs/PLAN.md` (camino 1 de D-0054 y defensa de D-0051), armar el plan por entregas y recién entonces construir en VS Code.
4. Pendiente urgente de negocio: meta del primer cliente antes del 25-nov-2026. Las plantillas de diagnóstico y propuesta son lo que más urge (fichas de Clientes y entrega). Gregory decide cuándo se trabaja.
5. Regularizar los proyectos desde la PC: Pixel Fund ya aplica el método v1; faltan J-ROD, Reels Studio y ADJUDICADO («trae lo nuevo de GitHub y aplica el método ALOIO»). Cada uno sube sus conversaciones a `aloio-historial`.
6. Esperar las demás partes de la investigación de Gemini y filtrarlas.
7. Personajes (cuando Gregory lo decida): Ego con diseño propio; las cinco poses de oficina de cada jefe; después, los agentes de cada equipo. Primero unir la rama `personajes-oficina` a la versión principal (trae también el cerebro con la araña).
8. El cerebro con la araña: Gregory elige entre la araña del reel y la de alambre 3D (las dos están guardadas); que se actualice solo cuando exista Ego.

## Bloqueos
- Ninguno para empezar la fase 0. Las fases 1, 3, 4 y 6 de Ego necesitan algo de Gregory (llave de GitHub, bot de Telegram, clave de omniroute, servidor); está anotado en cada fase.

## Decisiones pendientes de Gregory
- Nombres de los agentes de cada equipo (mismo anime que su jefe).
- Cómo se verá Ego (sin anime, diseño propio).
- Con qué araña se queda el cerebro: la del reel o la de alambre 3D.
- Contador y abogado de confianza; dónde se lleva la contabilidad.
- Si Jan aporta capital o trabajo a la SRL.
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
- Diseño de Ego: `estudio/ego.md` · Organigrama: `estudio/organigrama-empresa.md` · Fichas: `estudio/fichas/` · ECC: `estudio/investigaciones/2026-10-28-ecc.md`
- Método: `estudio/metodologia.md` · Kit: `estudio/metodo-aloio/`
- Personajes de la oficina: `central/oficina/personajes/LEEME.md` · Cerebro con la araña: `central/oficina/cerebro/LEEME.md`
