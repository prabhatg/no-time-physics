#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Power |diff -u Power.log -;fi
python -B crossed.py |diff -u crossed.log -
echo 'Saturation power, periodic signed packing and coherent Schur tests passed'
