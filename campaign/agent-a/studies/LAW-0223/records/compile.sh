#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ -f "$MATHLIB_ROOT/.lake/build/lib/lean/Mathlib/Analysis/Analytic/Uniqueness.olean" ]]; then
    lean Past.lean
else
    # In a partial Mathlib cache, build the unmodified file under a temporary module name.
    cp "$MATHLIB_ROOT"/Mathlib/Analysis/Analytic/Uniqueness.lean "$tmp/IdentityLemma.lean"
    sed '1s/Mathlib.Analysis.Analytic.Uniqueness/IdentityLemma/' Past.lean > "$tmp/Past.lean"
    (cd "$tmp" && lean -o IdentityLemma.olean IdentityLemma.lean >&2 && LEAN_PATH="$tmp:$LEAN_PATH" lean Past.lean)
fi
