#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 *-plan.sha256
python figure.py | diff -u comparison.svg -
for f in spectrum winding signed curved alternatives finite overlap gates; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
test "$(grep -c ' unsat$' gates.log)" = 17
test "$(grep -c ' sat$' gates.log)" = 9
test "$(ls smt/*.smt2 | wc -l)" = 26
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c '^theorem ' Links.lean)" = 25
test "$(grep -c 'axioms' Links.log)" = 25
if grep -E 'sorryAx|ofReduceBool|warning|error:' Links.log; then exit 1; fi
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh | diff -u Links.log -
  echo 'Lean recompiled'
fi
here="$PWD"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
g++ -std=c++17 -O3 -march=native -fPIC -shared links.cpp -o "$dir/order.so"
cd "$dir"
python "$here/paths.py" "$dir/order.so"
for m in 128 512 2048; do
  for name in paths signed; do cmp "$here/$name$m.txt" "$name$m.txt"; done
done
echo '768 paired diamonds and 768 separate spatial trials verified'
echo '17 UNSAT 9 SAT 25 Lean declarations recorded'
