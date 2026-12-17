#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256
lean Stability.lean |diff -u lean.log -
python stability.py |diff -u stability.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math model.cpp -o "$d/model"
for L in 384 512 768;do
 mkdir -p "$d/$L"
 for n in 128 256;do python ladder.py "$L" "$n" "$d/$L" >"$d/$L/$n";done
 python mesh.py "$L" | "$d/model" "$L" "$d/$L"
done
python check.py "$d" >"$d/table" 2>"$d/details" || { tail "$d/details";exit 1; }
diff -u cert.csv "$d/table"
python score.py|diff -u scores.csv -
# Falsify a proposed finite-volume energy and require rejection.
sed -i '1s/1\.99939/1.79939/' "$d/384/256"
if python check.py "$d" >"$d/out" 2>"$d/bad";then exit 1;fi
grep 'AssertionError' "$d/bad"
echo 'Verified 60 pair poles, 30 charge comparisons and the strength and zone-edge controls.'
