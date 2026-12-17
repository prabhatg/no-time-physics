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
 lean Moving.lean |diff -u Moving.log -
fi
test "$(grep -c axioms Moving.log)" -eq 15
if grep -E 'sorryAx|error:' Moving.log;then exit 1;fi
for f in local explore exact scales; do
 python "$f.py" | diff -u "$f.log" -
 echo "Verified $f"
done
for d in adm exterior records condensate lab;do bash "$d/replay.sh";done
python figure.py|diff -u figure.svg -
echo "LAW-0237 replay passed ${1:-including Lean}"
