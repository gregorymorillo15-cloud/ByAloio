# Sesión 2026-11-23 12:57

- **Objetivo acordado con Gregory**: «iniciar sesión» y empezar el paso 9 por el tramo 1a. Gregory no apaga el modo automático: «intenta arrancarlos hasta que puedas» (los agentes).
- **Fase del plan**: fase 4 (interfaz), paso 9, tramo 1a. Rama `trabajo/2026-11-23-1257`, creada desde `main` (`21d650a`).
- **Duración aproximada**: 2026-11-23, desde las 12:57 (sesión abierta).

## Hecho
- Inicio: `main` igual a GitHub y sin cambios sin guardar. Lecciones activas leídas. El modo automático, encendido (E-0053).
- **Agentes con el modo automático encendido:** cada llamada nueva a un agente se rechaza la primera vez (Context Mode cambia el encargo después de que el modo automático lo revisa) y arranca al repetirla con el texto exacto que devuelve el rechazo. Así arrancaron ANBU 4, ANBU 9, ANBU 10 y Kakashi. Retomar un agente con SendMessage no se rechaza.
- **Tramo 1a (precio, fecha y cara de la asesora):**
  - ANBU 4 escribió primero 24 pruebas (`precioFechaAsesora.test.ts`): 11 en rojo por el motivo esperado y 13 guardianes.
  - Arreglo en `cambios.ts`, `cambiosPermitidos.ts` y `guardarPlan.ts`:
    - regla 11 también en la P2;
    - la fecha se mueve en una P2 sin precio en el sello (D-0064 punto 4);
    - el corte de la fecha o del precio solo se protege si siguen entrando ahí (D-0064 punto 5);
    - el guardado ajusta al fotograma el momento que cambió (`ajustarMomentoAlFotograma`);
    - «sale de» con medio fotograma.
  - Dos pruebas estaban mal y las corrigió ANBU 4 sin debilitarlas:
    - un segundo (38,78) que no cae en un fotograma;
    - la prueba vieja `edlCambios2.test.ts:563`, que exigía la regla anterior a D-0064 punto 4.

    ANBU 4 vio en rojo cinco sabotajes, uno por arreglo.
  - **Primera vuelta:** ANBU 9 DEVUELTO por M-1. Una ventana que manda cualquier cosa podía hacer que otra toma le tapara un fotograma a la asesora cuando el borde cae en medio fotograma, por ejemplo 4,89 s en S1 o 32,05 s en la P2. ANBU 10: ningún medio y 6 bajos (B1 a B6). En un barrido de más de 10.000 segundos, el panel y el guardado decidieron lo mismo.
  - **Segunda vuelta:**
    - arreglados M-1 (la asesora se protege también contando fotogramas, como la vista y el motor), B4 (una fecha negativa ya no se guarda como 0), B5 (la P1 se ajusta con la cuenta de `revisarMomentoPrecio`) y B6 (un comentario);
    - B3 queda como diferencia aceptada, explicada en un comentario;
    - ANBU 4 añadió 7 pruebas y vio en rojo tres sabotajes más;
    - ANBU 9 y ANBU 10 APROBADO.

    Las 128 «diferencias» del guion de ANBU 10 sobre el medio fotograma eran empates del propio guion. ANBU 10 lo confirmó: probó 6125 valores y lo guardado es siempre el fotograma que se validó.
  - Kakashi APROBADO:
    - B1 de ANBU 10 entra en el 1b, con `vista.ts` en sus archivos;
    - acepta B3, con la condición de volver a abrirlo si el panel junta varios pasos antes de guardar;
    - pide este diario antes de unir la rama a `main`.
  - Plan del paso 9 al día: estado del tramo y los puntos que no abrieron vuelta, copiados al 1b, al 2b y a «Para el paso 10».
- Gregory preguntó qué falta del plan completo de la app. Se le dio el resumen por fases (0 a 7 y carril B).

## Cambios guardados (commits)
- `6b1557f` Paso 9, tramo 1a: pruebas primero (ANBU 4), 11 en rojo
- `344a96a` Paso 9, tramo 1a: precio, fecha y cara de la asesora
- `109b765` Paso 9, tramo 1a, segunda vuelta: la asesora protegida por fotogramas (ANBU 9 M-1)
- `9263d20` Paso 9, tramo 1a: pruebas de la segunda vuelta (ANBU 4)
- `e39cd31` Plan del paso 9: tramo 1a hecho; lo que no abrió vuelta, copiado a 1b, 2b y paso 10
- (este diario y la aprobación de Kakashi en el plan, en el commit siguiente)

## Verificación (resultado real)
- Pruebas: `npm run test:app` 1090 de 1090 en verde (eran 1059; 31 nuevas). Comprobado por la sesión y por Kakashi. El motor no se tocó.
- Revisión de código / tipos: `npm run typecheck` sin errores; Prettier bien en los archivos tocados.
- **Agentes:** ANBU 4: 31 pruebas y 8 sabotajes vistos en rojo; ANBU 9: DEVUELTO (M-1) y APROBADO en la 2.ª vuelta; ANBU 10: sin medios (6 bajos) y APROBADO en la 2.ª vuelta; Kakashi: APROBADO.

## Errores
- Ninguno nuevo. E-0053 se repitió con el modo automático encendido. Con un solo reintento, con el texto exacto, cada agente arrancó.

## Decisiones
- Ninguna nueva de Gregory. Kakashi dio dos decisiones de construcción, anotadas en el plan del paso 9: B1 entra en el 1b; B3 se acepta como diferencia.

## Lo que aprendimos de cómo trabaja Gregory
- Prefiere dejar el modo automático encendido y que se reintente el arranque de los agentes.
- Quiere ver el plan completo de la app por fases, no solo lo que queda del paso en curso.

## Pendiente para la próxima sesión
- **Pregunta para Gregory (lote del día, D-0057):** ¿se arregla en el tramo 1b el caso en que el panel rechaza de más la fecha puesta justo donde termina la asesora (una línea en `vista.ts`, con su prueba primero)? Kakashi y la sesión recomiendan que sí.
- Unir la rama `trabajo/2026-11-23-1257` a `main` cuando Gregory dé su «sí».
- Tramo 1b del paso 9 (tomas, cortes y topes), con las pruebas de ANBU 4 primero.
