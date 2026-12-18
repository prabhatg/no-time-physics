#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 design.sha256 extension.sha256 mixed-plan.sha256
python figure.py | diff -u reflection.svg -
for f in checks signed packing; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh Transfer | diff -u Transfer.log -
  echo 'Lean replay passed'
fi
test "$(grep -c 'depends on axioms' Transfer.log)" = 19
if grep -E 'sorryAx|ofReduceBool|warning|error' Transfer.log; then exit 1; fi
test "$(grep -c ' unsat$' checks.log)" = 15
test "$(grep -c ' sat$' checks.log)" = 7
echo '19 recorded Lean declarations, 15 UNSAT and 7 SAT production checks'
