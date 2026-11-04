---
name: "construccion:sqlite-patterns"
description: "Cómo ANBU 8 (Revisor de base de datos) revisa una base SQLite que vive en la PC del usuario (la biblioteca de tomas de Reels Studio, la memoria de Ego): un solo dueño que escribe, claves foráneas encendidas, consultas con parámetros, transacciones cortas, modo WAL con espera, cambios de esquema numerados con user_version, búsqueda de texto con FTS5 y respaldo que no copia una base a medio escribir. Usar al diseñar o revisar cualquier archivo .db o .sqlite."
origen: "Propia de ALOIO STUDIOS (2026-11-03), escrita para ANBU 8 a pedido de Reels Studio porque las skills de su ficha son de PostgreSQL; toma el orden de revisión de postgres-patterns y database-migrations de ECC (v2.2.3, commit c05b2d66, MIT)"
licencia: "Propia de ALOIO STUDIOS; la parte tomada de ECC es MIT, Copyright (c) 2026 Affaan Mustafa (gedo-mazo/licencias/ECC.txt)"
fuentes: "Documentación oficial de SQLite (sqlite.org: PRAGMA foreign_keys, journal_mode=WAL, busy_timeout, user_version, integrity_check, FTS5, la API de respaldo y VACUUM INTO, «SQLite over a network»); módulo sqlite3 de la biblioteca estándar de Python (docs.python.org); docs/APP_SPEC.md de Reels Studio (biblioteca local con índice SQLite); central/ego/__main__.py (Ego usa sqlite3)"
limites: "ANBU 8 revisa y propone; no cambia el esquema ni corre migraciones sobre la base de un usuario o un cliente. Una migración sobre datos reales es nivel 1 y va con respaldo antes. Agregar una biblioteca de SQLite para Node o Electron (módulos nativos) es instalar: nivel 1 y regla de oro."
escaneo: "gedo-mazo/escaneos/construccion/sqlite-patterns.md (2026-11-03)"
allowed-tools: "Read, Grep, Glob, Bash"
---

# SQLite en la PC del usuario

SQLite es un solo archivo, sin servidor. Ideal para la biblioteca de tomas de Reels Studio (en `Documentos/ReelsStudio/Biblioteca`, según su especificación) y para Ego. Sus riesgos son otros que los de PostgreSQL: la base es del usuario, puede estar en una carpeta sincronizada y se respalda copiando.

## Quién la abre
- **Un solo dueño escribe.** Un solo lado abre y escribe la base, y los demás le piden los datos por el contrato. Dos procesos escribiendo a la vez traen bloqueos. Quién es el dueño lo dice el plan aprobado del proyecto: en Reels Studio, su plan la pone en el proceso principal (`footage/library.ts`); cambiarlo es una decisión de arquitectura (ANBU 2 y Kakashi).
- Abrirla desde Node o Electron necesita una biblioteca con módulo nativo: agregarla es instalar (nivel 1, regla de oro) y se dice. Desde Python, `sqlite3` ya viene con el lenguaje.
- No se pone la base en una carpeta de red. En OneDrive o Dropbox se avisa: la sincronización puede copiar el archivo a medio escribir.

## Al abrir la conexión (cada vez)
- `PRAGMA foreign_keys = ON;`: SQLite las trae **apagadas**; sin esto, las claves foráneas no protegen nada.
- `PRAGMA journal_mode = WAL;`: lectores y un escritor sin estorbarse.
- `PRAGMA busy_timeout = <milisegundos>;`: espera en vez de fallar al momento si la base está ocupada (el valor lo fija el proyecto).
- En Python: `with sqlite3.connect(ruta) as con:` maneja la transacción, pero **no cierra** la conexión; se cierra aparte o con `contextlib.closing`.

## Consultas
- **Siempre con parámetros** (`?` o `:nombre`); nunca texto armado con f-strings: un nombre de lugar con comilla («Sant'Angelo») rompe la consulta o abre una inyección.
- Escrituras de varias filas dentro de **una** transacción (`executemany`): mucho más rápido y todo o nada.
- Transacciones cortas: nunca esperar a la red, a la IA o a un render con una transacción abierta.
- Nada de `SELECT *` en el código: se nombran las columnas.

## Esquema
- `INTEGER PRIMARY KEY` para el identificador.
- `NOT NULL`, `CHECK` y `UNIQUE` donde el negocio lo exige (por ejemplo, `orientacion IN ('vertical','horizontal')`).
- Las tablas nuevas con `STRICT` cuando la versión de SQLite lo permita (desde la 3.37), para que no guarde texto en una columna de números.
- Fechas en texto ISO 8601 con zona (`2026-11-03T16:31:00-04:00`) o en segundos; una sola forma en toda la base.
- Índices en las columnas por las que se busca y en las claves foráneas.
- Búsqueda por etiquetas o texto libre (destino, ciudad, lugar): una tabla virtual **FTS5**, no `LIKE '%…%'` sobre miles de filas.

## Cambios de esquema (migraciones)
- Cada cambio es un archivo numerado (`001_crear_tomas.sql`, `002_agregar_licencia.sql`), guardado en el repositorio y que no se edita una vez entregado.
- La versión de la base se guarda en `PRAGMA user_version`; al abrir, se aplican en orden las que falten, cada una en su transacción.
- **Antes de migrar la base de un usuario, se respalda.**
- Una columna nueva lleva valor por defecto o acepta vacío. Para renombrar o quitar columnas en una base vieja, se crea la tabla nueva, se copian los datos y se cambia el nombre, en una transacción (ver `construccion:database-migrations`).

## Respaldo
- Copiar el archivo `.db` mientras la app escribe puede dar una copia dañada, y en modo WAL faltan los archivos `-wal` y `-shm`.
- Respaldo seguro: la API de respaldo (`con.backup(destino)` en Python) o `VACUUM INTO 'copia.db'`; o cerrar la app antes de copiar la carpeta.
- Comprobar la copia con `PRAGMA integrity_check;` (debe responder `ok`).

## Lo que se señala

| Gravedad | Qué |
|---|---|
| Crítico | Consulta armada con texto; base de un usuario migrada sin respaldo |
| Alto | `foreign_keys` apagado; dos procesos escribiendo; transacción abierta mientras se espera a la red o a un render |
| Alto | Respaldo copiando el archivo en uso |
| Medio | Sin índice en lo que se busca; `LIKE '%…%'` para buscar texto; fechas en varias formas |
| Medio | Conexión que no se cierra |

## Cómo se comprueba
- Las pruebas usan una base en una carpeta temporal (`tmp_path`) o en memoria (`:memory:`), nunca la del usuario.
- Una prueba abre una base vieja (versión anterior) y comprueba que la migración la deja en la versión nueva sin perder filas.
