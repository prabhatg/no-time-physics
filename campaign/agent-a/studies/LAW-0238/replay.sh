#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 extra.sha256 bridge.sha256 review512.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 for f in Bridge Surface Order;do lean "$f.lean"|diff -u "$f.log" -;done
fi
test "$(grep -h 'depends on axioms' Bridge.log Surface.log Order.log early/Early.log polys/Proofs.log |wc -l)" -eq 49
if grep -E 'sorryAx|error:' Bridge.log Surface.log Order.log early/Early.log polys/Proofs.log;then exit 1;fi
for f in density bridge band site; do
 python "$f.py" | diff -u "$f.log" -
 echo "Verified $f"
done
for d in fluid cutoff records early range shares counts cosmo nuclear gauge polys;do bash "$d/replay.sh" "$@";done
python figure.py|diff -u figure.svg -
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 67
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 22
echo "LAW-0238 replay passed ${1:-including Lean}"
