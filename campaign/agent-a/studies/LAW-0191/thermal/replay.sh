#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
d="$(mktemp -d)"
trap 'rm -rf "$d"' EXIT
src="$PWD"
lean Thermal.lean > "$d/lean.log"
diff lean.log "$d/lean.log"
python3 guards.py > "$d/guards.log"
diff guards.log "$d/guards.log"
(
  cd "$d"
  for f in screen box slopes cost; do
    python3 "$src/$f.py" > "$f.log"
  done
)
python3 compare.py "$d"
