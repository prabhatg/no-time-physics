#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 extension.sha256 review-plan.sha256
for f in stress winding thermal checks rank interaction vacuum/witness vacuum/paths vacuum/population; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" checks.log
done
test "$(grep -c ' unsat$' checks.log)" = 19
test "$(grep -c ' sat$' checks.log)" = 9
test "$(grep -c '^theorem ' Planes.lean)" = 29
test "$(grep -c 'depends on axioms' Planes.log)" = 29
if grep -E 'sorryAx|ofReduceBool|warning|error:' Planes.log; then exit 1; fi
echo '19 UNSAT and 9 SAT, 29 Lean declarations recorded'
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh Planes | diff -u Planes.log -
  echo 'Full Lean replay passed'
fi
