#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
: "${MATHLIB_ROOT:?Set MATHLIB_ROOT to the initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c freeze.sha256 follow.sha256 eraser.sha256 line.sha256
lean Exchange.lean | diff -u lean.log -
for x in formal marker linewidth; do python "$x.py" | diff -u "$x.log" -;done
python panel.py |diff -u shots.csv -
python check.py |sed 's/ *$//' |diff -u check.log -
for x in risk eraser; do python "$x.py" |diff -u "$x.log" -;done
echo "Verified exchange timing, arm, marked controls and conditional risk"
