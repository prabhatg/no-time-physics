#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 stream.sha256 extend.sha256 b.sha256 force.sha256 flow.sha256 ir.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
cp -a . "$tmp/study"
cd "$tmp/study"
lean --version
g++ --version |sed -n '1p'
if grep -REn 'sorryAx|sorry|admit|^axiom ' --include='*.lean' --include='*.log' .; then exit 1; fi
lean Ground.lean |diff -u Ground.log -
for p in wilson guards infrared; do python -B "$p.py" |diff -u "$p.log" -;echo "VERIFIED $p";done
for p in charge instruments gravity color thermal spectral field;do bash "$p/replay.sh";done
python -B plot.py
cmp "$src/tests.svg" tests.svg
if [[ ${1:-} = --regenerate || ! -d records ]];then
    bash numerics.sh "$tmp"
else
    python -B records.py extract "$tmp"
    # Regenerate the native fields, retaining recorded expensive fermion projections
    bash streams.sh "$tmp/s182" |diff -u streams.sha256 -
    sed '/^bash fermions.sh/d' long.sh |bash -s "$tmp/l182" |diff -u <(head -12 long.sha256) -
    sed '/^sed .*fermions.sh/d' target.sh |bash -s "$tmp/t182" |diff -u <(head -4 target.sha256) -
    for p in s:fermions l:long t:target b:bulk e:exact x:extra g:flow-digest;do
        (cd "$tmp/${p%:*}182";sha256sum --quiet -c "$src/${p#*:}.sha256")
    done
    python -B score.py "$tmp/s182" "$tmp/l182" |diff -u score.log -
    python -B phase.py "$tmp/b182" "$tmp/e182" "$tmp/t182" |diff -u phase.log -
    python -B force.py "$tmp/e182" "$tmp/x182" "$tmp/t182" |diff -u force.log -
    python -B bounds.py "$tmp/l182" "$tmp/t182" "$tmp/x182" |diff -u bounds.log -
    python -B flow.py "$tmp/g182" |diff -u flow.log -
    python -B records.py check "$tmp"
fi
echo 'VERIFIED LAW-0182'
