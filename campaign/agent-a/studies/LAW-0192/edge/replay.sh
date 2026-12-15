#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 extra.sha256 variance.sha256
lean Edge.lean |diff -u lean.log -
python smt.py |diff -u smt.log -
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
src=$PWD
(cd "$w";python "$src/build.py" >build.log)
diff -u build.log "$w/build.log"
diff -u data.csv "$w/data.csv"
python verify.py |diff -u verify.log -
echo 'Dressed edge and relative-source tests verified'
