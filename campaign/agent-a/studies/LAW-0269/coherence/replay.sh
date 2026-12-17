#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c *.sha256
# Each original protocol ended its third line with a single space.
while read -r hash name; do
    test "$(sed '3s/$/ /' "$name"|sha256sum|cut -d' ' -f1)" = "$hash"
done <original.freeze
for i in certify sector noise;do
    python -B "$i.py" |diff -u "$i.log" -
done
echo 'Pair coherence, angular interference and depletion passed'
