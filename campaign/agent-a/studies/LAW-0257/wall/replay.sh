#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extension.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py lattice.cpp build.sh "$d"
(
 cd "$d"
 bash build.sh
 python test.py >data.log
 python extra.py >extra.log
 python check.py >check.log
)
for f in data.log extra.log check.log;do diff -q "$d/$f" "$f";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Stress.lean |diff -u Stress.log -
fi
test "$(grep -c axioms Stress.log)" -eq 13
if grep -E 'warning:|error:|sorryAx' Stress.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 5
test "$(grep -c ' sat$' check.log)" -eq 3
echo 'Verified twisted-boundary and biased 3D wall comparisons'
