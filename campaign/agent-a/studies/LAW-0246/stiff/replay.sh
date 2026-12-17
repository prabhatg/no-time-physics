#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c protocol.sha256
if [[ "${1:-}" != "--skip-lean" ]]; then
 : "${MATHLIB_ROOT:?supply built Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 lean -j2 Stiff.lean |diff -u Stiff.log -
fi
python algebra.py |diff -u algebra.log -
python decay.py |python numeric.py decay.log
python pulse.py |python numeric.py pulse.log
echo 'Verified kination controls and tensor transfer'
