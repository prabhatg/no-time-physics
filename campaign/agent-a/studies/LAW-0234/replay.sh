#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 added.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 for i in Flow;do lean "$i.lean" | diff -u "$i.log" -;done
fi
test "$(grep -h 'axioms' Flow.log|wc -l)" -eq 17
if grep -E 'sorryAx|error:' Flow.log;then exit 1;fi
for f in checks empty curvature taylor; do
 python "$f.py" | diff -u "$f.log" -
 echo "Verified $f"
done
temp=$(mktemp)
trap 'rm -f "$temp"' EXIT
python score.py "$temp" | diff -u score.log -
cmp "$temp" traces.csv
echo "Verified canonical transfer and density seeds"
python figure.py|diff -u figure.svg -
for d in auditflow epochs matter records rival stats;do bash "$d/replay.sh";done
echo "LAW-0234 replay passed ${1:-including Lean}"
