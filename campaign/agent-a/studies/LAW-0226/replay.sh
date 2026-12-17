#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 methods.sha256 battery.sha256 extension.sha256 leak.sha256
lean --version
lean Angular.lean | diff -u Angular.log -
if grep -E 'sorryAx|error:' Angular.log; then exit 1; fi
test "$(grep -c 'depends on axioms' Angular.log)" -eq 16
echo '16 meter and offset Lean statements verified'
for p in grid evolution; do python "$p.py" | diff -u "$p.csv" -; done
for p in check leak; do python "$p.py" | diff -u "$p.log" -; done
python figure.py | diff -u figure.svg -
echo 'Verified finite designs, angular counterexample, work, energy shells, offset and controls'
for d in energy records markers inference shear content cosmos; do bash "$d/replay.sh"; done
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0226 replay passed'
