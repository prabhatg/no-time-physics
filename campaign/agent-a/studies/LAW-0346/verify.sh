#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
test ! -f MANIFEST.sha256 || sha256sum --quiet -c MANIFEST.sha256
for script in *.py *.js; do
  echo "BEGIN346 $script"
  if [[ $script == *.py ]]; then python "$script"; else node "$script"; fi
  echo "END346 $script"
done
if [[ ${1:-} != --skip-lean ]]; then
  echo 'BEGIN346 Variation.lean'
  lean Variation.lean
  echo 'END346 Variation.lean'
fi
