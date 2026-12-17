#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean -j4 Proofs.lean |diff -u Proofs.log -
  echo 'Verified 19 Lean results on stress, pressure and large load'
fi
test "$(grep -c 'depends on axioms' Proofs.log)" -eq 19
if grep -E 'sorryAx|error:|warning:' Proofs.log; then exit 1; fi
