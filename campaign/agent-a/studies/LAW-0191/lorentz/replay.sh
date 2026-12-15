#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
sha256sum -c extension.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
src=$PWD
lean Causal.lean > "$d/lean.log"
diff lean.log "$d/lean.log"
python3 exact.py > "$d/exact.log"
diff exact.log "$d/exact.log"
(
  cd "$d"
  python3 "$src/layers.py"
  python3 "$src/score.py"
  python3 "$src/noise.py"
)
python3 compare.py "$d"
