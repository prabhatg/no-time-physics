#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 *-plan.sha256
for f in match width loop gates; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
python figure.py | diff -u width.svg -
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 15
test "$(grep -c ' sat$' gates.log)" = 8
for f in Cone Shared; do
  total=24
  if [[ $f == Shared ]]; then total=15; fi
  test "$(grep -c '^theorem ' "$f.lean")" = "$total"
  test "$(grep -c 'axioms' "$f.log")" = "$total"
  if grep -E 'sorryAx|ofReduceBool|warning|error:' "$f.log"; then exit 1; fi
  if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh "$f" | diff -u "$f.log" -
    echo "$f Lean recompiled"
  fi
done
echo '15 UNSAT and 8 SAT, 39 Lean declarations recorded'
