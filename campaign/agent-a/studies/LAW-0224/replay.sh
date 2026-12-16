#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 bound.sha256 extensions.sha256
lean --version
lean Flux.lean | diff -u Flux.log -
test "$(grep -c 'depends on axioms' Flux.log)" -eq 14
if grep -E 'sorryAx|error:' Flux.log; then exit 1; fi
echo "14 Lean statements checked"
for p in checks score instruments bound; do python "$p.py" | diff -u "$p.log" -; done
python score.py grid | diff -u scores.csv -
python instruments.py raw | diff -q draws.csv -
python figure.py | diff -u figure.svg -
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0224 passed algebra, Z3, Arb, 20 designs, sign trials, clock and arm controls, upper bounds and figure"
