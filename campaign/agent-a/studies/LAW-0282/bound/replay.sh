#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Tree |diff -u Tree.log -;fi
python -B check.py |diff -u check.log -
echo 'Mixed-coupling clustering majorant and shared-link controls passed'
