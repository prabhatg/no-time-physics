#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extra.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py "$d"
(cd "$d"; g++ -std=c++17 -O3 -Wall -ffp-contract=off -march=x86-64-v3 -fPIC -shared plane.cpp -o plane.so
for name in test transfer check;do python "$name.py" >"$name.log";done)
for name in test transfer check;do diff -q "$name.log" "$d/$name.log";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Ray.lean |diff -u Ray.log -
fi
test "$(grep -c 'depends on axioms' Ray.log)" -eq 9
if grep -E 'warning:|error:|sorryAx' Ray.log;then exit 1;fi
echo 'Raychaudhuri, shells and spectral forecast verified'
