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

# Método ALOIO: el cerebro de la empresa, al día (D-0079).
bash "$ROOT/scripts/cerebro.sh" leer 2>/dev/null || true

echo "=== Sigue /iniciar-sesion antes de escribir código. Todo a Gregory, en español. ==="
exit 0
