#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 *-plan.sha256
for f in levels drift escape quartic observables gates; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 14
test "$(grep -c ' sat$' gates.log)" = 9
test "$(grep -c '^theorem ' Atom.lean)" = 27
test "$(grep -c 'axioms' Atom.log)" = 27
if grep -E 'sorryAx|ofReduceBool|warning|error:' Atom.log; then exit 1; fi
echo '14 UNSAT and 9 SAT, 27 Lean declarations recorded'
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh | diff -u Atom.log -
  echo 'Full Lean replay passed'
fi
