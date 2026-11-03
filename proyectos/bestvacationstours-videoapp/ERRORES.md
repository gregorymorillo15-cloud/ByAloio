# Bitácora de errores

Cada error resuelto se anota **en el momento**, con su causa raíz. Las lecciones activas se leen al iniciar cada sesión.

Los errores E-0001 a E-0010 se **reconstruyeron** el 2026-10-28 a partir de las conversaciones y la memoria del proyecto.

## Lecciones activas
_Causas que se han repetido 2 o más veces._

- **Cambiar más de lo que Gregory pidió daña lo aprobado** (E-0006 y E-0007). En cada ronda se cambia solo lo pedido, sobre la última versión aprobada, y se conserva el ritmo de la plantilla.
- **Buscar footage «de banco» en lugar del estilo del cliente** (E-0008, rechazado dos veces). Siempre celular vertical, calle, gente y vivencias. El dron es el último recurso.
- **Fiarse de una detección automática sin mirarla de cerca** (E-0009 y E-0010). Cada sospecha de la voz se verifica antes de cortar, y lo ya transcrito no se vuelve a transcribir.

## Errores abiertos

- E-0001 · errores de la locutora en las voces del cliente
- E-0002 · licencias de fuentes sin confirmar (Uni Neue y Mistical Spring)
- E-0003 · Waltograph en Euro Disney: licencia no comercial y parecida a la marca Disney
- E-0004 · las músicas del cliente son covers con derechos
- E-0005 · origen dudoso de clips de Euro Disney

## Historial

<!-- Añadir entradas nuevas arriba. Siguiente id: E-0012 -->

### E-0011 · 2026-10-28 · resuelto 2026-11-03
- **Síntoma**: Gregory pidió regenerar el último video de la Plantilla 1 (Japón con asesoras v3) y no se pudo: faltan los clips r1–r5 de la asesora y las 18 tomas de footage.
- **Contexto**: la v3 se montó en el chat de claude.ai (etapa cero) y su material nunca bajó a la PC.
- **Búsqueda hecha**:
  - En todo el disco no aparecen. En Descargas solo están los videos ya montados de ese chat (`result-…`).
  - En Google Drive hay candidatos sin confirmar: 3 videos `copy_….mov` del 26 de septiembre y 7 `0903(…).mp4` del 3 de septiembre, en la raíz de «Mi unidad». La conexión con Drive no deja bajar archivos de más de 30 MB.
  - El video final sí se recuperó desde el enlace de su README: `referencia/BVT_Japon_asesoras_v3.mp4`, fuera de git.
- **Causa raíz**: el material del cliente que se usó en la nube no se guardó en el repositorio ni en la PC.
- **Arreglo** (2026-11-03): Gregory bajó de Drive la carpeta «Clips 1». Se identificaron por su transcripción y su duración y se renombraron en `videos/Japon asesoras/`: r1 = `07ac9273…` (incluye y cupos, 41,5 s), r2 = `3f384133…` (destino), r3 = `a4365c96…` (cierre, 720p), r4 = `b5cf95a8…` («Olvídate…»), r5 = `3001efe1…` (gancho). El primer ZIP no traía el r1. Las 18 tomas de footage siguen sin estar en la PC.
- **Lección**: todo material del cliente que entra en un video aprobado se guarda en `videos/` (fuera de git) el mismo día.

### E-0010 · 2026-10-25 · resuelto
- **Síntoma**: al volver a transcribir una voz ya recortada, Whisper se saltó media frase.
- **Contexto**: corrección de los errores de la locutora.
- **Causa raíz**: una segunda transcripción del audio editado no es fiable.
- **Arreglo**: `tools/recortar_voz.py` desplaza el EDL y la transcripción en lugar de volver a transcribir.
- **Lección**: después de un corte se desplaza lo que ya se sabe; no se vuelve a transcribir.

### E-0009 · 2026-10-25 · resuelto
- **Síntoma**: en Inglaterra, un corte por «tartamudeo» dañó la palabra «montañas».
- **Contexto**: revisión de la voz con `revisar_voz_trozos.py`.
- **Causa raíz**: una pausa de 0,1 s era la consonante de la palabra («mon-tañas»), no un error de la locutora.
- **Arreglo**: cada sospecha se verifica de cerca (energía cada 40 ms y transcripción de la ventana sola) antes de cortar.
- **Lección**: una detección automática es una pista, no una orden.

