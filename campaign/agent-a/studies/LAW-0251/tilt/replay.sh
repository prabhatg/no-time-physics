#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extra.sha256
if [[ "${1:-}" != --skip-lean ]]; then
  : "${MATHLIB_ROOT:?set MATHLIB_ROOT to a built Mathlib 4.19 checkout}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Wave.lean |diff -u Wave.log -
fi
test "$(grep -c axioms Wave.log)" -eq 5
if grep -E 'warning:|error:|sorryAx' Wave.log;then exit 1;fi
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -O3 -ffp-contract=off -std=c++17 -shared -fPIC tilt.cpp -o "$d/tilt.so"
python run.py "$d/tilt.so" |diff -q waves.log -
python check.py |diff -u check.log -
test "$(grep -c ' unsat$' check.log)" -eq 3
test "$(grep -c ' sat$' check.log)" -eq 2
echo 'Verified signed thermal interference, four pressure curves and 82,944 angular exclusions.'
