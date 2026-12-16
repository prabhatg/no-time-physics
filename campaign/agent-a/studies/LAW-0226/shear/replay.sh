#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${MATHLIB_ROOT:?set MATHLIB_ROOT to Mathlib v4.19.0}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c freeze.sha256 bound.sha256 phase.sha256
lean Spectral.lean | diff -u Spectral.log -
if grep -qE 'sorryAx|error:' Spectral.log; then exit 1; fi
for f in disperse contact screen phase;do python "$f.py" | diff -u "$f.log" -; done
echo 'Verified passive mixing, third momentum obstruction, thermal and electrical comparison, disk transfer'
