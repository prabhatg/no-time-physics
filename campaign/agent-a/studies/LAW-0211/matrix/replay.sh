#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=..
: "${MATHLIB_ROOT:?set to initialized Mathlib 4.19.0 root}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c freeze.sha256 extension.sha256 shape.sha256
lean Probe.lean | diff -u lean.log -
for f in check slopes score uv chords; do python "$f.py" | diff -u "$f.log" -;done
echo 'Verified variational bound, BF realization and common spectral shape challenges'
