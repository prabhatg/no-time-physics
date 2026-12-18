#!/usr/bin/env bash
# Compatibility replay for the unmodified, trusted LAW-0298 study.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "${1:-$here/../LAW-0298}"
cmp "$here/cone.py" cone.py
cmp "$here/cone.log" cone.log
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 *-plan.sha256
for f in quartet slab island edge field matter gates; do
  python "$f.py" | diff -u "$f.log" -
done
python cone.py | python "$here/compare.py" cone
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c ' unsat$' gates.log)" = 19
test "$(grep -c ' sat$' gates.log)" = 12
test "$(grep -c '^theorem ' Wall.lean)" = 41
test "$(grep -c 'axioms' Wall.log)" = 41
if grep -E 'sorryAx|ofReduceBool|warning|error:' Wall.log; then exit 1; fi
bash proof.sh Wall | diff -u Wall.log -
echo 'LAW-0298 compatibility replay passed including Lean'
