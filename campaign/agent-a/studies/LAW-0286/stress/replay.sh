#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python star.py | diff -u star.log -
if [[ ${1:-} != --skip-lean ]]; then
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
    lean -j2 Star.lean | diff -u Star.log -
fi
echo "Local and periodic stress checks passed"
