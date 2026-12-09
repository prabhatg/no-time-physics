#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$(pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp settings.json forecasts.json forecast.py apparatus.py score.py replay.sh energy.py figure.py "$work/"
cd "$work"
./replay.sh
python3 energy.py
python3 figure.py
for file in forecasts.json records.json scores.csv energy.csv reset.json; do
    cmp "$root/$file" "$file"
    sha256sum "$file"
done
test -s figure.png
echo "Clean replay passed: complete issued records, analytical forecasts, scores and energy ledgers."
