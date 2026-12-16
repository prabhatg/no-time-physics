#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
lean Stress.lean |diff -u lean.log -
for n in dec softdec heat transmission radial rounded;do python "$n.py"|diff -u "$n.csv" -;done
for n in limit peak actual guard;do python "$n.py"|diff -u "$n.log" -;done
echo 'Verified graded DEC mesh, registration, soft refinement exclusion, covariant heat and charge tests'
