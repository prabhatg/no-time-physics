#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 gradual.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
for f in late bounds gradual; do
    python -Werror "$f.py" >"$d/$f.log"
    diff -u "$f.log" "$d/$f.log"
done
if [[ ${1:-} != --skip-lean ]]; then
    : "${MATHLIB_ROOT:?built Mathlib 4.19.0 required}"
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
    lean -j2 Heat.lean | diff -u Heat.log -
fi
echo "Late entropy and weak tests passed ${1:-including Lean}"
