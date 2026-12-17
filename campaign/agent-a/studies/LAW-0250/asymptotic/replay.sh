#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" != --skip-lean ]]; then
  : "${MATHLIB_ROOT:?supply built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Endpoint.lean |diff -u Endpoint.log -
fi
test "$(grep -c axioms Endpoint.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Endpoint.log; then exit 1; fi
python verify.py |diff -u verify.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++17 -O3 tail.cpp -o "$d/tail"
"$d/tail" |diff -u tail.log -
echo 'Verified finite-start tail identity and Taylor controls'
