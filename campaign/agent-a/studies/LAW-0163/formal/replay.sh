#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c design.sha256
lean Escape.lean | diff -u Escape.log -
test "$(wc -l < Escape.log)" -eq 14
! grep -Eq 'sorryAx|ofReduceBool|native' Escape.log
echo "VERIFIED 14 Lean statements for five kernels and projected determinant"
