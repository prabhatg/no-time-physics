#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
lean Glue.lean |diff -u Glue.log -
test "$(wc -l < Glue.log)" -eq 8
if grep -Eq 'sorryAx|ofReduceBool|native' Glue.log; then exit 1;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp audit.py "$tmp/"
(cd "$tmp" && python audit.py >audit.log)
diff -u audit.log "$tmp/audit.log"
cmp extensions.dat "$tmp/extensions.dat"
echo 'VERIFIED 384 causal extensions, exact exchange, 8 Lean reductions, Z3 7 exclusions + 2 witnesses'
