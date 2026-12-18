#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B observer.py |diff -u observer.log -
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Observer |diff -u Observer.log -;fi
echo 'Isospectral pair, shell mixing, thermal-axis swaps, phase and twist records passed'
