#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 rival.sha256
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python run.py | python ../compare.py run.log
echo 'Verified radiation, finite trace and expansion-matched rival'
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean Sky.lean | diff -u Sky.log -
  echo 'Verified five homogeneous implications'
fi
test "$(grep -c axioms Sky.log)" -eq 5
if grep -E 'sorryAx|error:' Sky.log; then exit 1; fi
