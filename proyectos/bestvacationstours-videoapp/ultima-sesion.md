# Sesión 2026-11-13 08:17

- **Objetivo acordado con Gregory**: primero, los 2 videos nuevos que pidió el cliente (en espera: Gregory aún no tiene el contenido). Mientras tanto, conectar la IA con la clave de NVIDIA de forma provisional («procede con la conexión de la clave»).
- **Fase del plan**: carril A, fase 2 (IA): tarea «`AIEngine` con adaptador de Claude y salida validada».
- **Duración aproximada**: 2026-11-13, 08:17–09:50 (Claude Code, Opus 5.5).

## Hecho
- Inicio: pruebas en verde (app 368, motor 180, tipos). Había 9 commits del cierre del 10 sin subir: subidos con el «sí» de Gregory; rama `trabajo/2026-11-10-0920` (ya unida) borrada.
- Estado completo del proyecto y plan de la IA explicados a Gregory. Gregory: NVIDIA provisional; la extracción de texto del PDF y otras tareas sin IA (D-0052 punto 4); el PDF siempre lo crea el cliente.
- Clave de NVIDIA encontrada en `~/.aloio/nvidia.key` (la del examinador); comprobada sin mostrarla: 83 modelos disponibles.
- Rama `trabajo/2026-11-13-0835`.
- ANBU 2 diseñó la conexión (`docs/planes/2026-11-13-conexion-ia.md`) con un ensayo real: mistral-large-4 tarda 56–92 s y razona antes de contestar; nemotron-3.5-super-vl responde en 1 s con imagen; el filtro de NVIDIA da 422. Kakashi lo devolvió una vez (6 hallazgos) y lo aprobó en la 2.ª vuelta.
- Gregory dijo «sí» a NVIDIA solo en la app de pruebas y al botón «Probar la conexión» (D-0052).
- ANBU 4 escribió primero 226 pruebas, vistas en rojo.
- Construida la conexión en `apps/desktop/src/main/ai/`: tipos, errores con saneado, `http.ts` (tiempo límite, cancelación, sin redirecciones), adaptadores de NVIDIA y Claude, elegir proveedor, configuración con ajuste `ia` parcial, precios, registro de uso, motor con reintentos y tope de tiempo total, traba de NVIDIA (`lectorConTraba`), probador del botón; canal `ia:probar` en puente, contrato y main; ajuste `ia` validado en `settings.ts`. Fuera la respuesta simulada de Japón y el modelo retirado.
- Una prueba de ANBU 4 se colgaba por un fallo propio (E-0039): la corrigió ANBU 4. Volvió a faltar la pieza de rollup (E-0038): `npm ci` y compila.
- Revisiones del código: ANBU 9 (dos revisores por separado) y ANBU 7, APROBADO con avisos; ANBU 10, DEVUELTO.
- Gregory eligió construir una sección pequeña de IA en Ajustes para la prueba real, dejar el antivirus para más tarde y cerrar la sesión (D-0053).

## Cambios guardados (commits)
- Rama `trabajo/2026-11-13-0835`: `94a2ad1` (diseño), `a697e34` (D-0052), `ef45e81` (pruebas de ANBU 4), `5152e7b` (conexión con la IA, E-0038, E-0039), y el cierre de sesión 2026-11-13.
- `main`: subidos a GitHub los 9 commits del 10 de noviembre (`0f36e4c..bb6cae2`).

## Verificación (resultado real)
- Pruebas: app 594 de 594 en verde, 0 saltadas (`npm --workspace apps/desktop run test`); motor 180 de 180 (`pytest engine/tests`).
- Revisión de código / tipos: `npm run typecheck`, `npm --workspace apps/desktop run format`, `ruff check engine` y `npm run build`, todos con código 0. **No comprobado:** mypy (no instalado). **No hecha:** la prueba real con NVIDIA (falta la sección de Ajustes).
- **Agentes:** ANBU 2: escribió el diseño (no revisa); Kakashi: DEVUELTO (6 hallazgos, diseño); Kakashi: APROBADO (diseño, 2.ª vuelta, con avisos); ANBU 4: escribió las pruebas y corrigió la colgada (no revisa); ANBU 9: APROBADO (con avisos: 2 medios, 4 bajos); ANBU 9 (2.ª revisión, Sonnet): APROBADO (con avisos: 4 medio-bajos); ANBU 7: APROBADO (con avisos: 2 medios, 5 bajos); ANBU 10: DEVUELTO (10 hallazgos: 1 alto, 3 medios, 6 bajos)

## Errores
- E-0038 (resuelto; tercera vez de la pieza de rollup), E-0039 (resuelto; prueba colgada).

## Decisiones
- D-0052, D-0053.

## Lo que aprendimos de cómo trabaja Gregory
- Distingue bien qué puede hacer una herramienta sin IA (propuso él mismo sacar el texto del PDF con herramientas). Pregunta por curiosidad cómo está organizado el equipo («¿nunca veo un agente construyendo código?»). Responde las preguntas cerradas con un «sí a las dos».

## Pendiente para la próxima sesión
1. **Los 2 videos del cliente**, en cuanto Gregory tenga el contenido (va primero).
2. **Segunda vuelta de la conexión con la IA**, en la rama `trabajo/2026-11-13-0835` (no unida a `main`): pruebas de ANBU 4 primero para:
   - ANBU 10: 1) registrar el detalle técnico saneado de cada fallo; 2) usar el modelo que respondió; 3) uso a medias = desconocido; 4) reloj que solo avanza para los tiempos; 5–10 bajos;
   - ANBU 9: imágenes base64 sueltas en `sanear`, `detalle` no enumerable, pausa entre pruebas y `maxTokens` pequeño en la prueba, `\b` de `sk-`/`nvapi-`;
   - ANBU 7: la ventana no lee `ia` (lista de lectura), mensaje `sin_clave` sin «el video quedó en pausa» (D-0053), nombres (`intentos` del registro, `fin`, tope «4 MB» en base64), tope del registro en memoria, `verbatimModuleSyntax`.
   Luego ANBU 10 y Kakashi.
3. **Sección «IA» de Ajustes** (D-0053): campo de la clave y botón, con ANBU 7 y ANBU 9.
4. **Prueba real con Gregory** y el sabotaje que pidió Kakashi (modelo que no existe, sin clave, traba estropeada). Recién entonces, Kakashi y unir a `main`.
