---
name: "seguridad-y-auditoria:vigilante-sin-ia"
description: "Cómo vigila Tengen la salud de la central con un programa sin IA: lee los registros en modo solo lectura, agrupa los errores repetidos y escribe un informe en su propia carpeta. Usar para los escaneos programados de la central y cuando Ego no responde."
origen: "Idea propia de ALOIO tomada de OpenMausBot (milind-soni/OpenMausBot, docs/sentinel.md; D-0149 (WEB) punto 2). No se copió código."
licencia: "Propia de ALOIO STUDIOS. Idea de OpenMausBot (Apache 2.0, fuera de enterprise/), solo citada."
fuentes: "docs/bitacora/web/decisiones-2026-10-30-openmausbot.md; D-0085 (Tengen); D-0042 (tope de Ego)"
limites: "Detecta lo que deja rastro en los registros; no entiende causas. La lectura de la causa la hace Gojo o el jefe del área. El programa lo construye Construcción en Python y Maki lo audita."
escaneo: "pendiente"
---

# Vigilante sin IA

## Qué hace
Un programa aparte (sin llamadas a ninguna IA) que cada cierto tiempo:
1. Abre en **solo lectura** los registros de la central: errores de herramientas, trabajos terminados, tiempo en cola, gasto.
2. **Agrupa** los errores por su forma (misma herramienta, mismo mensaje sin los datos variables): «la conexión con GitHub falló 12 veces hoy».
3. Escribe el informe en **su propia carpeta**, nunca dentro de los datos de la central.
4. Si nada cambió desde el último escaneo, lo dice y termina sin leer de nuevo.

## Umbrales iniciales (se ajustan con el uso)
- Un trabajo que espera en cola más de lo normal.
- Gasto del día por encima de lo esperado para el tope de 50 USD (D-0042).
- El mismo error tres veces o más en un día.

## Camino del informe
Tengen lo deja en la bandeja de Gojo. Si es grave (por ejemplo, posible acceso raro), Ego avisa a Gregory al momento.

## Por qué sin IA
No gasta del tope de Ego, sigue funcionando cuando Ego se cae y no puede ser engañado por una instrucción escondida en un registro.

## Quién la usa
Tengen (la corre), Gojo (lee los informes).
