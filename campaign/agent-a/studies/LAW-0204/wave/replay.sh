#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
python form.py |diff -u form.log -
python mean.py |diff -u mean.log -
python probe.py "$d/rows" |diff -u probe.log -
cmp probe.csv "$d/rows"
(python pair.py |diff -u pair.csv -) &
pid=$!
python combined.py |diff -u combined.log -
wait "$pid"
echo 'Verified BD symbol, finite probes and ensemble mean, both exchange rules, continuous loops and joint pair'
