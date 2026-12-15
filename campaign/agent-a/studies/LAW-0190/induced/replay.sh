#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256 extension.sha256
lean Gauge.lean |diff -u Gauge.log -
python guard.py |diff -u guard.log -
g++ -O3 -ffp-contract=off -fcx-limited-range -std=c++17 -fPIC -shared jet.cpp -o "$w/lib.so"
for f in acoustic optical cell cross jet;do
 python "$f.py" "$w/lib.so" >"$w/$f"
 python compare.py "$f.log" "$w/$f"
done
echo 'Verified path determinant, optical block and on-shell gradients'
