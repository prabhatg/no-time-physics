#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 amend.sha256 center.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 for i in Trace Bridge;do lean "$i.lean" | diff -u "$i.log" -;done
fi
test "$(grep -h 'depends on axioms' Trace.log Bridge.log|wc -l)" -eq 16
if grep -E 'sorryAx|error:' Trace.log Bridge.log;then exit 1;fi
for f in evolve witness core echo checks; do
 python "$f.py" | diff -u "$f.log" -
 echo "Verified $f"
done
python figure.py|diff -u figure.svg -
for d in free rival order poles slip band;do bash "$d/replay.sh";done
echo "LAW-0232 replay passed ${1:-including Lean}"
