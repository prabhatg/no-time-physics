#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 flat.sha256
python cold.py |diff -u cold.log - &
pid=$!
python gates.py |diff -u gates.log -
python flat.py |diff -u flat.log -
if [[ ${1:-} != --skip-lean ]]; then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Angle.lean |diff -u Angle.log -
fi
wait "$pid"
echo "Verified misalignment and hilltop tests"
