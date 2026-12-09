#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$(pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp design.json predict.py extraction.json score.py replay.sh figure.py "$work/"
cd "$work"
sh replay.sh
python3 figure.py
for file in results.json forecasts.json; do
    cmp "$file" "$root/$file"
    sha256sum "$file"
done
test -s figure.png
echo "Clean replay passed: independent geometry forecasts, fits, endpoint guard and material limit."
