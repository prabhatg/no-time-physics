#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" == --skip-lean ]]; then
  echo "Singlet skipping Lean"
else
  : "${MATHLIB_ROOT:?require Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Portal.lean | diff -u Portal.log -
fi
python exact.py | diff -u exact.log -
for t in pulse gw; do
  python "$t.py" | python ../numeric.py "$t.log"
done
echo "Singlet checks complete"
