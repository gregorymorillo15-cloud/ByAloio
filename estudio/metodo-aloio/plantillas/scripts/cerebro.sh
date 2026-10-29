#!/usr/bin/env bash
# Método ALOIO · conexión de este proyecto con el cerebro de ALOIO (repositorio ByAloio).
#
#   bash scripts/cerebro.sh leer    → trae el cerebro al día y muestra lo esencial de la empresa
#                                     (lo llama solo el arranque de cada sesión).
#   bash scripts/cerebro.sh avisar  → copia el estado de este proyecto al cerebro, rama «estado-vivo»
#                                     (lo llama solo Git antes de cada subida a GitHub y el cierre de sesión).
#
# Usa las credenciales de Git que ya tiene la PC: no guarda llaves ni contraseñas.
# Nunca bloquea el trabajo: si algo falla, lo dice y sale bien.
# Si una copia parece tener una clave o una dirección de servidor, ese archivo NO se sube y se avisa.
set -uo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
URL="https://github.com/gregorymorillo15-cloud/ByAloio.git"
BASE="${ALOIO_DIR:-$HOME/.aloio}"
CEREBRO="$BASE/cerebro"      # copia de solo lectura del cerebro
VIVO="$BASE/cerebro-vivo"    # copia donde se escribe el estado en vivo de los proyectos
RAMA_VIVO="estado-vivo"
export GIT_LFS_SKIP_SMUDGE=1 # no bajar los modelos 3D del cerebro
export GIT_TERMINAL_PROMPT=0

origen="$(git -C "$ROOT" config --get remote.origin.url 2>/dev/null)"
NOMBRE="$(basename "${origen:-$ROOT}" .git | tr 'A-Z' 'a-z')"

# Lo que no puede salir del proyecto (claves, tokens, direcciones de servidores).
SECRETO='-----BEGIN [A-Z ]*PRIVATE KEY|(ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|[0-9]{8,10}:[A-Za-z0-9_-]{35}|://[^:/[:space:]]+:[^@[:space:]]+@|(PASSWORD|PASSWD|SECRET|TOKEN|API_KEY)[A-Z_]*[[:space:]]*[=:][[:space:]]*["'"'"']?[A-Za-z0-9+/_-]{8,}'
IP='(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}([^0-9.]|$)'
IP_PERMITIDA='(^|[^0-9.])(127\.0\.0\.1|0\.0\.0\.0|10\.[0-9]+\.[0-9]+\.[0-9]+|172\.(1[6-9]|2[0-9]|3[01])\.[0-9]+\.[0-9]+|192\.168\.[0-9]+\.[0-9]+)([^0-9.]|$)'

tiene_secreto() {
  grep -Eq -- "$SECRETO" "$1" && return 0
  grep -Eo -- "$IP" "$1" 2>/dev/null | grep -Evq -- "$IP_PERMITIDA" && return 0
  return 1
}

poner_al_dia() { # $1 carpeta, $2 rama
  if [ -d "$1/.git" ]; then
    git -C "$1" fetch -q --depth 1 origin "$2" 2>/dev/null && git -C "$1" reset -q --hard FETCH_HEAD 2>/dev/null
  else
    mkdir -p "$BASE" && git clone -q --depth 1 --single-branch -b "$2" "$URL" "$1" 2>/dev/null
  fi
}

