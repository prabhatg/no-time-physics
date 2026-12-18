#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 *-plan.sha256
for f in quartet bell scan two mix fourth order pole chiral x gates; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for f in cone alpha response; do
  python "$f.py" | python compare.py "$f"
  echo "$f passed numerical tolerance"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 18
test "$(grep -c ' sat$' gates.log)" = 9
for f in Window; do
  total=38
  test "$(grep -c '^theorem ' "$f.lean")" = "$total"
  test "$(grep -c 'axioms' "$f.log")" = "$total"
  if grep -E 'sorryAx|ofReduceBool|warning|error:' "$f.log"; then exit 1; fi
  if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh "$f" | diff -u "$f.log" -
    echo "$f Lean recompiled"
  fi
done
echo '18 UNSAT and 9 SAT, 38 Lean declarations recorded'