### E-0008 · 2026-10-25 · resuelto
- **Síntoma**: Gregory: «estás mandando a buscar paisajes, no sé por qué».
- **Contexto**: búsqueda de footage para Inglaterra y Escocia (Artlist y Envato).
- **Causa raíz**: se buscaron tomas aéreas «majestuosas» en lugar del estilo que usa el cliente.
- **Arreglo**: se usaron los 23 clips del cliente (`videos/Videos Reino Unido`) y se definió su estilo (D-0012). La v4 fue «perfecto».
- **Lección**: primero el material del cliente; los bancos solo cubren huecos y en su mismo estilo.

### E-0007 · 2026-10-25 · resuelto
- **Síntoma**: Inglaterra v3 rechazada: «los arreglos dañaron la plantilla».
- **Contexto**: footage nuevo de Envato, 59 tomas en 64 s.
- **Causa raíz**: además de cambiar las tomas, se cambió el ritmo de cortes de la plantilla aprobada.
- **Arreglo**: se volvió a la v2 como base (D-0013).
- **Lección**: ver lecciones activas.

### E-0006 · 2026-10-24 · resuelto
- **Síntoma**: Japón v2: «te excediste» con los efectos de sonido.
- **Contexto**: Gregory pidió efectos de sonido en las transiciones y los textos.
- **Causa raíz**: se puso un clic en cada corte en vez de sonorizar solo los efectos que lo pedían.
- **Arreglo**: el clic va solo con el flash de foto y en las 3 primeras transiciones; el título suena con *shine* (D-0008). La v3 quedó aprobada.
- **Lección**: los efectos de sonido van con moderación y donde la plantilla tiene un efecto visual.

### E-0005 · 2026-10-25 · abierto
- **Síntoma**: entre los videos del cliente para Euro Disney hay archivos con nombre de creadores de redes (dos usuarios).
- **Contexto**: Euro Disney v3 y v4.
- **Causa raíz**: no se sabe si el cliente grabó esos clips o los bajó de redes.
- **Arreglo**: en la v4 el selfi se cambió por Slinky Dog de Pixabay (D-0017). **Falta** que el cliente confirme el resto antes de pautar.
- **Lección**: preguntar el origen de los clips con nombre de usuario de redes.

### E-0004 · 2026-10-24 · abierto
- **Síntoma**: las 3 músicas de `EFECTOS DE SONIDO/musica` son covers con derechos.
- **Contexto**: los videos de prueba de la P2 (Assassin's Creed, M83 «Outro»).
- **Causa raíz**: es material del cliente sin licencia para publicidad.
- **Arreglo pendiente**: elegir música con licencia (Artlist, candidatas en la ENTREGA de Monumentos v2) antes de pautar.
- **Lección**: la música de prueba no sirve para pauta; se marca así en cada entrega.

### E-0003 · 2026-10-25 · abierto
- **Síntoma**: el sello «disney» usa Waltograph, que tiene licencia no comercial e imita la letra de la marca.
- **Contexto**: Gregory la eligió en Euro Disney v3.
- **Causa raíz**: choca con la regla «nunca la fuente de una marca».
- **Arreglo pendiente**: conseguir licencia o volver a Parisienne antes de pautar.

### E-0002 · 2026-10-24 · abierto
- **Síntoma**: Uni Neue (fuente de marca) y Mistical Spring (P1, versión de prueba) no tienen licencia confirmada.
- **Arreglo pendiente**: confirmar la licencia de Uni Neue con el cliente y decidir si la P1 pasa a una fuente de marca.

### E-0001 · 2026-10-25 · abierto (conocido)
- **Síntoma**: la locutora del cliente a veces tartamudea, repite palabras o se corrige.
- **Contexto**: todas las voces en off.
- **Causa raíz**: así viene el material del cliente.
- **Arreglo**: revisión obligatoria antes de montar (D-0015, etapa 3b de la app). Sigue abierto porque se repite en cada voz nueva.
- **Lección**: no montar ninguna voz sin revisarla.
