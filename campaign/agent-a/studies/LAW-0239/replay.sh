#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 review514.sha256 monitor.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 lean Volume.lean | diff -u Volume.log -
fi
test "$(grep -h 'depends on axioms' Volume.log fields/Matter.log repairsky/Sky.log|wc -l)" -eq 23
if grep -E 'sorryAx|error:|warning:' Volume.log fields/Matter.log repairsky/Sky.log;then exit 1;fi
python compare.py test
for f in physics switch;do python "$f.py"|diff -u "$f.log" -; echo "Verified $f"; done
(cd lab; python fit.py | python ../compare.py fit.log)
echo 'Verified conditional 95-run torque fits and gain priors'
for d in fields sky repairsky star vacuum counts;do bash "$d/replay.sh" "$@";done
python figure.py | diff -u figure.svg -
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 52
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 21
echo "LAW-0239 replay passed ${1:-including Lean}"
