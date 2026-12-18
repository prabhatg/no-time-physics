#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 *-plan.sha256
python compare.py alpha <alpha.log
python plot.py | diff -u levels.svg -
for f in leakage positive neutral ring quartet yuk gauge count gates; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 15
test "$(grep -c ' sat$' gates.log)" = 8
test "$(grep -c '^theorem ' Volume.lean)" = 25
test "$(grep -c 'axioms' Volume.log)" = 25
if grep -E 'sorryAx|ofReduceBool|warning|error:' Volume.log; then exit 1; fi
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh | diff -u Volume.log -
  echo 'Lean recompiled'
fi
for f in joint calibration window edge extended; do
  python "$f.py" | python compare.py "$f"
  echo "$f numerical check passed"
done
echo '15 UNSAT and 8 SAT, 25 Lean declarations recorded'
