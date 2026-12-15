#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 wave.sha256 affine.sha256
lean Maxwell.lean |diff -u Maxwell.log -
for n in algebra score moments affine;do python -B "$n.py" |diff -u "$n.log" -;done
if [[ ${1:-} == --full ]];then bash regen.sh;fi
echo 'Verified diamond Hessians'
