#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 block.sha256 link.sha256 review520.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 lean -j2 Cycle.lean | diff -u Cycle.log -
 echo "Verified Cycle"
fi
for f in sign cycle; do
 python "$f.py" | python numeric.py "$f.log"
 echo "Verified $f"
done
python figure.py|diff -u figure.svg -
(cd dark; python rest.py | python ../numeric.py rest.log)
echo "Verified rest release"
for f in echo cells clock gravity reset matter; do bash "$f/replay.sh" "$@";done
test "$(grep -h 'axioms' *.log */*.log|wc -l)" -eq 48
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 36
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 13
echo "LAW-0241 replay passed ${1:-including Lean}"
