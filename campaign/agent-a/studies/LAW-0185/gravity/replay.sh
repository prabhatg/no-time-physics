#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=..
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum --quiet -c freeze.sha256
lean Intervals.lean |diff -u Intervals.log -
for name in checks forecast derive lattice;do python -B "$name.py" |diff -u "$name.log" -;done
bash stats.sh "$tmp" >"$tmp/hist"
(cd "$tmp";sha256sum --quiet -c -) <hist.sha256
python -B estimate.py "$tmp/hist" "$tmp/sample" |diff -u estimate.log -
diff -u samples.dat "$tmp/sample"
echo 'Verified BDG flat and curvature probes'
