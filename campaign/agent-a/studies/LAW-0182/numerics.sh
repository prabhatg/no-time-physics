#!/bin/bash
set -euo pipefail
out=$1
bash streams.sh "$out/s182" |diff -u streams.sha256 -
bash fermions.sh "$out/s182" |diff -u fermions.sha256 -
echo "VERIFIED original slabs"
bash long.sh "$out/l182" |diff -u long.sha256 -
python -B score.py "$out/s182" "$out/l182" |diff -u score.log -
echo "VERIFIED slab extension"
bash target.sh "$out/t182" |diff -u target.sha256 -
bash bulk.sh "$out/b182" |diff -u bulk.sha256 -
bash exact.sh "$out/e182" |diff -u exact.sha256 -
python -B phase.py "$out/b182" "$out/e182" "$out/t182" |diff -u phase.log -
echo "VERIFIED B mass, phase and dynamical bulk"
bash extra.sh "$out/x182" |diff -u extra.sha256 -
python -B force.py "$out/e182" "$out/x182" "$out/t182" |diff -u force.log -
python -B bounds.py "$out/l182" "$out/t182" "$out/x182" |diff -u bounds.log -
echo "VERIFIED force and spectral"
bash flow.sh "$out/g182" |diff -u flow-digest.sha256 -
python -B flow.py "$out/g182" |diff -u flow.log -
if [[ ! -d records ]];then python -B records.py write "$out";fi
python -B records.py check "$out"
echo "VERIFIED flow and raw data"
