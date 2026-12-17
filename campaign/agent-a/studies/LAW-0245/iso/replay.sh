#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 release.sha256
for f in audit release; do
  python "$f.py" |diff -u "$f.log" -
done
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Iso.lean |diff -u Iso.log -
fi
test "$(grep -c axioms Iso.log)" -eq 10
if grep -E 'sorryAx|error:|warning:' Iso.log;then exit 1;fi
echo 'Verified primordial directional response and ideal sudden release'
