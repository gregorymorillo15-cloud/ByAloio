# Estado del proyecto

_Última actualización: 2026-11-13 10:05 · por: cierre de la sesión 2026-11-13 08:26 (D-0187 a D-0192 de la web pasadas y aplicadas, salvo los ganchos de P11 y las dos instalaciones; ESTADO corto; D-0193), en la PC (Claude)_

_ESTADO corto (D-0192 (WEB)). Lo que deja de estar vigente se **mueve** a `estado-detalle.md` (o a `historia.md` si se cerró una fase); nunca se borra. Antes de guardar: `node scripts/comprobar-estado.js` debe decir «0 perdidas»._

- **Proyecto:** ALOIO HQ: el cerebro de ALOIO STUDIOS y la central (Ego)
- **Repositorio:** `gregorymorillo15-cloud/ByAloio`
- **Tipo:** interno de la empresa
- **Agente del proyecto:** Ego (el central), en construcción (fases 0 y 1 cerradas)
- **Fase del ciclo ALOIO (0 a 8):** etapa 1, construcción (D-0107); la etapa cero de la central se cerró el 2026-10-30
- **Fase del plan (`docs/PLAN.md`):** pieza 0 (Gedo Mazo) en curso; fase 2 de Ego v1 (cálculos): pasos 1 a 6 de 11 hechos (el 6, el 2026-11-05 con Kakashi APROBADO, D-0177); pasos 7 a 9 en su tercera vuelta, fuera de `main` (D-0184 a D-0186)
- **Semáforo:** verde (pasos 1 a 6 de la fase 2 hechos; 7 a 9 en arreglo con la lista de la segunda ronda)
- **Esperando del cliente:** nada
- **Próximo cobro (solo clientes):** no aplica

_Ego lee «Esperando del cliente» y «Próximo cobro» por su nombre exacto: no cambiarlos._

## Próximos pasos (lo próximo, máximo 3, en orden)
1. **Tercera vuelta de los pasos 7, 8 y 9 de Ego** en la rama `trabajo/2026-11-05-1518`, con D-0186 y la lista de `docs/planes/2026-11-05-revision-pasos-7-9.md`: pruebas de ANBU 4 primero, arreglo, vuelta corta de ANBU 5 y ANBU 9 y Kakashi; recién entonces el código entra a `main`. Después, pasos 10 y 11.
2. **Terminar el kit del método v6 y llevarlo a los cuatro proyectos** (D-0189 y D-0192 (WEB)): ya están las plantillas, los comandos y `comprobar-estado.js`; faltan los dos ganchos de P11 (`proteger.js`: frenar si falla una prueba y proteger archivos; contrato en `docs/planes/2026-11-13-ganchos-p11.md`) con las pruebas de ANBU 4 y la revisión de ANBU 9, el README del kit, `KIT-VERSION` v6, `regularizar/v6.md` y el «sí» de Gregory para subirlo.
3. **Instalaciones aprobadas en la web, con su revisión y el «sí» de Gregory:** `claude-code-setup` por SkillSpector y una corrida en el cerebro (D-0188 (WEB)); `logo-design-skill` por la aduana de Gedo Mazo y SkillSpector, con su primera prueba en una marca propia (D-0191 (WEB)).

## En espera
- **Respaldo de reglas personales (D-0181):** segunda ronda de pruebas en la rama `trabajo/2026-11-05-pasos-7-9`; antes, decidir si pasa a la rama del 05-1518 o a una propia (D-0192 (WEB), punto 5). Espera al punto 1.
- **Programa que prepara una PC nueva con un «sí» (D-0181):** falta su plan. Espera al punto 1.
- **Exámenes con Sonnet de ANBU 15, Komugi y ANBU 13 (D-0179)** y repetir a ciegas los de Komugi y los ANBU 1, 5, 9 y 15 (D-0170 (WEB)); antes, arreglar el filtro del examinador (E-0045).
- **Gedo Mazo:** escanear las 104 skills que faltan y los ocho borradores de RD; adaptar por tandas las 86 piezas escaneadas.
- **Skills propias de Blender (D-0187 (WEB)) y oficina en vivo con Three.js y aligerado (D-0190 (WEB)):** después de Ego v1.
- **Negocio:** meta del primer cliente antes del 25-nov-2026; plantillas del diagnóstico pospuestas por Gregory (D-0115). Si el diagnóstico de 50 USD entrega P01, P02 y P04 (D-0189 (WEB), punto 4): sin apuro.
- El resto de los pendientes (historial, RD, seguridad, oficina, araña, pantallas) sigue en `estado-detalle.md`, «Próximos pasos».

## Bloqueos
- Ninguno para la fase 2. Las fases 3, 4 y 6 de Ego necesitan el bot de Telegram, la clave de omniroute y el servidor.

## Decisiones pendientes de Gregory
- **Context Mode y los agentes (E-0050):** apagarlo con `/plugin` para que el modo automático vuelva a lanzar agentes sin preguntar (recomendado), o trabajar en Manual cuando haya agentes.
- Revisar las ocho elecciones de la IA en D-0176 (agentes de Reels Studio).
- Orden después de la fase 2: la IA recomienda retomar las plantillas del diagnóstico (D-0115) antes de la fase 3, por la meta del 25 de noviembre.
- La lista completa, con las de negocio y formalización, sigue en `estado-detalle.md`, «Decisiones pendientes de Gregory».

## Errores abiertos
- E-0050: el modo automático rechaza las llamadas a los agentes por el gancho de Context Mode.
- Clave de Pixabay expuesta en un chat: regenerarla.
- Hostinger: la renovación de servidores y correo era para la primera semana de noviembre (confirmar).

## Ramas abiertas
- `trabajo/2026-11-05-1518`: código de los pasos 7 a 9 de Ego (792 pruebas) · falta la tercera vuelta y Kakashi.
- `trabajo/2026-11-05-pasos-7-9`: pruebas de la segunda ronda del respaldo de reglas y una copia vieja de los pasos 7 a 9 · falta decidir a qué rama pasa el respaldo.
- `trabajo/2026-11-13-0826`: lo de la sesión del 2026-11-13 (D-0187 a D-0193, ESTADO corto, kit v6 en curso) · subida a GitHub sin unir: falta la revisión de Kakashi, que no se pudo lanzar (E-0050). Hasta unirla, `main` tiene el ESTADO largo del 2026-11-05.
- `personajes-oficina`: solo respaldo (D-0154).

El detalle (qué funciona hoy, lo hecho por sesión, todas las pruebas, gasto en IA y dónde está todo) está en `estado-detalle.md`.