leer() {
  poner_al_dia "$VIVO" "$RAMA_VIVO" || echo "AVISO: no se pudo traer el estado en vivo (¿sin internet?). Se usa la última copia."
  rama="main"; [ -f "$VIVO/RAMA-DEL-CEREBRO" ] && rama="$(tr -d '[:space:]' < "$VIVO/RAMA-DEL-CEREBRO")"
  poner_al_dia "$CEREBRO" "$rama" || echo "AVISO: no se pudo traer el cerebro (¿sin internet?). Se usa la última copia."
  [ -f "$CEREBRO/CLAUDE.md" ] || { echo "AVISO: no hay copia del cerebro todavía. Revisa el acceso a GitHub."; return 0; }

  fecha="$(git -C "$CEREBRO" log -1 --format='%cd' --date=format:'%Y-%m-%d %H:%M' 2>/dev/null)"
  echo "=== CEREBRO DE ALOIO (al día con GitHub; último cambio: $fecha) ==="
  echo "Copia completa del cerebro: $CEREBRO"
  echo "Regla: para todo lo que toque a la empresa (clientes, precios, marca, metas, prioridades, reglas, otros proyectos),"
  echo "consulta el cerebro antes de decidir: lee su mapa $CEREBRO/INDICE.md y abre solo lo que necesites. Si algo de aquí afecta a la empresa,"
  echo "anótalo en la sección «## Para el cerebro» de docs/bitacora/ESTADO.md; llega solo al cerebro al subir."
  echo "Al terminar cada tarea: guardar y subir a GitHub (así el cerebro se entera al momento)."
  echo "--- Próximos pasos de la empresa ---"
  sed -n '/^## Próximos pasos/,/^## /p' "$CEREBRO/docs/bitacora/ESTADO.md" 2>/dev/null | sed '1d;$d' | head -n 20
  echo "--- Últimas decisiones de la empresa ---"
  grep '^## D-' "$CEREBRO/docs/bitacora/DECISIONES.md" 2>/dev/null | tail -n 6
  if [ -f "$VIVO/proyectos/README.md" ]; then
    echo "--- Todos los proyectos, en vivo ---"
    sed -n '/^|/p' "$VIVO/proyectos/README.md"
  fi

  # Que cada subida a GitHub avise al cerebro sin que nadie lo pida.
  if [ -z "$(git -C "$ROOT" config --get core.hooksPath 2>/dev/null)" ]; then
    gancho="$(git -C "$ROOT" rev-parse --git-path hooks/pre-push 2>/dev/null)"
    case "$gancho" in /*|?:*) ;; *) gancho="$ROOT/$gancho" ;; esac
    if [ -n "$gancho" ] && [ ! -f "$gancho" ]; then
      printf '#!/usr/bin/env bash\n# Método ALOIO: avisa al cerebro antes de cada subida. Nunca bloquea la subida.\nbash "$(git rev-parse --show-toplevel)/scripts/cerebro.sh" avisar 2>/dev/null || true\nexit 0\n' > "$gancho"
      chmod +x "$gancho" 2>/dev/null
      echo "(Se activó el aviso automático al cerebro en cada subida de este proyecto.)"
    fi
  fi
  return 0
}

copiar() {
  dest="$VIVO/proyectos/$NOMBRE"
  rm -rf "$dest"; mkdir -p "$dest"
  b="$ROOT/docs/bitacora"
  for f in "$b/ESTADO.md" "$b/DECISIONES.md" "$b/ERRORES.md" "$b/historia.md" "$ROOT/docs/PLAN.md"; do
    [ -f "$f" ] && cp "$f" "$dest/"
  done
  ultima="$(ls -1 "$b/sesiones/"20*.md 2>/dev/null | sort | tail -1)"
  [ -n "$ultima" ] && cp "$ultima" "$dest/ultima-sesion.md"

  bloqueados=""
  for f in "$dest"/*.md; do
    [ -f "$f" ] || continue
    if tiene_secreto "$f"; then rm -f "$f"; bloqueados="$bloqueados $(basename "$f")"; fi
  done

  rama="$(git -C "$ROOT" rev-parse --abbrev-ref HEAD 2>/dev/null)"
  principal="$(git -C "$ROOT" symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null || echo origin/main)"
  git -C "$ROOT" fetch -q --prune origin '+refs/heads/*:refs/remotes/origin/*' 2>/dev/null  # ramas de GitHub al día antes de contarlas
  sin_unir="$(git -C "$ROOT" branch -r --no-merged "$principal" 2>/dev/null | grep -v -e dependabot -e HEAD | sed 's/^ *origin\///' | tr '\n' ' ')"
  sin_subir="$(git -C "$ROOT" rev-list --count @{u}..HEAD 2>/dev/null || echo "?")"
  {
    echo "# $NOMBRE · estado en vivo"
    echo
    echo "- **Último aviso:** $(date '+%Y-%m-%d %H:%M %z')"
    echo "- **Rama de trabajo:** $rama"
    echo "- **Último cambio:** $(git -C "$ROOT" log -1 --format='%h · %s · %cd' --date=format:'%Y-%m-%d %H:%M' 2>/dev/null)"
    echo "- **Cambios guardados que se estaban subiendo:** $sin_subir"
    echo "- **Ramas en GitHub sin unir a ${principal#origin/}:** ${sin_unir:-ninguna}"
    [ -n "$bloqueados" ] && echo "- **AVISO:** no se copiaron por parecer contener una clave o dirección de servidor:$bloqueados. Revisarlos en el proyecto."
  } > "$dest/vivo.md"

  # Índice de todos los proyectos.
  {
    echo "# Proyectos de ALOIO · estado en vivo"
    echo
    echo "Se rehace solo cada vez que un proyecto sube algo a GitHub (método ALOIO, D-0079). No editar a mano."
    echo
    echo "| Proyecto | Último aviso | Rama | Fase | Semáforo |"
    echo "| --- | --- | --- | --- | --- |"
    for d in "$VIVO/proyectos"/*/; do
      n="$(basename "$d")"; v="$d/vivo.md"; e="$d/ESTADO.md"
      [ -f "$v" ] || continue
      av="$(sed -n 's/^- \*\*Último aviso:\*\* //p' "$v" | cut -c1-16)"
      ra="$(sed -n 's/^- \*\*Rama de trabajo:\*\* //p' "$v")"
      fa="$(grep -m1 'Fase del ciclo' "$e" 2>/dev/null | sed 's/^[^:]*:\** *//' | cut -c1-90 | tr '|' '/')"
      se="$(grep -m1 'Semáforo' "$e" 2>/dev/null | sed 's/^[^:]*:\** *//' | cut -d. -f1 | cut -c1-60 | tr '|' '/')"
      echo "| $n | $av | $ra | ${fa:-?} | ${se:-?} |"
    done
  } > "$VIVO/proyectos/README.md"
}

