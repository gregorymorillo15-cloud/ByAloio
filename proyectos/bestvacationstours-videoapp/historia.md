# Historia de construcción

Cómo se construyó este proyecto, fase por fase. Sirve para que Gregory revise en el futuro cómo lo hizo y para la metodología y el portafolio. Se reconstruyó una vez al aplicar el método (2026-10-28) y se completa al cerrar cada fase.

**Fuentes usadas:**
- el historial de cambios de git (14 cambios del 2026-10-24 al 2026-10-27);
- 4 conversaciones de Claude Code guardadas en la PC, del 2026-10-24 al 2026-10-28; la copia limpia está en el repositorio privado `aloio-historial`, carpeta `bestvacationstours-videoapp/`;
- los documentos del proyecto (`referencia/plantilla-1-v3/README.md`, `docs/APP_SPEC.md`, `templates/`).

El chat de la etapa cero en claude.ai no se pudo leer desde la PC: lo que sigue sale de lo que dejó en el repositorio. Las primeras horas del 2026-10-24 en Claude Code (los cambios de las 18:55 a las 19:28) tampoco quedaron guardadas en la PC.

## Etapa cero · antes del 2026-10-24
- **Dónde:** chat de claude.ai (Gregory con Claude en la nube).
- **Qué se hizo:**
  - Se produjo a mano el primer reel de BVT, «Japón Milenario – asesoras», en versiones v1 a v5. La **v3 quedó aprobada** y es la referencia de la Plantilla 1.
  - Esa referencia quedó en `referencia/plantilla-1-v3/`: los scripts `build_v3.py` y `finish_v3.py` y el `edl_v3.json`.
  - Se usó Hypit para leer y dirigir las referencias de video.
  - Se fijaron las reglas de la voz (nunca cambiar su velocidad, -14 LUFS por frase) y de la tipografía (tamaños ASS y libass).
- **Qué se decidió:**
  - La idea del producto: una app que convierta el material de la agencia en reels para Meta.
  - El principio «Claude decide, el código ejecuta» (D-0002).
  - Las tres plantillas: asesoras reales, itinerario narrado y entrevista.

## Arranque del repositorio · 2026-10-24 (tarde)
- **Qué se construyó** (cambios 2f42a54 a 9360f7e):
  - Especificación de la app (`docs/APP_SPEC.md`), plantillas 1 a 3 medidas y la referencia v3.
  - Las skills `hypit`, `desmontar-referencia` y `producir-video-prueba`.
  - `SETUP.md` y las herramientas `check_env`, `transcribir`, `footage_pixabay` y la receta de gráficos de la P2.
  - El brandbook de BVT aplicado a plantillas e interfaz, sin tarjeta final (D-0003).
  - El plan de implementación con los carriles A y B (`docs/PLAN_IMPLEMENTACION.md`).
- **Decisiones que marcaron el camino:** D-0002, D-0003, D-0005, D-0006.

## Carril B · Plantilla 2 hasta su versión oficial · 2026-10-24 al 2026-10-25

### Sesión 1 · 2026-10-24 (noche)
- **Qué se hizo:**
  - Gregory subió las voces de los tours y la clave de Pixabay.
  - Por los bloqueos de Windows se montó un entorno sin permisos de administrador: uv, `.venv` y ffmpeg portátil (D-0019).
  - Se renderizó el primer video de prueba de la P2: **Japón Milenario v1**.
- **Hitos:** se definió el protocolo de cierre de sesión (antecedente del `/cerrar-sesion` de ALOIO).

### Sesión 2 · 2026-10-24/25 (noche)
- **Japón:**
  - La v1 se aprobó salvo los efectos de sonido. La v2 se pasó de efectos (E-0006). La **v3 quedó aprobada**, «perfectísima», y se guardó como la **P2 1.4** (D-0004, D-0008).
  - Gregory subió las fichas de los 5 tours a `documentos/`, que queda fuera de git porque traen cuentas bancarias.
- **Inglaterra y Escocia:** v1 con footage solo de video (D-0009).
- **Títulos:**
  - El cliente veía el título «básico». Se probaron propuestas A/B y luego un estilo propio por país: nació el **sello de destino** (D-0010). Japón v4 e Inglaterra v2 lo usan.
  - Gregory pidió no romper el diseño original y usar las skills de diseño.
- **Footage difícil:** se aprobó yt-dlp y se descartó Firecrawl (D-0007).

### Sesión 3 · 2026-10-25 (todo el día)
- **Fuentes de footage:**
  - Se conectaron Artlist (oficial) y el buscador de Envato.
  - Inglaterra v3 con 59 tomas de Envato fue **rechazada** (E-0007, D-0013).
  - El footage de paisajes también se rechazó (E-0008). Con los 23 clips del cliente salió la **v4, «está perfecto»**.
  - Quedaron el estilo del cliente y su base local de footage como primera prioridad (D-0012), y la regla de nunca usar nada con marca de agua (D-0014).
- **Precio:** pasó a texto corto bajo la fecha, «$5,590 PP» (D-0011).
- **Voz:** se descubrieron los errores de la locutora (E-0001). Se crearon `revisar_voz_trozos.py` y `recortar_voz.py` y se aprendió a verificar cada sospecha (E-0009, E-0010).
- **Los tours que faltaban** se hicieron con los videos nuevos del cliente:
  - **Monumentos v5** («excelente»), con gancho icónico (D-0015);
  - **Euro Disney** v2 y v3, con el sello «paris» y luego Waltograph (E-0003);
  - **Círculo Imperial v2**, con el sello «imperial».
- **Cierre:** Gregory: «esta plantilla oficialmente es la plantilla 2». Quedó la **P2 1.5 oficial** (D-0016) y Euro Disney v4 cambió el selfi de origen dudoso por Slinky Dog (D-0017, E-0005).
- **Qué se aprendió para el método:**
  - versiones numeradas sin sobrescribir;
  - cambiar solo lo que se pide;
  - el material del cliente primero;
  - toda detección automática se comprueba de cerca.

## Método ALOIO · 2026-10-27 y 2026-10-28
- **2026-10-27, desde la nube:** llegó el kit del método ALOIO v1 con las instrucciones para este proyecto. GSD se quitó del kit (D-0045 del cerebro).
- **2026-10-28, sesión 4:** Gregory aprobó aplicarlo (D-0001).
  - Se crearon la bitácora, el plan con «Terminado significa», el arranque automático y los comandos de sesión.
  - Las decisiones y los errores se reconstruyeron desde las conversaciones.
  - La copia limpia de las conversaciones se subió a `aloio-historial`: sin capturas, claves, cookies, cuentas bancarias, teléfonos ni correos.

## Carril A · la app
- Todavía no empieza (fase 0 del plan).
