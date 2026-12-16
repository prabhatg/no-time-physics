#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 followup.sha256 annulus.sha256 closure.sha256 review-plan.sha256
lean --version
lean Transfer.lean |diff -u Transfer.log -
lean Dipole.lean |diff -u Dipole.log -
test "$(grep -c "depends on axioms" Dipole.log)" -eq 6
if grep -E "sorryAx|error:" Dipole.log; then exit 1; fi
test "$(grep -c 'depends on axioms' Transfer.log)" -eq 12
if grep -E 'sorryAx|error:' Transfer.log; then exit 1; fi
for i in spectra order annulus check review; do python "$i.py" |diff -u "$i.log" -; echo "Verified $i"; done
python figure.py | diff -u figure.svg -
for i in route markers leak vacuum; do bash "$i/replay.sh"; done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0228 replay passed"
