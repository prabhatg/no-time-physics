#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sed 's/  bath.py$/  bath.original/' freeze.sha256 |sha256sum --quiet -c -
sha256sum --quiet -c path.sha256
python kernel.py |diff -u kernel.log -
python interval.py |diff -u interval.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Kernel.lean |diff -u Kernel.log -
fi
test "$(grep -c axioms Kernel.log)" -eq 13
test "$(grep -c ' unsat$' kernel.log)" -eq 5
test "$(grep -c ' sat$' kernel.log)" -eq 3
echo 'Axial response and fluctuation tests passed'
