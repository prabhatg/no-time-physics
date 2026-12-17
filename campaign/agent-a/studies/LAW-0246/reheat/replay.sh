#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extension.sha256 extra.sha256
if [[ "${1:-}" != "--skip-lean" ]]; then
 : "${MATHLIB_ROOT:?supply built mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean -j2 Reheat.lean | diff -u Reheat.log -
fi
python check.py | diff -u check.log -
python decay.py | python compare.py decay.log
python shoot.py | python compare.py shoot.log
echo "Reheating checks passed ${1:-including Lean}"
