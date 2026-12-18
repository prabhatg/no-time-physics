#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 matter-plan.sha256 motion-plan.sha256 B-plan.sha256
for f in compact cutoff/block algebra gates boxes spectra rail; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 12
test "$(grep -c ' sat$' gates.log)" = 5
test "$(grep -c '^theorem ' Bridge.lean)" = 30
test "$(grep -c 'depends on axioms' Bridge.log)" = 30
if grep -E 'sorryAx|ofReduceBool|warning|error:' Bridge.log; then exit 1; fi
echo '12 UNSAT and 5 SAT, 30 Lean declarations recorded'
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh Bridge | diff -u Bridge.log -
  echo 'Full Lean replay passed'
fi
