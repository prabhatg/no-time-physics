#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 rod-plan.sha256 closure-plan.sha256 B-plan.sha256 charge-plan.sha256
for f in ward boost action gates charge binding boxes; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log charge.log
done
test "$(grep -h ' unsat$' gates.log charge.log | wc -l)" = 23
test "$(grep -h ' sat$' gates.log charge.log | wc -l)" = 6
test "$(grep -h '^theorem ' Recoil.lean Boost.lean |wc -l)" = 37
test "$(grep -h 'depends on axioms' Recoil.log Boost.log |wc -l)" = 37
if grep -E 'sorryAx|ofReduceBool|warning|error:' Recoil.log Boost.log; then exit 1; fi
echo '23 UNSAT and 6 SAT, 37 Lean declarations recorded'
if [[ ${1:-} != --skip-lean ]]; then
  for f in Recoil Boost;do bash proof.sh "$f" | diff -u "$f.log" -; done
  echo 'Full Lean replay passed'
fi
