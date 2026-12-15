#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256
(cd audit; sha256sum -c design.sha256)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=$PWD
parent=$(realpath ../LAW-0182)
export PYTHONPATH="$parent"
(cd "$parent";sha256sum --quiet -c MANIFEST.sha256; python -B records.py extract "$tmp";
sed '/^sed .*fermions.sh/d' target.sh |bash -s "$tmp/t182" |diff -u <(head -4 target.sha256) -;
cd "$tmp/t182"; sha256sum --quiet -c "$parent/target.sha256")
echo "Verified original target configurations and Wilson records"
lean --version
lean Joint.lean |diff -u Joint.log -
if grep -E 'sorry|admit|^axiom ' Joint.lean Joint.log; then exit 1;fi
python -B audit/witness.py "$tmp/t182" |diff -u audit/witness.log -
for x in matrix guards;do python -B "$x.py" "$tmp/t182" |diff -u "$x.log" -; echo "Verified $x";done
for x in color prediction;do python -B "$x.py" |diff -u "$x.log" -;echo "Verified $x";done
(cd "$tmp"; cp "$src/plot.py" "$src/matrix.log" .;python -B plot.py;cmp response.svg "$src/response.svg")
bash jobs.sh "$tmp/t182"
(cd "$tmp/t182";sha256sum -c "$src/joint.sha256")
gzip -dc joint.dat.gz |cmp - "$tmp/t182/joint.dat"
export PYTHONPATH="$tmp/t182:$parent"
for x in joint decimate;do python -B "$x.py" "$tmp/t182" |diff -u "$x.log" -; echo "Verified $x";done
echo 'Verified LAW-0182 joint supplement'
