#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
cmpfile="$PWD/compare.py"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
cd "${1:-../LAW-0238}"
sha256sum --quiet -c MANIFEST.sha256
for item in range/torque shares/shares; do
  (cd "${item%/*}"; python "${item#*/}.py" | python "$cmpfile" "${item#*/}.log" old)
  echo "Verified LAW-0238 $item"
done
