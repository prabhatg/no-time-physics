#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py response.cpp "$d"
(
 cd "$d"
 python advance.py
 g++ -march=x86-64-v3 -Wall -O3 -std=c++17 -ffp-contract=off -shared -fPIC response.cpp -o response.so
 python run.py >diff.log
 python check.py >check.log
)
for f in advance.h diff.log grid.log check.log;do diff -q "$d/$f" "$f";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Flux.lean |diff -u Flux.log -
fi
test "$(grep -c axioms Flux.log)" -eq 18
if grep -E 'warning:|error:|sorryAx' Flux.log;then exit 1;fi
echo 'Gauge and weighted pressure bounds verified'
