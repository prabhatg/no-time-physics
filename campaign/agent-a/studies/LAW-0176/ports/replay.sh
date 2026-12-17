#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 calibration.sha256 work.sha256 echo.sha256 shot.sha256
lean Port.lean | diff -u Port.log -
test "$(wc -l <Port.log)" -eq 14
if grep -Eq 'sorryAx|ofReduceBool|native' Port.log;then exit 1;fi
for f in transport detector echo shot;do python "$f.py" |diff -u "$f.log" -;done
echo 'VERIFIED magnetic return, two-link count, flux records, 14 Lean reductions and Z3 8 exclusions + 3 controls'
