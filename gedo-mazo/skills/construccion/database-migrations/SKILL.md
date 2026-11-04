---
name: "construccion:database-migrations"
description: "Cómo ANBU 8 (Revisor de base de datos) revisa un cambio de esquema o de datos: todo cambio es un archivo de migración, solo hacia adelante una vez entregado, esquema y datos por separado, probado con datos del tamaño real, con respaldo y plan para volver atrás, y en tres tiempos (ampliar, migrar, recortar) cuando la app no puede pararse. Usar antes de aplicar cualquier migración, en SQLite o en PostgreSQL."
origen: "ECC (affaan-m/ECC), skill database-migrations, versión v2.2.3 (commit c05b2d66)"
licencia: "MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Ficha de ANBU 8 (una migración en producción es nivel 1); construccion:sqlite-patterns; documentación oficial de PostgreSQL (CREATE INDEX CONCURRENTLY, ALTER TABLE) y de SQLite (ALTER TABLE y su procedimiento de 12 pasos)"
limites: "ANBU 8 revisa y propone; no aplica migraciones. Una migración en producción o sobre la base de un usuario o cliente es nivel 1 y va con respaldo comprobado antes. Nunca se cambia una base a mano, fuera de una migración."
escaneo: "gedo-mazo/escaneos/construccion/database-migrations.md (primer escaneo del 2026-10-30; segundo escaneo de esta versión el 2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# Migraciones seguras

## Principios
1. **Todo cambio es una migración**, guardada en el repositorio; nunca un cambio a mano en una base en uso.
2. **Solo hacia adelante una vez entregada:** para deshacer, otra migración nueva.
3. **Esquema y datos por separado:** no se mezclan en la misma migración.
4. **Probada con datos del tamaño real:** lo que tarda un segundo con 100 filas puede bloquear con un millón.
5. **Una migración entregada no se edita.**

## Lista antes de aplicar
- [ ] Tiene su camino de vuelta, o dice que no se puede deshacer y por qué.
- [ ] No bloquea una tabla grande (en PostgreSQL, índices con `CONCURRENTLY`).
- [ ] Columna nueva con valor por defecto o que acepta vacío; nunca `NOT NULL` sin valor en una tabla con datos.
- [ ] El llenado de datos va en una migración aparte.
- [ ] Se probó sobre una copia de los datos reales (sin datos de clientes en un servicio de IA sin permiso).
- [ ] Hay respaldo comprobado y plan escrito para volver atrás.

## Cuando la app no puede pararse: ampliar, migrar, recortar
1. **Ampliar:** columna o tabla nueva (que acepta vacío); la app escribe en la vieja y en la nueva; se llenan los datos viejos.
2. **Migrar:** la app lee de la nueva y sigue escribiendo en las dos; se comprueba que coinciden.
3. **Recortar:** la app usa solo la nueva; en otra entrega, se borra la vieja.
Se quita primero el código que usa la columna y **después** la columna.

## SQLite
- La versión de la base en `PRAGMA user_version` y las migraciones numeradas que faltan se aplican al abrir (ver `construccion:sqlite-patterns`).
- `ALTER TABLE` de SQLite hace poco: para cambiar el tipo o quitar restricciones se crea la tabla nueva, se copian los datos, se borra la vieja y se renombra, todo en una transacción con las claves foráneas comprobadas al final.
- En una app de escritorio la migración corre en la PC del usuario: respaldo antes, y si falla, la app no abre la base a medias: avisa con un mensaje claro.

## PostgreSQL
- Índices en tablas con datos: `CREATE INDEX CONCURRENTLY` (fuera de una transacción).
- Renombrar una columna sin parar la app: ampliar, migrar y recortar, no `RENAME` directo.
- Llenados grandes por lotes, no en una sola transacción enorme.

## Lo que se señala

| Mal hábito | Por qué falla | Mejor |
|---|---|---|
| SQL a mano en producción | Sin rastro, no se puede repetir | Archivo de migración |
| Editar una migración entregada | Las bases quedan distintas | Migración nueva |
| `NOT NULL` sin valor por defecto | Bloquea y reescribe la tabla | Aceptar vacío, llenar, después la restricción |
| Esquema y datos juntos | Difícil de deshacer, transacción larga | Separados |
| Borrar la columna antes que el código | La app falla al no encontrarla | Primero el código, después la columna |

## Lo que se cambió del original y por qué
- Se quitaron los flujos de Prisma, Drizzle, Kysely, Django y golang-migrate: se consultan en la fuente cuando un proyecto los use (Prisma queda en `prisma-patterns`, por agregar).
- Se agregó SQLite en la PC del usuario, que es lo que necesita Reels Studio.
