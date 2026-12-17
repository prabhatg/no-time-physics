#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp build.sh *.cpp *.py "$d/"
(
cd "$d"
bash build.sh
# Limit concurrent mapped field outputs. Set LAW_JOBS=1 for serial replay.
printf '%s\n' deep extend resolve wide long half fall launch late only fine box step base cut seed radial null | xargs -n1 -P "${LAW_JOBS:-3}" python cases.py >runs
python summary.py >summary.log
)
python compare.py "$d"
