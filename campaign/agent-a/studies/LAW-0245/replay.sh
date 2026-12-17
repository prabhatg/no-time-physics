#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 tube.sha256 sweep.sha256 rival-plan.sha256 barrier.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 lean -j2 Barrier.lean | diff -u Barrier.log -
 echo "Verified Barrier"
fi
for f in hot tube sweep checks shift independent exit; do
 python "$f.py" | python numeric.py "$f.log"
 echo "Verified $f"
done
python figure.py|diff -u figure.svg -
for f in regular iso qcd record spectrum; do bash "$f/replay.sh" "$@";done
test "$(grep -h 'axioms' *.log */*.log|wc -l)" -eq 53
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 39
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 15
echo "LAW-0245 replay passed ${1:-including Lean}"
