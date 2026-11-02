---
name: "estudio-y-metodo:data-governance"
description: "Cómo Komugi cuida que cada dato del cerebro tenga un dueño y una sola definición, y que dos documentos no digan cifras distintas. Usar cuando dos documentos no cuadran (un precio, una meta, un número de agentes), cuando no se sabe qué documento manda en un dato, o antes de abrir un dato a más gente."
origen: "headcount (cbrock84/headcount), skill data-analytics:data-governance, commit 7d3ddf1 del 2026-10-18"
licencia: "MIT, Copyright (c) 2026 Chris Brock (gedo-mazo/licencias/headcount.txt)"
fuentes: "CLAUDE.md (regla de oro y sección 8), INDICE.md, estudio/cumplimiento-iso.md (Ley 172-13 e ISO 27701), criterios de Netero en la ficha de Komugi"
limites: "Komugi encuentra y propone; no cambia cifras ni documentos sin aprobación (nivel 1). Lo que toque datos personales, de clientes o una duda legal va a Kurapika y, si hace falta, al abogado. No da consejo legal."
escaneo: "gedo-mazo/escaneos/estudio-y-metodo/data-governance.md (2026-11-02)"
allowed-tools: "Read, Grep, Glob"
---

# Un dato, un dueño, un solo lugar

Cuidar los datos no es poner filas de aprobación: es lo contrario, que cualquier agente pueda usar un dato sin preguntar porque sabe dónde vive y qué significa.

## Empezar por las definiciones
Lo que más rinde es saber, para cada dato importante del negocio:
- **Qué significa**, en palabras llanas, y qué deja fuera a propósito.
- **Dónde vive**: el único documento que manda (por ejemplo, el precio del diagnóstico en `estudio/servicios-y-precios.md`; las metas, en `estudio/empresa.md`).
- **Quién decide** si hay duda: Gregory, o el jefe del área que nombre su ficha.
- **Avisos**: cuándo engaña y qué cambió con el tiempo (con su decisión).

Casi todas las cifras que no cuadran se resuelven cuando los dos documentos se leen contra la misma definición: medían cosas distintas. Las que parecen obvias son las peligrosas: «cliente pagado», «agente construido» o «proyecto entregado» tienen varias lecturas posibles. Si hay que fijar el sentido de una palabra, eso va al glosario (`estudio-y-metodo:context-and-decisions`).

## Dueño
Cada dato tiene un dueño con nombre, no un área entera. Un dato sin dueño se pone viejo y nadie lo nota hasta que se decide con él. El dueño es quien entiende lo que significa, no quien lo copia.

## Revisar, no suponer
En la revisión semanal del cerebro, Komugi comprueba:
- **Al día:** ¿el dato se actualizó cuando cambió su decisión?
- **Uno solo:** ¿el mismo dato aparece con dos valores en dos documentos? (por ejemplo, el número de agentes del organigrama frente al de una ficha).
- **Enlaces:** ¿los documentos que lo citan apuntan al que manda, o lo copiaron?
- **Sin huecos:** ¿quedó un FALTA que ya tiene respuesta en otro documento?

Lo que importa es encontrarlo antes de que alguien decida o le diga algo a un cliente con el dato viejo. Las cuentas se hacen con código cuando se pueda, no a ojo (D-0129 (WEB)).

## Quién puede verlo
- Lo interno que no es personal: abierto para los agentes que lo necesitan.
- **Datos personales, de clientes y de dinero:** solo quien lo necesita, para qué se usa dicho por escrito y revisado cada cierto tiempo. En RD rige la Ley 172-13 de protección de datos personales, y ALOIO se construye listo para ISO 27701 (`estudio/cumplimiento-iso.md`); toda duda de este tipo va a Kurapika y, si hace falta, al abogado.
- Nunca claves, contraseñas ni direcciones de servidores en el cerebro.

## De dónde sale cada número
Saber de dónde vino un dato y qué documentos lo usan. Sin eso no se puede responder lo que importa cuando algo falla: qué se rompió antes y qué quedó mal después.

## Fuentes
La original citaba leyes de EE. UU. y Europa; para ALOIO manda la Ley 172-13 de RD, con lo que dice `estudio/cumplimiento-iso.md`. Si hace falta el texto de la ley, se busca la fuente oficial y se cita; no se resume de memoria.

## Nunca
- Dejar que dos documentos digan ser la fuente del mismo dato.
- Arreglar una cifra solo en el documento donde se vio: se arregla en el que manda, y los demás apuntan ahí.
- Borrar un dato porque parece que nadie lo usa: se marca como historia, se avisa y después se retira, con aprobación.
