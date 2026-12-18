#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Odd |diff -u Odd.log -;fi
python -B odd.py |diff -u odd.log -
echo 'Mixed odd square and spectator phase projection passed'
