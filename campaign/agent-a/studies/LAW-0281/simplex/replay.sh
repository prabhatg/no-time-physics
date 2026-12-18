#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extra.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Wedge |diff -u Wedge.log -;fi
python -B cell.py |diff -u cell.log -
echo 'Composite coframes, orientation, Spin(4), Grassmann saturation and Jacobian checks passed'