avisar() {
  [ -f "$ROOT/docs/bitacora/ESTADO.md" ] || { echo "Sin docs/bitacora/ESTADO.md: nada que avisar."; return 0; }
  for intento in 1 2 3 4; do
    poner_al_dia "$VIVO" "$RAMA_VIVO" || { echo "AVISO: no se pudo conectar con el cerebro; se avisará en la próxima subida."; return 0; }
    copiar
    git -C "$VIVO" add -A proyectos
    if git -C "$VIVO" diff --cached --quiet; then echo "El cerebro ya tenía este estado de $NOMBRE."; return 0; fi
    git -C "$VIVO" commit -q -m "$NOMBRE: estado al $(date '+%Y-%m-%d %H:%M')" || return 0
    if git -C "$VIVO" push -q origin "HEAD:$RAMA_VIVO" 2>/dev/null; then
      echo "Cerebro avisado: estado de $NOMBRE al día."
      grep '^- \*\*AVISO' "$VIVO/proyectos/$NOMBRE/vivo.md" 2>/dev/null
      return 0
    fi
    sleep $((intento * 2))
  done
  echo "AVISO: no se pudo subir el estado al cerebro tras 4 intentos; se reintentará en la próxima subida."
  return 0
}

case "${1:-leer}" in
  leer) leer ;;
  avisar) avisar ;;
  *) echo "Uso: bash scripts/cerebro.sh [leer|avisar]" ;;
esac
exit 0
