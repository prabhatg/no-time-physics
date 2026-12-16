#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
bash run.sh "$d"|diff -u D.csv -
python rate.py |diff -u rate.log -
echo 'Verified finite binding exponents, Richardson intervals and independent slope predictions'
