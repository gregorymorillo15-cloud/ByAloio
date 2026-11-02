#!/usr/bin/env bash
# Comprueba que el cerebro está al día con todo (D-0083). Lo llama el arranque de cada sesión del cerebro.
#  1. Cada proyecto: lo último que el cerebro sabe (rama estado-vivo) es lo último que hay en GitHub.
#  2. El índice del cerebro (INDICE.md) refleja todos los documentos.
#  3. No hay cambios del cerebro sin guardar o sin subir.
#  4. Gedo Mazo pasa su revisión: cada skill con origen, licencia, fuentes, límites y escaneo, sin nombres repetidos.
#  5. El código de Ego (central/) pasa sus pruebas, ruff, mypy y la cobertura de los cálculos (D-0113, D-0157).
# Solo avisa; no cambia nada.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DUENO="https://github.com/gregorymorillo15-cloud"
avisos=0

git -C "$ROOT" fetch -q origin estado-vivo 2>/dev/null || { echo "AVISO: no se pudo leer el estado en vivo."; avisos=1; }
for d in $(git -C "$ROOT" ls-tree --name-only origin/estado-vivo proyectos/ 2>/dev/null); do
  [ "$d" = "proyectos/README.md" ] && continue
  p="${d#proyectos/}"
  vivo="$(git -C "$ROOT" show "origin/estado-vivo:$d/vivo.md" 2>/dev/null)"
  rama="$(printf '%s\n' "$vivo" | sed -n 's/^- \*\*Rama de trabajo:\*\* //p')"
  hash="$(printf '%s\n' "$vivo" | sed -n 's/^- \*\*Último cambio:\*\* \([0-9a-f]*\).*/\1/p')"
  remoto="$(git ls-remote "$DUENO/$p.git" "refs/heads/${rama:-main}" 2>/dev/null | cut -f1)"
  if [ -z "$remoto" ]; then echo "AVISO: no se pudo consultar $p en GitHub."; avisos=1
  elif [ -n "$hash" ] && [ "${remoto#"$hash"}" = "$remoto" ]; then
    echo "AVISO: $p tiene en GitHub cambios que el cerebro no tiene (se subieron sin pasar por el aviso). Pedir al proyecto: bash scripts/cerebro.sh avisar"; avisos=1
  fi
done

if command -v node >/dev/null 2>&1; then node "$ROOT/scripts/indice-cerebro.js" --revisar >/dev/null || { echo "AVISO: el índice del cerebro no está al día: node scripts/indice-cerebro.js"; avisos=1; }; fi
if command -v node >/dev/null 2>&1; then gedo="$(node "$ROOT/scripts/revisar-gedo-mazo.js")" || { echo "$gedo"; avisos=1; }; fi

if [ -f "$ROOT/central/pyproject.toml" ]; then
  if ! command -v uv >/dev/null 2>&1; then
    echo "AVISO: no está uv en esta máquina; no se revisó el código de Ego (central/)."; avisos=1
  elif [ ! -d "$ROOT/central/.venv" ]; then
    # Without its environment, uv would download packages; this check never installs anything.
    echo "AVISO: el código de Ego no tiene su entorno preparado; no se revisó. Prepararlo (baja paquetes): cd central && uv sync --frozen"; avisos=1
  else
    fallas=""
    (cd "$ROOT/central" && uv run --frozen --offline pytest -q >/dev/null 2>&1) || fallas="$fallas pruebas"
    (cd "$ROOT/central" && uv run --frozen --offline ruff check . >/dev/null 2>&1) || fallas="$fallas ruff"
    (cd "$ROOT/central" && uv run --frozen --offline ruff format --check . >/dev/null 2>&1) || fallas="$fallas formato"
    (cd "$ROOT/central" && uv run --frozen --offline mypy . >/dev/null 2>&1) || fallas="$fallas mypy"
    # Phase 2 plan, step 1: the calculation modules must keep 95 % coverage; only the ones that exist yet.
    calculos=""
    for m in plan status_file metrics traffic goals calc; do
      [ -f "$ROOT/central/ego/$m.py" ] && calculos="${calculos:+$calculos,}ego/$m.py"
    done
    if [ -n "$calculos" ]; then
      (cd "$ROOT/central" && uv run --frozen --offline coverage run -m pytest -q >/dev/null 2>&1 \
        && uv run --frozen --offline coverage report --fail-under=95 --include="$calculos" >/dev/null 2>&1) \
        || fallas="$fallas cobertura"
    fi
    [ -n "$fallas" ] && { echo "AVISO: el código de Ego no pasa sus revisiones:$fallas. Ver desde central/: uv run pytest, uv run ruff check ., uv run ruff format --check ., uv run mypy . y uv run coverage run -m pytest seguido de uv run coverage report"; avisos=1; }
  fi
fi

[ -n "$(git -C "$ROOT" status --porcelain 2>/dev/null)" ] && { echo "AVISO: el cerebro tiene cambios sin guardar."; avisos=1; }
sin_subir="$(git -C "$ROOT" rev-list --count @{u}..HEAD 2>/dev/null || echo 0)"
[ "${sin_subir:-0}" != "0" ] && { echo "AVISO: el cerebro tiene $sin_subir cambios sin subir a GitHub."; avisos=1; }

[ "$avisos" = 0 ] && echo "Cerebro verificado: los proyectos, el índice y GitHub están al día."
exit 0
