#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp model.py evolve.cpp score.py "$d"
(cd "$d"
 g++ -O3 -Wall -std=c++17 -ffp-contract=off -shared -fPIC evolve.cpp -o evolve.so
 python model.py >models.log
 python score.py >score.log)
for f in models.log score.log samples.log spectra.log;do diff -q "$d/$f" "$f";done
echo '3D scalar and gauge response verified'
