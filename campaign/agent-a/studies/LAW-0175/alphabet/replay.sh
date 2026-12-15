#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
lean Phase.lean | diff -u Phase.log -
test "$(wc -l < Phase.log)" -eq 6
if grep -Eq 'sorryAx|ofReduceBool|native' Phase.log; then exit 1;fi
python audit.py |diff -u audit.log -
echo "VERIFIED 13 growing alphabets, 6 Lean reductions, Z3 7 exclusions + 1 witness"
