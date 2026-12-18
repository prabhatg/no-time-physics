#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extended.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Ward |diff -u Ward.log -;fi
python classify.py|diff -u classify.log -
echo 'Hypercubic Ward rank, axis rival and nine-probe inversion passed'
