---
name: "construccion:postgres-patterns"
description: "Cómo ANBU 8 (Revisor de base de datos) revisa tablas y consultas en PostgreSQL: el índice que pide cada consulta, los tipos correctos (bigint, text, timestamptz, numeric para dinero), claves foráneas con índice, paginación por cursor, transacciones cortas, permisos mínimos y seguridad por fila donde hay varios clientes. Usar al revisar esquemas o consultas de ADJUDICADO, Pixel Fund o cualquier proyecto con PostgreSQL."
origen: "ECC (affaan-m/ECC), skill postgres-patterns y agente database-reviewer, versión v2.2.3 (commit c05b2d66); ECC tomó parte de los patrones de Supabase (MIT)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Documentación oficial de PostgreSQL (postgresql.org: índices, tipos, EXPLAIN, seguridad por fila); ficha de ANBU 8"
limites: "ANBU 8 revisa y propone; no cambia el esquema ni la configuración del servidor. No se conecta a una base de producción ni de un cliente: revisa el código, las migraciones y, si hace falta, una base de prueba. Una migración en producción es nivel 1. No escribe la cadena de conexión en ningún archivo."
escaneo: "gedo-mazo/escaneos/construccion/postgres-patterns.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# PostgreSQL en ALOIO

## Índice según la consulta

| La consulta busca | Índice |
|---|---|
| `col = valor` o rangos | B-tree (el normal) |
| `a = x AND b > y` | Compuesto `(a, b)`: primero las igualdades, después el rango |
| Dentro de un `jsonb` | GIN |
| Texto completo | GIN sobre el vector de texto |
| Rangos de fechas en tablas enormes que solo crecen | BRIN |
- **Toda clave foránea lleva su índice.**
- Índice parcial para lo activo (`WHERE borrado_en IS NULL`).
- Las consultas complejas se miran con `EXPLAIN ANALYZE` en una base de prueba.

## Tipos

| Para | Usar | Evitar |
|---|---|---|
| Identificadores | `bigint` (o `IDENTITY`), o UUID v7 | `int`, UUID al azar como clave principal |
| Texto | `text` | `varchar(255)` sin motivo |
| Fecha y hora | `timestamptz` | `timestamp` sin zona |
| **Dinero** | `numeric(…)` | `float` (redondea mal) |
| Sí o no | `boolean` | texto o número |

## Patrones
- **Insertar o actualizar** con `INSERT … ON CONFLICT … DO UPDATE`.
- **Paginación por cursor** (`WHERE id > $ultimo ORDER BY id LIMIT 20`), no `OFFSET` en tablas grandes.
- **Colas de trabajo** con `FOR UPDATE SKIP LOCKED`.
- **Inserción por lotes** (varias filas en un `INSERT`, o `COPY`), nunca una por una en un ciclo.
- **Transacciones cortas:** nunca esperar a una API externa con una transacción abierta.
- Bloqueos siempre en el mismo orden (`ORDER BY id FOR UPDATE`) para no trabarse.

## Seguridad
- **Siempre consultas con parámetros**; nada de texto armado.
- El usuario de la app con los permisos mínimos; nunca `GRANT ALL`.
- Con varios clientes en la misma tabla: seguridad por fila activada, con la función de usuario envuelta en `SELECT` para que no se llame en cada fila, y la columna de la regla con índice.
- La cadena de conexión sale de una variable de entorno o de su archivo fuera del repositorio.

## Lo que se señala

| Gravedad | Qué |
|---|---|
| Crítico | Consulta armada con texto; `GRANT ALL` al usuario de la app; tabla de varios clientes sin seguridad por fila |
| Alto | Clave foránea sin índice; dinero en `float`; `timestamp` sin zona; N+1 consultas en un ciclo |
| Medio | `SELECT *` en el código; `OFFSET` en tablas grandes; `varchar(255)` sin motivo |

## Lo que se cambió del original y por qué
- Se quitaron las consultas de diagnóstico contra el servidor y la plantilla de configuración (`ALTER SYSTEM`): ANBU 8 no se conecta a bases reales ni cambia el servidor.
- Se agregó el dinero en `numeric` como hallazgo alto (ADJUDICADO y Pixel Fund manejan montos).
