#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 extensions.sha256 prior-bound.sha256 emission.sha256 receiver.sha256 full.sha256 current.sha256 dirac.sha256 probes.sha256 flow.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
cp -a . "$tmp/study"
cd "$tmp/study"
lean --version
if grep -REn 'sorryAx|sorry|admit|^axiom ' --include='*.lean' --include='*.log' .; then exit 1; fi
lean Mobile.lean |diff -u Mobile.log -
lean Rotor.lean |diff -u Rotor.log -
for p in guards bound path modes shell diagonal current receiver polar grid probes cutoff flow; do
    python -B "$p.py" |diff -u "$p.log" -
    echo "VERIFIED $p"
done
python -B figure.py
cmp "$src/recoil.svg" recoil.svg
python -B speeds.py
cmp "$src/speed.svg" speed.svg
for p in band transport stress instruments flux source flight ladder thermal nonabelian; do bash "$p/replay.sh"; done
echo 'VERIFIED LAW-0180 full replay including negative controls'
