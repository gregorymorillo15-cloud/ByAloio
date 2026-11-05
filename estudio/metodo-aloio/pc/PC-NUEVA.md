# Una PC nueva: cómo seguir trabajando en ALOIO

Para Gregory, paso a paso, uno a la vez. Las órdenes van en **PowerShell**, la terminal de VS Code (E-0024). Al terminar cada paso dice lo que debes ver; si ves otra cosa, para ahí y pregúntale al agente.

Escrita el 2026-11-05 (D-0180) con lo que tenía la PC de ese día. Versiones de referencia: Git 2.55, Node 24.21, uv 0.13.4, VS Code 1.145. Antes de instalar una versión distinta, la regla de oro: revisar sus fallos conocidos y decidir contigo (`~/.claude/CLAUDE.md`).

## Lo que nunca va a GitHub (tenerlo en tu respaldo antes de cambiar de PC)
Guárdalo en un gestor de contraseñas o en una memoria USB tuya, nunca en un repositorio ni en un chat:
- `C:\Users\<usuario>\.aloio\nvidia.key` y `omniroute-examinador.key`: las llaves del examinador de otro modelo (D-0173).
- `C:\Users\<usuario>\.ssh\egos_vps_ed25519` (y su `.pub`) y la entrada `egos-vps` de `C:\Users\<usuario>\.ssh\config`, con la dirección del servidor: para abrir el túnel de omniroute.
- La llave de GitHub de Ego, si la usas en esa PC (D-0155).
- `C:\Users\<usuario>\.aloio\agentes-aprobados.json` no hace falta: se vuelve a aprobar en el paso 8.

## Una sola vez en la PC nueva

1. **Programas.** Instala Git, Node (versión LTS), uv y VS Code, y en VS Code la extensión de Claude Code.
   - Debes ver: en PowerShell, `git --version`, `node -v` y `uv --version` responden con su número.
2. **Entrar a tus cuentas.** En VS Code, entra a Claude con tu cuenta. En PowerShell, `git config --global user.name "Gregory Morillo"` y `git config --global user.email "<tu correo de GitHub>"`; la primera vez que traigas un repositorio privado, GitHub te pedirá entrar en el navegador.
   - Debes ver: el panel de Claude Code abre una conversación.
3. **Traer el cerebro.** En PowerShell:
   `cd $HOME\Documents; mkdir GREGORY; cd GREGORY; git clone https://github.com/gregorymorillo15-cloud/ByAloio.git`
   - Debes ver: la carpeta `ByAloio` con `CLAUDE.md` e `INDICE.md` dentro.
4. **Tus reglas personales.** Copia tu `CLAUDE.md` personal (el de «háblame en español, tutéame, regla de oro antes de instalar») a `C:\Users\<usuario>\.claude\CLAUDE.md`. Ver «Respaldo pendiente» al final: hoy esa copia no está en el cerebro.
   - Debes ver: al abrir Claude Code y escribir «hola», responde en español y tuteando.
5. **Tus skills de siempre.** En Claude Code, agrega estos cinco catálogos y activa sus complementos (con `/plugin`): `obra/superpowers-marketplace` (Superpowers), `pbakaus/impeccable` (Impeccable), `nextlevelbuilder/ui-ux-pro-max-skill` (UI UX Pro Max), `Leonxlnx/taste-skill` (Taste) y `mksglu/context-mode` (Context Mode). En la configuración de Claude (`C:\Users\<usuario>\.claude\settings.json`), deja apagado el envío de datos de cada una: `SUPERPOWERS_DISABLE_TELEMETRY`, `IMPECCABLE_NO_TELEMETRY` y `DO_NOT_TRACK` en `1`; `CTX_FETCH_STRICT` también. Modelo por omisión: `opus`. Las skills que están en tu cuenta de claude.ai llegan solas.
   - Debes ver: al abrir una sesión, Claude dice que tiene «superpowers».
6. **Las llaves.** Copia desde tu respaldo las llaves del examinador a `C:\Users\<usuario>\.aloio\` y la del servidor a `C:\Users\<usuario>\.ssh\`, con su entrada `egos-vps` en `.ssh\config`.
   - Debes ver: al iniciar sesión en el cerebro, el arranque dice «NVIDIA directo: clave lista» y, con el túnel abierto, «omniroute: túnel abierto».
7. **Abrir el cerebro una vez.** Abre `ByAloio` en VS Code y escribe `/iniciar-sesion`. En el cerebro, el arranque se pone solo (su `.claude/settings.json` viene en el repositorio). Para el código de Ego: `cd central; uv sync --frozen` (baja sus herramientas de prueba; antes, la regla de oro si cambió alguna versión).
   - Debes ver: la tabla de proyectos y «Cerebro verificado» o sus avisos.
8. **Los agentes de ALOIO.** Sigue «Instalar los agentes del cerebro en una PC nueva» de `estudio/metodo-aloio/README.md`: copia de la carpeta del cerebro (`bash scripts/cerebro.sh leer` desde cualquier proyecto), el instalador `estudio/metodo-aloio/pc/aloio-agentes.mjs` a `C:\Users\<usuario>\.claude\hooks\`, su línea en `settings.json` y, con tu «sí», `node $HOME\.claude\hooks\aloio-agentes.mjs --aprobar`.
   - Debes ver: al abrir una sesión nueva, «Agentes de ALOIO disponibles en esta sesión: …» con los 15 de hoy.

## Seguir un proyecto que ya existe
9. Tráelo de GitHub (`git clone https://github.com/gregorymorillo15-cloud/<proyecto>.git` dentro de `GREGORY`), ábrelo en VS Code y escribe `/iniciar-sesion`. Su bitácora, su plan y su estado dicen dónde quedó; el arranque lo conecta con el cerebro.
   - Debes ver: el estado del proyecto y la propuesta de objetivo de la sesión.

## Empezar un trabajo nuevo
10. Etapa cero en Claude de la web (fases 0 a 5, `estudio/metodologia.md`); al terminarla nace el repositorio con el kit del método (este `README.md`) y desde ahí es igual que el paso 9. Los agentes ya están en la PC: no se instala nada por proyecto.

## Respaldo pendiente
Tu `CLAUDE.md` personal y tu `settings.json` de Claude viven solo en la PC de hoy. La copia al cerebro necesita tu «sí» (D-0180): sin llaves y sin tu nombre de usuario de Windows.
