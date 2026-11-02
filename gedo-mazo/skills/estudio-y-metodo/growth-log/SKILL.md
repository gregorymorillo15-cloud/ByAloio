---
name: "estudio-y-metodo:growth-log"
description: "Cómo Komugi anota un error o un aprendizaje para que sirva la próxima vez: causa raíz, regla que se lleva a otros casos y la señal que avisa que se repite. Usar al anotar un error resuelto en docs/bitacora/ERRORES.md, al revisar si una causa ya se repitió para subirla a «Lecciones activas» y al preparar la sección «Lo que aprendimos» del diario."
origen: "ECC (affaan-m/ECC), skill growth-log 1.1.0, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "docs/bitacora/ERRORES.md (formato de entrada y Lecciones activas), CLAUDE.md sección 9 punto 2, ficha de Komugi (gedo-mazo/agentes/empresa/aprobado-2026-10-30/fichas-estudio-y-metodo.md)"
limites: "Komugi prepara la entrada y la propone; no cambia ERRORES.md por su cuenta. No anota cambios triviales. No borra entradas viejas: si una lección queda vieja, se marca como historia."
escaneo: "gedo-mazo/escaneos/estudio-y-metodo/growth-log.md (primer escaneo del 2026-10-30 en escaneos/ego/growth-log.md; segundo escaneo de esta versión el 2026-11-02)"
allowed-tools: "Read, Grep, Glob"
---

# Cómo se anota un error para que no se repita

**El problema:** «se arregló la orden de la llave» es un diario, no una lección. Una entrada útil saca la *causa* y la *señal*, para reconocer el mismo error la próxima vez, aunque se vea distinto.

## Cuándo se anota
- Al resolver un error que costó buscar, rehacer o deshacer algo, o que llevó a una decisión que no era obvia (CLAUDE.md, sección 9, punto 2: en el momento, con su causa).
- Al cerrar la sesión, para la sección «Lo que aprendimos» del diario.

**Cuándo no:** cambios triviales (una letra, un valor sin búsqueda). La prueba: ¿hubo que buscar la causa, rehacer, deshacer o elegir algo no obvio? Si no, no se anota.

## Las tres reglas

### 1. Los errores valen más que los logros
Un error que tomó una hora enseña más que tres cosas que salieron bien al primer intento.

- **Mal:** «Se puso la llave de Ego».
- **Bien (E-0024):** «La orden de la llave era de Git Bash y la terminal de Gregory es PowerShell. Causa: las instrucciones se escribieron para una sola terminal sin comprobar cuál usa él. Lección: toda orden para su PC va en PowerShell, o en las dos versiones; si la terminal empieza por `PS`, es PowerShell».

### 2. Antes de escribir, buscar si ya pasó
Antes de crear una entrada, buscar en `ERRORES.md` las palabras de la causa.
- **Misma causa, otro síntoma:** no se crea una lección nueva; la entrada nueva cita la anterior.
- **Si la causa ya va dos veces o más:** se propone subirla a «Lecciones activas», con los números de error que la respaldan (así nacieron, por ejemplo, la de E-0014, E-0016 y E-0021 (WEB)).
- **Causa nueva:** entrada nueva.

### 3. Tiene que servir para otro caso
Toda entrada responde: «la próxima vez que pase algo parecido, ¿qué hago distinto?». Si no se puede escribir esa frase, todavía no se encontró la causa.

Cómo llegar a la causa:
1. Qué pasó, en una frase.
2. Preguntar «¿por qué?» varias veces (normalmente de 3 a 5) hasta llegar al fondo.
3. Hacerla general: qué *clase* de problema es (no «PowerShell no entiende `&&`», sino «instrucciones escritas sin comprobar dónde se van a usar»).
4. Escribirla como «la próxima vez que vea [señal], haré [acción]».
5. Nombrar la señal: qué se ve cuando el problema está pasando.

## La entrada (formato de `ERRORES.md`)

```markdown
### E-XXXX · AAAA-MM-DD · resuelto | abierto
- **Síntoma**: lo que se vio, con el mensaje real si lo hubo.
- **Contexto**: qué se estaba haciendo.
- **Causa raíz**: el mecanismo de fondo, no el síntoma.
- **Arreglo**: qué se cambió y dónde.
- **Lección**: «la próxima vez que…, …», con la señal que lo avisa.
```

De 4 a 8 frases en total. Si toma más de dos minutos, se está contando la historia; si toma menos de treinta segundos, no se llegó a la causa.

**Número:** antes de dar el número, traer lo nuevo de GitHub y mirar también `docs/bitacora/web/`: un número usado por la web ya está ocupado (lección activa de E-0014, E-0016 y E-0021 (WEB)).

## Revisión antes de proponerla
- [ ] La lección nombra la *clase* de problema, no solo el suceso.
- [ ] Tiene la frase «la próxima vez que…».
- [ ] La señal es concreta.
- [ ] Se buscó si la causa ya estaba anotada.
- [ ] Causa y síntoma están separados.
- [ ] Cita los errores o decisiones relacionados.
- [ ] En español llano, sin claves ni datos de clientes.

## Lo que no se hace
- Anotar «se arregló X» sin causa.
- Copiar el mensaje del commit: el commit dice qué cambió; la entrada dice por qué importa.
- Una entrada por cada commit.
- Saltarse la lección: sin ella es solo un diario.
- La misma causa con dos títulos distintos.
