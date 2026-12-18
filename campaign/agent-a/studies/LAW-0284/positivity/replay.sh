#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 mirror.sha256
python -B audit.py |diff -u audit.log -
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Mirror |diff -u Mirror.log -;fi
echo 'Class powers, saturation, separated reflection witness and finite margin passed'
