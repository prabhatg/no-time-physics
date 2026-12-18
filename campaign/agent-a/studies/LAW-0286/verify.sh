#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 plan.sha256 tensor-plan.sha256 controls.sha256 late-plan.sha256 hopping-plan.sha256
python result.py | diff -u result.svg -
for f in tensor rival quartic radius late hopping packing;do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
python contact/check.py | diff -u contact/check.log -
echo 'contact witness passed'
for d in cross planes stress;do bash "$d/replay.sh" "$@";done
if [[ ${1:-} != --skip-lean ]]; then
  for f in Pair Wedge; do bash proof.sh "$f" |diff -u "$f.log" -; done
  echo 'Full Lean replay passed'
fi
test "$(grep -hE 'depends on axioms|does not depend on any axioms' *.log */*.log |wc -l)" = 49
if grep -E 'sorryAx|ofReduceBool|warning|error:' Pair.log Wedge.log stress/Star.log;then exit 1;fi
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" = 29
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" = 18
echo '49 Lean declarations recorded, 29 UNSAT and 18 SAT'
