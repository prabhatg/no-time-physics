#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum -c freeze.sha256 theory.sha256
lean Film.lean | diff -u Film.log -
python -B checks.py | diff -u checks.log -
python -B audit.py | diff -u audit.log -
python -B follow.py | diff -u follow.log -
echo 'Verified grounded-film gravity, heat and vacuum audit'
sha256sum -c masses.sha256 pairing.sha256
lean Mass.lean | diff -u Mass.log -
for name in masses pairing massguards; do
    python -B "$name.py" | diff -u "$name.log" -
done
echo 'Verified Agent B extensions for mass, lapse and pressure'
