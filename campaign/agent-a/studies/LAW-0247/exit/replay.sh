#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 attack.sha256 hot.sha256
if [[ "${1:-}" != "--skip-lean" ]]; then
 : "${MATHLIB_ROOT:?supply built mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean -j2 Exit.lean | diff -u Exit.log -
fi
python check.py | diff -u check.log -
for f in gate vary closure hot; do python "$f.py" | python compare.py "$f.log"; done
echo "Finite exit checks passed ${1:-including Lean}"
