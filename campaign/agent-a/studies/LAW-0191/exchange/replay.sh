#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
root=$PWD
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256 extension.sha256
lean Exchange.lean | diff -u Exchange.log -
python guard.py | diff -u guard.log -
python gradients.py >"$w/gradients.log"
python ../compare.py gradients.log "$w/gradients.log"
(cd "$w"; python "$root/boost.py" >boost.log; python "$root/cost.py" >cost.log)
for f in finite.csv boost.log cost.log; do python ../compare.py "$f" "$w/$f"; done
echo "exchange OK"
