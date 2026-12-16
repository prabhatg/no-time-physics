#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
lean Pair.lean|diff -u lean.log -
for i in guards edge born spin;do python "$i.py"|diff -u "$i.log" -;done
python scores.py |diff -u scores.csv -
python boost.py|diff -u boost.csv -
python source.py|diff -u source.log -
python vertex.py|diff -u vertex.log -
echo 'Verified physical overlap branch edge, 286 projected poles, recoil, source and boost tests'
