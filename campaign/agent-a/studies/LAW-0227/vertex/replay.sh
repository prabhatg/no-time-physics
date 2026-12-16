#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${MATHLIB_ROOT:?set MATHLIB_ROOT to Mathlib v4.19.0}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c freeze.sha256 split.sha256
lean Split.lean | diff -u Split.log -
if grep -qE 'sorryAx|error:' Split.log; then exit 1; fi
python vertex.py | diff -u vertex.log -
echo 'Verified cross-port poles, split inequality, two hold-outs and finite disk bound'
