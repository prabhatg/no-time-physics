#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 extension.sha256
lean Ball.lean |diff -u Ball.log -
test "$(wc -l <Ball.log)" -eq 8
if grep -Eq 'sorryAx|native|ofReduceBool' Ball.log;then exit 1;fi
python check.py |diff -u check.log -
echo 'VERIFIED two radii, ten frames and blind shear, 8 Lean, 7 Z3 exclusions and 2 controls'
