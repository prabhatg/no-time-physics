#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 transfer.sha256 sharpen.sha256 norm.sha256 phase.sha256 sector.sha256 twist.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
cp -a . "$tmp/study"
cd "$tmp/study"
lean --version
g++ --version |sed -n '1p'
if grep -REn 'sorryAx|sorry|admit|^axiom ' --include='*.lean' --include='*.log' .; then exit 1; fi
bash sample.sh >"$tmp/phase" &
sampler=$!
lean Face.lean |diff -u Face.log -
for p in guards square twist norm ritz strip hessian dispersion light;do
    python -B "$p.py" |diff -u "$p.log" -
    echo "VERIFIED $p"
done
for p in charge charging source instruments color thermal vacuum gravity;do bash "$p/replay.sh"; done
python -B plot.py
cmp "$src/tests.svg" tests.svg
wait "$sampler"
cat sample.log sector.log |diff -u - "$tmp/phase"
echo 'VERIFIED LAW-0181 phase, transfer and all controls'
