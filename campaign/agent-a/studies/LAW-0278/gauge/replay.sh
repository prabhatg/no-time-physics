#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 order.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Vertex | diff -u Vertex.log -;fi
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Path |diff -u Path.log -;fi
python order.py |diff -u order.log -
python test.py |diff -u test.log -
echo 'Gauge vertex, resonant rival and recoil bounds passed'
