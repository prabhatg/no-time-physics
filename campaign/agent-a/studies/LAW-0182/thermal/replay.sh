#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 bulk.sha256 continuation.sha256
"${LEAN:-lean}" Thermal.lean | diff -u Thermal.log -
for f in film fermion direct guards bulk continuation bulkguards; do
  python -B "$f.py" | python -B compare.py "$f.log"
done
echo 'thermal reduction replayed including failed chi prediction'
