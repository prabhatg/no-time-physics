#!/bin/sh
set -eu
source_pdf=
if [ "$#" -ge 1 ] && [ "$1" != '--fetch' ]; then
  source_pdf=$(realpath -- "$1")
fi
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "${1-}" = "--fetch" ]; then
  source_pdf="$work/author.pdf"
  curl -fLsS --retry 2 --max-time 120 https://arxiv.org/pdf/1802.04993v1 -o "$source_pdf"
fi
cd "$here"
sha256sum -c frozen.sha256
for path in predict.py forecast.json score.py score_serialize.py extract.py audit_extraction.py figure.py; do
  cp "$path" "$work/"
done
cd "$work"
python3 predict.py && cmp forecast.json "$here/forecast.json"
if [ "$#" -ge 1 ]; then
  python3 extract.py "$source_pdf" measured
  python3 audit_extraction.py "$source_pdf" measured
  for path in eligible.csv selected.csv extraction.json independent-extraction.json; do
    cmp "measured/$path" "$here/measured/$path"
  done
else
  mkdir measured
  cp "$here/measured/selected.csv" measured/selected.csv
fi
python3 score_serialize.py measured/selected.csv score.json
cmp score.json "$here/score.json"
MPLCONFIGDIR="$work/mpl" python3 figure.py
cmp figure.svg "$here/figure.svg"
echo 'PASS: frozen predictions, released selection, score and figure'
