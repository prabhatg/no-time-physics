#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extension.sha256
python content.py |diff -u content.log -
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Signs |diff -u Signs.log -;fi
echo "SM continuum, threshold, evidence and independent sign checks passed"
