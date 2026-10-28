# Bitácora de errores

Cada error resuelto se anota en el momento, con su causa raíz. Leer las lecciones activas al iniciar cada sesión.

## Lecciones activas
_Causas que se han repetido 2 o más veces._

- (ninguna todavía)

## Errores abiertos

- La clave de Pixabay se pegó en un chat compartido: regenerarla y no pegar claves en chats (lección heredada de Reels Studio).

## Historial

<!-- Añadir entradas nuevas arriba. Siguiente id: E-0003 -->

### E-0002 · 2026-10-28 · resuelto
- **Síntoma**: en la sesión se dieron dos datos sin comprobar: que Reels Studio era solo Python (su app de escritorio es Electron con React y TypeScript) y que la regla de explicar por qué se rechaza un cliente era D-0012 (D-0012 es «Dos líneas de negocio»).
- **Contexto**: etapa cero, armando el organigrama y la lista de lo delicado con los repositorios recién conectados.
- **Causa raíz**: se respondió desde un vistazo (conteo de archivos) o de memoria, sin leer la fuente (el `CLAUDE.md` del proyecto, `DECISIONES.md`).
- **Arreglo**: se corrigió en la conversación y en D-0052 y D-0057.
- **Lección**: antes de afirmar el número de una decisión o el stack de un proyecto, leer la fuente; si no se leyó, decirlo.

### E-0001 · 2026-10-27 · resuelto
- **Síntoma**: al analizar la investigación de Gemini se presentó como urgente la fecha de la facturación electrónica.
- **Contexto**: primera lectura de la guía operativa.
- **Causa raíz**: no se aclaró que esa fecha aplica a quien ya tiene RNC; ALOIO aún no está registrada.
- **Arreglo**: se corrigió en la conversación y en `estudio/formalizacion.md` quedan las dos fechas por confirmar.
- **Lección**: antes de marcar algo como urgente, comprobar si aplica a la situación real de ALOIO.
