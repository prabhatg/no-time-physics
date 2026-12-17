#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to built mathlib v4.19.0}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c freeze.sha256 dilation.sha256
lean Route.lean | diff -u Route.log -
python check.py | diff -u check.log -
echo "Verified null-route moment, action floors, compensating arm and signed stress envelope"
