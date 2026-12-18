#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Walk |diff -u Walk.log -;fi
python -B check.py |diff -u check.log -
echo 'Free walk, node multiplicities and principal spectral weights passed'
