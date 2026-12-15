#!/bin/bash
set -euo pipefail
if [[ $# -gt 0 ]];then root=$(realpath "$1");fi
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
lean Tensor.lean |diff -u Tensor.log -
for name in checks ward slicing volume waves shifted insertion; do
    python -B "$name.py" |diff -u "$name.log" -
done
diff -u <(cut -d'|' -f1,3 waves.log) <(cut -d'|' -f1,3 shifted.log)
if [[ $# -gt 0 ]];then python -B insertion.py "$root" |diff -u compact.dat -;fi
echo 'Verified tensor, vacuum and gravity probes'
