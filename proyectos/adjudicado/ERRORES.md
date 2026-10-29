# Bitácora de errores

Cada error resuelto se anota **en el momento**, con su causa raíz. Leer las lecciones activas al iniciar cada sesión.

Los errores del 2026-09-22 al 2026-10-13 están en [`VITACORA_ERRORES.md`](../../VITACORA_ERRORES.md), que queda como historial. Si un síntoma nuevo se parece a uno viejo, buscarlo ahí primero.

## Lecciones activas
_Causas que se han repetido 2 o más veces._

- **Fechas y hora de RD.** Nunca sacar «el día de hoy» con `toISOString()` ni leer una fecha sin zona con `new Date(texto)`: todo se cuenta en hora de RD (UTC-4), y las pruebas corren en UTC para que el error salga en local. Pasó en el lector de la DGCP y en las pruebas del archivo documental (`VITACORA_ERRORES.md`, 2026-09-23 y 2026-09-26).
- **Instalar paquetes en el monorepo.** Siempre desde la raíz con `npm install -w <workspace>`, nunca desde `apps/*` ni `packages/*`, y comprobar después con `npm pkg get dependencies devDependencies -w <workspace>` que quedó guardado. Pasó dos veces el 2026-09-22.
- **Servidor de desarrollo con código viejo.** Después de tocar `packages/shared-types`, un `package.json`, `app.module.ts` o un controlador nuevo, reiniciar el servidor de desarrollo y comprobar la ruta con `curl` antes de probar la web. Para apagar el backend, primero el vigilante (`node --watch`) y luego el puerto. Pasó cuatro veces (2026-09-23 y 2026-10-01).
- **Un entorno distinto del CI.** Antes de culpar al código, reproducir lo que hace `.github/workflows/ci.yml`: orden de compilación (Prisma → `shared-types` → resto) y programas instalados (LibreOffice, Ghostscript). Nunca silenciar TypeScript ni desactivar pruebas para que algo pase. Pasó en Vercel (2026-09-30) y en el contenedor de la nube (2026-10-13).
- **Cambios en el esquema de la base.** Orden fijo: generar la migración → `npx prisma generate` → `bd:preparar` → `bd:preparar:pruebas`. Si la migración agrega valores a un enum y los usa, partirla en dos. Tras un comando interrumpido, revisar `git diff prisma/schema.prisma` antes de repetirlo. Pasó tres veces el 2026-09-24.

## Errores abiertos

- **Dos pruebas que fallan solo en el contenedor de la nube** (el tope de memoria de un hilo en `pdf-utils.spec.ts` y la hora de RD con otro tipo de espacio en la web). Pasan en el CI y en local. Conocidas desde el 2026-10-13; no son regresiones.

## Historial

<!-- Añadir entradas nuevas arriba. Siguiente id: E-0002 -->

### E-0001 · 2026-10-28 · abierto
- **Síntoma**: en la PC Windows de Gregory fallan 30 pruebas unitarias del backend: Word y PDF de los documentos, oferta en un solo PDF, oferta firmada, conversor de plantillas, Ghostscript y `pdf-utils`. También fallan 2 pruebas completas del pliego (un pliego en Word convertido a PDF). Las otras 1.792 unitarias y 69 completas pasan.
- **Contexto**: comprobación del método ALOIO v1 (cambio de nombre a «Ego Adjudicado»).
- **Causa raíz**: esta PC no tiene LibreOffice ni Ghostscript, que el CI sí instala (`.github/workflows/ci.yml`). Se comprobó apartando los cambios (`git stash`): fallan las mismas 30 sin ellos, así que no es una regresión.
- **Arreglo**: ninguno todavía. Además, la base local de pruebas estaba vacía y se preparó con `npm run bd:preparar:pruebas`. PostgreSQL y Memurai están en `~/.local` y no arrancan solos: `pg_ctl -D ~/.local/pgsql-data start` y `memurai.exe memurai-local.conf`.
- **Lección**: en una PC nueva, antes de correr las pruebas, instalar lo mismo que el CI. Para cerrar este error: instalar LibreOffice y Ghostscript en Windows y repetir la corrida, siguiendo antes la regla de oro de fallos conocidos.

<!--
### E-0001 · AAAA-MM-DD · resuelto | abierto
- **Síntoma**: qué se vio.
- **Contexto**: qué se estaba haciendo.
- **Causa raíz**: por qué pasó de verdad.
- **Arreglo**: qué se cambió.
- **Lección**: qué hacer distinto la próxima vez.
-->
