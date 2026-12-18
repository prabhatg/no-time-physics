#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extra.sha256
python observer.py |diff -u observer.log -
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Reading |diff -u Reading.log -;fi
echo 'Wilson clock and flux ruler, thermal modular scale and aliases passed'
