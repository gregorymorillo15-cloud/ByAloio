# Sesión 2026-11-20 12:30 (cierre el 2026-11-23 09:20)

- **Objetivo acordado con Gregory**: dejar Europa Soñada parada («si el cliente no pide arreglos, no hay») y seguir con la tercera vuelta del paso 8.
- **Fase del plan**: fase 4 (interfaz), paso 8, partes 2 y 3 de 3. Rama `trabajo/2026-11-16-1146`.
- **Duración aproximada**: 2026-11-20, de 12:30 a 15:30 (corte de los agentes por el límite de uso). Cierre pedido el 2026-11-23.

## Hecho
- **D-0060:** Europa Soñada queda parada mientras el cliente no pida arreglos.
- **Tercera vuelta del paso 8** (pruebas de ANBU 4 primero; 30 fallaban antes del arreglo):
  - `guardarPlan` solo acepta lo que sabe cambiar el panel (lista cerrada en `cambiosPermitidos.ts`) y aplica sus mismas reglas y `comprobarCambio` contra el disco;
  - clips cortos y montaje con obturador mirados toma por toma; la fecha se protege aunque no haya precio; datos que el video no muestra; topes de 3600 s; mensajes sin palabras internas.
- **ANBU 9 y ANBU 10 la devolvieron.** El panel quedaba bien; el guardado no. Lo más grave (ANBU 9 A, alto): un salto de línea en el borde de un dato del tour se colaba en los subtítulos del video.
- **Cuarta vuelta** (pruebas de ANBU 4 primero; 44 de la app y 56 del motor fallaban antes del arreglo):
  - textos revisados tal como llegan y, al guardar, ya recortados;
  - `revisarMomentoPrecio` publicada y usada por `moverPrecio` y el guardado;
  - tomas de la asesora idénticas y sin nada encima; el tipo solo pasa de foto a video;
  - topes de entrada, encuadre e inicio de la canción; toma sin archivo; tope de lo que se ve;
  - el origen se revisa si cambia el video; los cortes con destello, cambio del sello, fecha o precio se conservan;
  - errores de programa en llano, con solo el código a la consola;
  - **segunda barrera en el motor:** `revisar_textos_tour` para el render si un texto del tour trae saltos o marcas del ASS.
- **D-0061:** decisiones de Claude, a confirmar por Gregory: las salidas con segunda franja, el largo medido con los espacios, B1 aceptado y el riesgo E aceptado.
- Gregory preguntó por qué tantas vueltas. Se le explicó el ciclo y se le propuso un criterio para no alargarlo: solo abre otra vuelta un hallazgo alto o medio que toque el precio, los textos del video, la cara de la asesora o un archivo fuera de su carpeta. **No ha contestado todavía.**

## Cambios guardados (commits)
- `1a6f1dd` Paso 8, tercera vuelta: pruebas primero (ANBU 4)
- `1a9cae7` Paso 8, tercera vuelta: lista cerrada al guardar y reglas del panel
- `fe32f90` Paso 8, cuarta vuelta: pruebas primero (ANBU 4)
- `257ac86` Paso 8, cuarta vuelta: el guardado aplica todas las reglas del panel
- Cierre de sesión 2026-11-23 (bitácora)

## Verificación (resultado real)
- **Pruebas (2026-11-23, al cerrar):**
  - `npm test` (app): 1035 en verde, 0 saltadas;
  - `pytest engine/tests`: 241 en verde;
  - `ruff check engine`: sin avisos.
- **Revisión de código / tipos:** `npm run typecheck` código 0; `npm run format` sin avisos; `npm run build` código 0. mypy, sin instalar.
- **Agentes:** ANBU 4: escribió las pruebas de la tercera y la cuarta vuelta; ANBU 9: DEVUELTO (1 alto, 4 medios y 5 bajos; tercera vuelta); ANBU 10: DEVUELTO (2 medios y 4 bajos; tercera vuelta); ANBU 5: APROBADO con avisos (2 medios; barrera del motor, cuarta vuelta); ANBU 9 y ANBU 10 (cuarta vuelta): sin informe, cortados por el límite de uso (E-0054); Kakashi: pendiente.

## Errores
- E-0053 (los agentes rechazados la primera vez con el modo automático encendido; tercera vez, subida a «Lecciones activas»)
- E-0054 (ANBU 9 y ANBU 10 cortados por el límite de uso de 5 horas)

## Decisiones
- D-0060, D-0061

## Lo que aprendimos de cómo trabaja Gregory
- Quiere entender por qué se repite un trabajo («¿por qué tantas vueltas?, ¿para qué?»): hay que explicarle cada vuelta por lo que protege del negocio (el precio, la cara de la asesora, los textos del video), no por nombres técnicos.
- Corta lo que no aporta al cliente: lo que el cliente no pide, no se toca (Europa Soñada, como los destellos de Japón en D-0059).

## Pendiente para la próxima sesión
1. **Relanzar ANBU 9 y ANBU 10** sobre la cuarta vuelta (`git diff 1a9cae7..257ac86`), con el mismo encargo y el criterio propuesto a Gregory. Sus guiones de ataque estaban en la carpeta temporal de la sesión, que puede haberse borrado; si no están, que los rehagan desde los casos de `guardarPlan4.test.ts`.
2. **Avisos de ANBU 5** (medios, no frenan):
   - M1: llamar también a `revisar_textos_tour` al validar el plan al principio del render (`compose.py:62`, `compose_p2.py:65-66`), para no esperar minutos hasta el aviso; listas de campos como constantes junto a cada plantilla.
   - M2: el mensaje no concuerda en plural («Las fechas lleva…»): escribirlo como «En las fechas hay un salto de línea…».
   - Aviso: el motor no rechaza los demás caracteres de control (un nulo o un tabulador en un plan escrito a mano); decide Kakashi.
3. Con ANBU 9 y ANBU 10 APROBADO, **Kakashi** y el «sí» de Gregory para unir la rama a `main`. Después, pasos 9 a 12 de la interfaz.
4. **Preguntar a Gregory:**
   - si acepta el criterio para cortar las vueltas;
   - si confirma D-0061 (las salidas con segunda franja, sobre todo).
5. **Para el paso 9** (anotado en el plan del paso 8): `duracionClip` en el panel y el guardado; la clave del clip corto sin el sitio de la toma (ANBU 10 B2).
