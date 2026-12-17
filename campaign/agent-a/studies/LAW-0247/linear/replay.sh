#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
for testname in audit explore switch;do
  python "$testname.py" | python ../numeric.py "$testname.log"
done
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Witness.lean |diff -u Witness.log -
fi
test "$(grep -c 'axioms' Witness.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Witness.log;then exit 1;fi
echo 'Replayed fixed-radiation variation witness and monotone construction'
