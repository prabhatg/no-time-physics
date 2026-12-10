#!/bin/sh
set -eu
d=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
p=$1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
a="$d/../opening"
python -B "$d/verify.py" "$p" "$a"
python -B "$d/audit.py" "$p" "$a" "$tmp" > "$tmp/result.txt"
python -B "$d/diagnostic.py" "$a" > "$tmp/diagnostic.txt"
for f in result.txt diagnostic.txt paired.csv per-reading.csv
do
    cmp "$tmp/$f" "$d/$f"
done
cat "$tmp/result.txt"
echo "Independent PROBE-0027 checks passed."
