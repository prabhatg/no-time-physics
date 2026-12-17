#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
if [[ ${1:-} != --skip-lean ]]; then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Low.lean | diff -u lean.log -
fi
cd ../eos
for k in pivot tables; do
 PYTHONPATH=. python ../low/$k.py | diff -u ../low/$k.log -
done
echo "Low replay PASS ${1:-full}"
