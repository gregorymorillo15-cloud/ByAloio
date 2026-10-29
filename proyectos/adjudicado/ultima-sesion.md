# Sesión 2026-10-28 14:40

- **Objetivo acordado con Gregory**: traer lo nuevo de GitHub y aplicar completo, en esta misma sesión, el método ALOIO v1 que llegó.
- **Fase del plan**: transversal (método de trabajo). No avanza ninguna fase del producto.
- **Duración aproximada**: 1 h (14:40 a 15:45).

## Hecho
- Rutina de inicio con el protocolo viejo: lectura de `PROYECTO.md` y de `VITACORA_ERRORES.md`, y entrada de la sesión 21 en el §16.
- Traídos de `main` los 2 cambios del 2026-10-27 (kit del método y el aviso de regularización). No había nada en conflicto.
- **GSD fuera:** 72 comandos, 64 agentes, 30 ganchos, sus guiones y su motor. Antes se comprobó que nada dependía de él.
- **Método aplicado:**
  - `docs/PLAN.md`, con 10 fases, su porcentaje y su «Terminado significa»;
  - `docs/bitacora/` completa (estado, decisiones con índice de las 97 anteriores, errores con 5 lecciones activas, historia y este diario);
  - arranque automático (`scripts/session-start.sh` y el gancho en `.claude/settings.json`, sin tocar los permisos);
  - los comandos `/iniciar-sesion` y `/cerrar-sesion`;
  - la sección del método en `CLAUDE.md`.
- En `PROYECTO.md`, los puntos 10 y 11 pasan a los comandos, y el §15.2 y el §16 quedan como archivo. `VITACORA_ERRORES.md` queda como historial.
- **Ego Adjudicado:**
  - el nombre visible cambia en 32 archivos (textos, instrucciones del asistente, pruebas y comentarios);
  - los nombres internos (`reglasEgo`, `EVENTO_ABRIR_EGO`, `AVISO_EGO`) no se tocan;
  - en el celular, el botón redondo dice «Ego» (nombre corto), con su prueba.
- **Conversaciones:**
  - con el permiso de Gregory, las 2 de la PC se copiaron limpias a `aloio-historial/adjudicado/` y se subieron;
  - el limpiador no dejó ninguna IP fuera de las locales, y una segunda revisión no encontró claves sueltas;
  - queda como paso fijo de cada cierre (D-0004), con el limpiador en `scripts/limpiar-conversaciones.py`.
- Las herramientas de video se quedan; se decide más adelante (D-0005). Gregory pidió no desplegar hoy.

## Cambios guardados (commits)
- `Método ALOIO v1 aplicado: bitácora, plan por fases, arranque y comandos de sesión; GSD fuera; Ego Adjudicado`.

## Verificación (resultado real)
- **Pruebas unitarias:**
  - backend: 1.792 pasan y 30 fallan. Las mismas 30 fallan sin los cambios (`git stash`): falta LibreOffice y Ghostscript (E-0001).
  - web: 908 pasan.
  - los otros paquetes: 128 pasan.
- **Pruebas completas** de IA y pliego (las que nombran al asistente): 69 de 71 pasan; las 2 que fallan son E-0001. Antes hubo que encender PostgreSQL y Memurai y preparar la base de pruebas, que estaba vacía.
- Tipos, estilo del código y el control de datos de servidor: sin errores.
- El arranque automático se simuló con `bash scripts/session-start.sh` y carga el estado.
- No se miró en el navegador el botón nuevo de Ego Adjudicado: queda como paso siguiente.
- Al cerrar (15:41): tipos y estilo del código sin errores, control de datos de servidor limpio y pruebas de la web 908 de 908.

## Errores
- E-0001 (abierto).

## Decisiones
- D-0001 a D-0005.

## Lo que aprendimos de cómo trabaja Gregory
- Prefiere terminar todo de una vez antes que partirlo en dos sesiones, aunque el archivo lo permitía.
- «Trae lo nuevo de GitHub» lo usa como la puerta de entrada a las tareas que deja desde la nube.
- Hay días que solo dedica a ordenar el flujo de trabajo y unificar la información con el cerebro: esos días no se despliega nada.

## Pendiente para la próxima sesión
- Desplegar en producción lo que está en GitHub, cuando Gregory lo diga, con la copia de seguridad antes.
- Ver en el navegador el botón de Ego Adjudicado.
