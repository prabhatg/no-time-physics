#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 review.sha256 tensor.sha256 extension.sha256 gain.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 for i in Echo Onset;do lean "$i.lean" | diff -u "$i.log" -;done
fi
test "$(grep -h 'depends on axioms' Echo.log Onset.log|wc -l)" -eq 14
if grep -E 'sorryAx|error:' Echo.log Onset.log;then exit 1;fi
for f in transfer bounds refine ex gain channel instrument tests; do
 python "$f.py" | diff -u "$f.log" -
 echo "Verified $f"
done
python figure.py|diff -u figure.svg -
for d in order stats cutoff sky rival cost;do bash "$d/replay.sh";done
echo "LAW-0231 replay passed ${1:-including Lean}"
