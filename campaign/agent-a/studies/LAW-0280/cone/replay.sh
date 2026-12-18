#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Ratio | diff -u Ratio.log -;fi
python flow.py | diff -u flow.log -
echo 'Infrared damping, GW sign and cubic blind directions passed'
