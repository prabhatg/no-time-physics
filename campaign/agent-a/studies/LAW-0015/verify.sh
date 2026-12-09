#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$(pwd)
sha256sum -c frozen.sha256
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp calibration.json apparatus_settings.json event_meter.py predict.py score.py replay.sh clock-reconstruction.py figure.py check-algebra.py half-gap.smt2 "$work/"
cd "$work"
sh replay.sh
python3 clock-reconstruction.py
python3 check-algebra.py
python3 figure.py
for file in pilot.json forecasts.json observations.json scores.json clock-reconstruction.csv; do
    cmp "$root/$file" "$file"
    sha256sum "$file"
done
test -s figure.png
echo "Clean replay passed, including independent geometry, finite pilot, issued targets and exact half-gap."
