#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 edge-plan.sha256 B-plan.sha256
for f in spectrum boxes direct edge readout bulk strip gates; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 17
test "$(grep -c ' sat$' gates.log)" = 9
test "$(grep -c '^theorem ' Cone.lean)" = 32
test "$(grep -c 'depends on axioms' Cone.log)" = 32
if grep -E 'sorryAx|ofReduceBool|warning|error:' Cone.log; then exit 1; fi
echo '17 UNSAT and 9 SAT, 32 Lean declarations recorded'
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh | diff -u Cone.log -
  echo 'Full Lean replay passed'
fi
