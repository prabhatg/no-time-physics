#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?Set MATHLIB_ROOT to the initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 relativistic.sha256 schur-plan.sha256 discrete.sha256
for f in Stability Connection EFT Ultraviolet; do lean "$f.lean" | diff -u "$f.log" -;done
for f in identities schurcheck guards model schur discrete filter probes; do python "$f.py" | diff -u "$f.log" -;done
python figure.py | diff -u figure.svg -
echo "Verified real integral, limit and response proofs, exact source checks, spectral and binding certificates"
for m in gravity charge decay records bath color; do bash "$m/replay.sh";done
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0210 replay passed"
