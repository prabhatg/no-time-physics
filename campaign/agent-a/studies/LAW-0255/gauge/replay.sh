#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extension.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py sim.cpp "$d"
(
 cd "$d"
 python advance.py
 g++ -march=x86-64-v3 -Wall -O3 -std=c++17 -ffp-contract=off -shared -fPIC sim.cpp -o sim.so
 python run.py >table.log
 python score.py >score.log
 python check.py >check.log
)
for f in advance.h table.log score.log locations.log paths.log check.log;do diff -q "$d/$f" "$f";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Return.lean |diff -u Return.log -
fi
test "$(grep -c axioms Return.log)" -eq 11
! grep -E 'warning:|error:|sorryAx' Return.log
echo 'Two-scale line response verified'
