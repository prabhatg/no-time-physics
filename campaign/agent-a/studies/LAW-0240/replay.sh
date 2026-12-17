#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 sharpen.sha256 closed.sha256
if [[ "${1:-}" == "--skip-lean" ]];then
 echo "PARTIAL replay. Skipping Lean compilation."
else
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean --version
 for f in Record early/Ledger middle/Ledger late/Ledger;do
  lean -j2 "$f.lean" | diff -u "$f.log" -
  echo "Verified $f"
 done
fi
test "$(grep -h 'axioms' Record.log */Ledger.log nuclear/Pair.log dark/Dark.log|wc -l)" -eq 65
python ledger.py |diff -u ledger.csv -
echo "Verified 44 indexed constraints"
for f in probe sharp heating closed scale; do
 python "$f.py" | python numeric.py "$f.log"
 echo "Verified $f"
done
(cd carry; python fit.py) | python verify239.py
for f in transfer fastest spectro switch;do
 (cd carry; python "$f.py") | diff -u "carry/$f.log" -
 echo "Verified LAW-0239 $f"
done
python figure.py|diff -u figure.svg -
for f in echo nuclear cosmos dark; do bash "$f/replay.sh" "$@";done
test "$(grep -hE ' unsat$' *.log */*.log|wc -l)" -eq 32
test "$(grep -hE ' sat$' *.log */*.log|wc -l)" -eq 18
echo "LAW-0240 replay passed ${1:-including Lean}"
