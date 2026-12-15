#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 extension.sha256
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
root=$PWD
lean Recoil.lean |diff -u Recoil.log -
python guard.py |diff -u guard.log -
(cd "$w"
 python "$root/read.py" original >original.log
 python "$root/read.py" >read.log
 python "$root/challenge.py" >challenge.log)
python compare.py "$w"

