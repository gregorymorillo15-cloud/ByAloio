# Decisiones del proyecto

Las toma Gregory (o el cliente, en lo suyo). Añadir las nuevas al final.

Las decisiones de septiembre de 2026 tienen su nota completa en la bóveda de Obsidian (`Basket/MEmoria dle proyecto con obsidean/.../Decisiones/`, archivo histórico). Aquí se resumen, marcadas «reconstruido».

Formato:

```markdown
### D-0001 · AAAA-MM-DD · título corto
- **Contexto**: qué problema había.
- **Decisión**: qué se eligió y quién lo decidió.
- **Alternativas**: qué se descartó y por qué.
- **Consecuencias**: qué implica a futuro.
```

### D-0001 · 2026-10-28 · Método ALOIO v1 aplicado
- **Contexto**: J-ROD no tenía reglas para la IA, plan, bitácora ni comandos de sesión. Su memoria estaba repartida entre la bóveda de Obsidian, `CAMBIOS-2026-09-15.md` y la memoria privada de Claude Code.
- **Decisión**: Gregory aprobó aplicar el método ALOIO v1. La memoria pasa a `docs/bitacora/`; Obsidian y `CAMBIOS-2026-09-15.md` quedan como archivo histórico.
- **Alternativas**: seguir con Obsidian. Se descartó porque queda fuera del repositorio y Ego no puede leerlo.
- **Consecuencias**: las sesiones se abren con `/iniciar-sesion` y se cierran con `/cerrar-sesion`; `ESTADO.md` se mantiene al día.

### D-0002 · 2026-10-28 · Fase de expansión con plan por definir
- **Contexto**: la app está en uso y funciona. Quedan pendientes los deportes del lobby y el sistema de ALOIO en el VPS que el cliente ya compró.
- **Decisión**: Gregory decidió que el proyecto queda en «expansión, pendiente de definir el plan de implementación». La propuesta de fases del VPS del 2026-10-21 queda registrada, pero sin aprobar.
- **Alternativas**: arrancar ya por las fases 0 y 1 del VPS. Queda para cuando se defina el plan.
- **Consecuencias**: no se construye nada de la expansión hasta que el plan esté escrito y aprobado en `docs/PLAN.md`.

### D-0003 · 2026-10-28 · Unir la versión 2.3.1 a la rama principal
- **Contexto**: los arreglos de la 2.3.1 estaban en la rama `fix/rebotes-y-tarjetas-claras`, sin unir a `main`.
- **Decisión**: Gregory aprobó unirlos a `main` antes de aplicar el método, para que el estado refleje la versión que tiene el cliente.
- **Consecuencias**: `main` lleva la 2.3.1 y el método.

### D-0004 · 2026-10-28 · GSD retirado de la carpeta Basket
- **Contexto**: GSD se instaló el 2026-10-21 en `Basket/.claude`. El cerebro de ALOIO decidió quitarlo (D-0045).
- **Decisión**: se apartó a `~/.claude/backups/basket-gsd-retirado-20261028` y la configuración volvió a como estaba antes de instalarlo. Las skills se conservan.
- **Consecuencias**: no quedan órdenes ni ganchos de GSD en el proyecto. Si se quisiera recuperar, la copia está intacta.

### D-0005 · 2026-10-21 · Escalar J-ROD a un VPS (requisitos) · reconstruido
- **Contexto**: el cliente pierde datos si falla el disco y depende de que le envíen instaladores. Gregory quiere una web pública con estadísticas y directos.
- **Decisión**: Gregory fijó los requisitos: varias ligas bajo una organización, unos 20 partidos a la vez con un ordenador por partido, varios canales de YouTube, la app sigue funcionando sin internet y la nube como copia principal, actualizaciones automáticas. Gregory iba a comprar VPS y dominio ese día.
- **Alternativas**: depender de la nube para anotar. Se descartó porque los pabellones suelen tener mal internet.
- **Consecuencias**: hace falta cambiar la numeración local por códigos únicos antes de sincronizar. Plan pendiente (D-0002).

### D-0006 · 2026-09-21 · Datos fuera de AppData · reconstruido
- **Contexto**: un cliente perdió todos sus datos al limpiar temporales.
- **Decisión**: los datos pasan a `Documentos\J-ROD\datos`, con una migración que copia sin borrar el original.
- **Consecuencias**: limpiar temporales ya no borra torneos ni partidos.

### D-0007 · 2026-09-21 · Retirada del PWA · reconstruido
- **Contexto**: el service worker servía la versión vieja para siempre y rompía las actualizaciones del instalador y el overlay de OBS.
- **Decisión**: la app queda solo como programa de escritorio.
- **Consecuencias**: se quitó el modo de app web instalable.

### D-0008 · 2026-09-18 · Arquitectura modular con lobby · reconstruido
- **Contexto**: preparar la app para más deportes.
- **Decisión**: lobby de módulos en `/` con Basket, Fútbol, Volley y Softball; solo Basket está activo. Basket conserva sus rutas para no romper la dirección del overlay de OBS.
- **Alternativas**: poner el prefijo `/basket` a todas las rutas. Se descartó porque rompería el overlay en plena transmisión.
- **Consecuencias**: un deporte nuevo es una entrada en `src/modules/registry.ts` y su ruta.

### D-0009 · 2026-09-18 · La historia no se borra · reconstruido
- **Contexto**: borrar un evento arrastraba equipos y estadísticas.
- **Decisión**: Gregory decidió que borrar un evento, torneo o categoría elimina solo el andamiaje; equipos, jugadores y estadísticas se conservan (`src/db/hierarchy.ts`).
- **Consecuencias**: es regla del proyecto (`CLAUDE.md`, regla 5).

### D-0010 · 2026-09-18 · Respaldos completos · reconstruido
- **Contexto**: pérdida de datos del cliente.
- **Decisión**: sistema de respaldo `.jrod` completo, respaldo al cerrar y aviso cuando el puerto 3737 está ocupado.
- **Consecuencias**: todo cambio de formato debe leer los respaldos anteriores.

### D-0011 · 2026-04 · Sin servidor propio en la primera versión · reconstruido
- **Contexto**: un solo usuario por ordenador.
- **Decisión**: app que funciona sin internet, con base local y cálculo de estadísticas desde cero a partir de las jugadas.
- **Consecuencias**: la expansión al VPS (D-0005) cambia esta decisión para la parte web; la app de escritorio sigue funcionando sin internet.

### D-0012 · 2026-10-28 · Copia en aloio-historial en cada cierre de sesión
- **Contexto**: el método pide copiar las conversaciones al repositorio privado `aloio-historial`; el plan del VPS se perdió de vista por quedar solo en la memoria de la IA.
- **Decisión**: Gregory decidió que la copia se haga siempre, al cerrar cada sesión, no solo al cerrar fases. Se limpia con `scripts/limpiar-conversaciones.mjs` (mismas reglas que Egos Pixel Fund, pasadas a Node porque en esta PC no hay Python, más correos y teléfonos).
- **Consecuencias**: paso 10 de `/cerrar-sesion`. Primera copia hecha el 2026-10-28 (3 conversaciones).

### D-0013 · 2026-10-28 · Cliente del proyecto
- **Decisión**: Gregory confirmó que J-ROD es un proyecto de cliente. Cliente: Juan Alberto Rodríguez.
- **Consecuencias**: lleva hitos de cobro (por definir con el plan de la expansión) y no tiene «Ego J-ROD».
