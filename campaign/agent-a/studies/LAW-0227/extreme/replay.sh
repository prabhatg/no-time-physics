#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${MATHLIB_ROOT:?set MATHLIB_ROOT to Mathlib v4.19.0}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c freeze.sha256
lean Atom.lean | diff -u Atom.log -
if grep -qE 'sorryAx|error:' Atom.log; then exit 1; fi
python extreme.py | diff -u extreme.log -
echo 'Verified single-atom extremum, three supporting lines, integral step, pole and early-zero counterexample'
