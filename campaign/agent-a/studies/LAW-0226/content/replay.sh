#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${MATHLIB_ROOT:?set MATHLIB_ROOT to Mathlib v4.19.0}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c freeze.sha256 gapped.sha256 uv.sha256
lean Content.lean | diff -u Content.log -
if grep -qE 'sorryAx|error:' Content.log; then exit 1; fi
python check.py | diff -u check.log -
echo 'Verified one-vector content, split masses, confinement proxy, running and UV failure'
