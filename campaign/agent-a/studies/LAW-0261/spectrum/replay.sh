#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c plan.sha256 extension.sha256 thermal.sha256 window.sha256 coupling.sha256
for f in cut trace reach exact window; do python "$f.py" | diff -u "$f.log" -;done
if [[ ${1:-} != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Cut.lean |diff -u Cut.log -
fi
echo "Hard gluon check passed"
