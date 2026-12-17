#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
(cd ..;sha256sum --quiet -c signed/{design,rare}.sha256)
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
bash make.sh "$d"
python score.py "$d" | diff -u score.log -
python confirm.py "$d" "$d/records.csv" | diff -u confirm.log -
cmp records.csv "$d/records.csv"
echo 'Signed histories, distance scores, raw hashes and confirmation passed'
python plot.py "$d/1275.bin" | diff -u survival.svg -
