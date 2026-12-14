#!/bin/sh
# Run from LAW-0149 with the LAW-0147 audit directory on PYTHONPATH.
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp top.py shape.cpp sense.cpp controls.inc lift.inc cochain.hpp basis.txt "$work"
(
  cd "$work"
  python3 top.py >top.log
  for c in shape sense; do
    g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$c.cpp" -o "$c"
    "./$c" >"$c.log"
  done
)
for c in top shape sense; do diff -u "$c.log" "$work/$c.log"; done
python3 sense_check.py >"$work/sense_check.log"
diff -u sense_check.log "$work/sense_check.log"
echo 'shape jets and all 13 polarizations replayed'
