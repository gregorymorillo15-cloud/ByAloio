# Metodología ALOIO

Versión resumida para trabajo diario. La versión formal para clientes está en el documento «Metodología ALOIO» (Claude Docs).

**Principio:** la IA propone y las pruebas verifican; las decisiones las toma el cliente. Nada se construye sobre una suposición que no esté escrita y aprobada.

## El ciclo: nueve fases
| Fase | Qué se hace | Entregable |
| --- | --- | --- |
| 0. Descubrimiento (etapa cero, en la nube de Claude) | Investigar sector, proceso y casos parecidos; revisar materiales y capturas; probar en pequeño | Informe de hallazgos con fuentes y preguntas abiertas |
| 1. Reglas del proyecto | Límites, marca, seguridad, datos | `CLAUDE.md` del proyecto |
| 2. Especificación | Funciones, pantallas, flujos, integraciones y lo que queda fuera | Especificación en lenguaje claro |
| 3. Decisiones | Puntos abiertos con opciones y recomendación; decide el cliente | Registro de decisiones con fecha |
| 4. Diseño visual | Mostrar dibujado antes de construir | Maquetas aprobadas |
| 5. Plan por entregas | Entregas pequeñas con criterio de «terminado» | Plan por fases |
| 6. Construcción con pruebas | Entrega por entrega, pruebas automáticas, prueba contra servicios reales | Avances usables |
| 7. Revisión independiente | Revisión separada de quien construyó: calidad, seguridad, coincidencia con la especificación | Informe en español llano |
| 8. Entrega y memoria | Despliegue confirmado, bitácora completa y actualización del mapa de capacidades | Sistema, manuales, bitácora y una fila nueva en `estudio/capacidades.md` |

## Reglas que no se negocian
1. Fallos conocidos antes de instalar cualquier cosa; se le explica a Gregory en llano antes.
2. No dejar a la vista qué tecnología ni versión usa el sistema.
3. Cero secretos y cero direcciones de servidores en el código.
4. Confirmación antes de desplegar, borrar o tocar producción.
5. Las pruebas no se desactivan.
6. Marca y datos del cliente respetados.
7. Documentación al día en el mismo cambio.

## Memoria del proyecto (en cada repositorio)
`ESTADO` (dónde estamos) · `ERRORES` (qué falló y por qué) · `DECISIONES` (qué se decidió y por qué) · diario de sesiones.
