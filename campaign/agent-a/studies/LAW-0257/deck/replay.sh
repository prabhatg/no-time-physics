#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 refine.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py wave.cpp "$d"
(
 cd "$d"
 g++ -march=x86-64-v3 -O3 -ffp-contract=off -Wall -shared -fPIC -std=c++17 wave.cpp -o wave.so
 python score.py >score.log
 python integral.py >integral.log
 python check.py >check.log
)
for f in score.log samples.log integral.log check.log;do diff -q "$d/$f" "$f";done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Deck.lean |diff -u Deck.log -
fi
test "$(grep -c axioms Deck.log)" -eq 11
echo 'Triple statistics and pressure obstruction verified'
