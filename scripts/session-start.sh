#!/usr/bin/env bash
# Método ALOIO v1 · gancho de arranque: carga la memoria del proyecto en Claude Code.
# Se ejecuta al iniciar, al reanudar, al limpiar y después de cada compactación.
# En Windows necesita Git Bash (viene con Git for Windows).
set -uo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
B="$ROOT/docs/bitacora"

echo "=== MEMORIA DEL PROYECTO (método ALOIO) ==="

if [ -f "$ROOT/REGULARIZAR-METODO-ALOIO.md" ]; then
  echo "AVISO: hay una actualización del método ALOIO pendiente (REGULARIZAR-METODO-ALOIO.md). Proponla a Gregory antes de otra cosa."
fi

if [ -f "$B/ESTADO.md" ]; then
  echo "--- ESTADO.md ---"
  cat "$B/ESTADO.md"
else
  echo "AVISO: falta docs/bitacora/ESTADO.md. Créalo antes de empezar."
fi

last="$(ls -1 "$B/sesiones/"20*.md 2>/dev/null | sort | tail -1)"
if [ -n "$last" ]; then
  echo "--- Última sesión: ${last#$ROOT/} ---"
  head -n 60 "$last"
fi

if [ -f "$B/ERRORES.md" ]; then
  echo "--- ERRORES.md (lecciones activas y abiertos) ---"
  sed -n '/^## Lecciones activas/,/^## Historial/p' "$B/ERRORES.md" | sed '$d'
fi

if git -C "$ROOT" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "--- git ---"
  git -C "$ROOT" log --oneline -5 2>/dev/null
  dirty="$(git -C "$ROOT" status --porcelain 2>/dev/null)"
  if [ -n "$dirty" ]; then
    echo "AVISO: hay cambios sin guardar (posible sesión anterior sin cerrar):"
    echo "$dirty" | head -n 20
  fi
  ahead="$(git -C "$ROOT" rev-list --count @{u}..HEAD 2>/dev/null || echo 0)"
  if [ "${ahead:-0}" != "0" ]; then
    echo "AVISO: hay $ahead cambios guardados que no se han subido a GitHub."
  fi
fi

# Estado en vivo de los proyectos (rama estado-vivo, la escriben solos los proyectos; D-0079).
if git -C "$ROOT" fetch -q origin estado-vivo 2>/dev/null; then
  echo "--- PROYECTOS EN VIVO (rama estado-vivo; para el detalle: git show origin/estado-vivo:proyectos/<proyecto>/ESTADO.md) ---"
  git -C "$ROOT" show origin/estado-vivo:proyectos/README.md 2>/dev/null | sed -n '/^|/p'
  for n in $(git -C "$ROOT" ls-tree --name-only origin/estado-vivo proyectos/ 2>/dev/null); do
    [ "$n" = "proyectos/README.md" ] && continue
    git -C "$ROOT" show "origin/estado-vivo:$n/vivo.md" 2>/dev/null | grep -E '^- \*\*(AVISO|Ramas en GitHub sin unir)' | grep -v 'ninguna' | sed "s#^#${n#proyectos/}: #"
    pc="$(git -C "$ROOT" show "origin/estado-vivo:$n/ESTADO.md" 2>/dev/null | sed -n '/^## Para el cerebro/,/^## /p' | sed '1d;$d' | grep -v '^[[:space:]]*$')"
    [ -n "$pc" ] && { echo "Para el cerebro, desde ${n#proyectos/} (incorporarlo y anotarlo en DECISIONES):"; echo "$pc"; }
  done
else
  echo "AVISO: no se pudo leer el estado en vivo de los proyectos (rama estado-vivo)."
fi

echo "--- Otros modelos (D-0173, D-0174) ---"
[ -f "$HOME/.aloio/nvidia.key" ] && echo "NVIDIA directo: clave lista." || echo "AVISO: falta la clave de NVIDIA en ~/.aloio/nvidia.key."
[ -f "$HOME/.aloio/omniroute-examinador.key" ] || echo "AVISO: falta la clave de omniroute en ~/.aloio/omniroute-examinador.key."
if timeout 2 bash -c '</dev/tcp/127.0.0.1/20128' 2>/dev/null; then
  echo "omniroute: túnel abierto."
else
  echo "omniroute: túnel cerrado. Antes de un examen o de la revisión doble, abrirlo en segundo plano: ssh -N -L 127.0.0.1:20128:127.0.0.1:20128 egos-vps"
fi

echo "--- Verificación del cerebro (D-0083) ---"
bash "$ROOT/scripts/verificar-cerebro.sh"

echo "=== Sigue /iniciar-sesion antes de escribir código. Todo a Gregory, en español. ==="
exit 0
