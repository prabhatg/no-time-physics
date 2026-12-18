#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python scan.py |diff -u scan.log -
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Trace |diff -u Trace.log -;fi
echo 'Spectral gauge, gravity calibration and threshold catalogue passed'
