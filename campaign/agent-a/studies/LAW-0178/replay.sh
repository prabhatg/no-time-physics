#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 extension.sha256 alternative.sha256 battery.sha256 identity.sha256 surface.sha256 thermo.sha256 transfer.sha256 joint.sha256 follow.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -a . "$tmp/run"
cd "$tmp/run"
lean --version
if grep -REn 'sorryAx|sorry|admit|^axiom ' --include='*.lean' --include='*.log' .; then exit 1; fi
for unit in Return Matched; do lean "$unit.lean" | diff -u "$unit.log" -; done
for test in stability flight covariance check budget clock vacuum surface echo rival joint controls; do
    python "$test.py" | diff -u "$test.log" -
    echo "VERIFIED $test"
done
if python first_joint.py > "$tmp/miss" 2>"$tmp/error"; then exit 1; fi
grep -qx 'AssertionError' "$tmp/error"
cmp "$tmp/miss" first_joint.log
for f in clock.tsv shutter*.tsv; do cmp "$src/$f" "$f"; done
for item in spectral energy range induction contact order; do bash "$item/replay.sh"; done
python figure.py
cmp "$src/scaling.svg" scaling.svg
echo 'VERIFIED joint tests, including preserved negative controls'
