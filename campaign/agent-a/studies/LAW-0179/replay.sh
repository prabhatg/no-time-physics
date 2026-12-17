#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 extra.sha256 junction.sha256 fixed.sha256 recoil.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
cp -a . "$tmp/study"
cd "$tmp/study"
lean --version
if grep -REn 'sorryAx|sorry|admit|^axiom ' --include='*.lean' --include='*.log' .; then exit 1; fi
bash vacuum/replay.sh > "$tmp/vacuum" &
vp=$!
bash profile/replay.sh > "$tmp/profile" &
pp=$!
lean Waves.lean |diff -u Waves.log -
for p in guards modal record exact mechanical aperture compact battery recoil; do
    python -B "$p.py" |diff -u "$p.log" -
    echo "VERIFIED $p"
done
python -B figure.py
cmp "$src/aperture.svg" aperture.svg
for p in ring ward color clocks heat; do bash "$p/replay.sh"; done
wait "$pp"
cat "$tmp/profile"
wait "$vp"
cat "$tmp/vacuum"
echo 'VERIFIED LAW-0179 full replay including negative controls'
