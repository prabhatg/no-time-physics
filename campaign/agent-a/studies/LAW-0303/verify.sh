#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 inputs.sha256 forecast.sha256 *-plan.sha256
python figure.py | diff -u check.svg -
for f in inverse certify curved mirror state gates; do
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
test "$(grep -c '^theorem ' Inverse.lean)" = 25
test "$(grep -c 'axioms' Inverse.log)" = 25
if grep -E 'sorryAx|ofReduceBool|warning|error:' Inverse.log; then exit 1; fi
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh | diff -u Inverse.log -
  echo 'Lean recompiled'
fi
python histories.py inputs | diff -u histories.log -
echo 'All 3072 frozen histories scored'
echo '25 Lean declarations recorded, 17 UNSAT and 9 SAT'
