#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Point |diff -u Point.log -;fi
python -B scan.py |diff -u scan.log -
if [[ -f ../d4.log ]];then python -B match.py |diff -u match.log -;fi
echo 'Point groups and rank probes passed'
