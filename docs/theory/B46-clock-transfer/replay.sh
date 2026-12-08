#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
observed=${1:-../../../experiments/T135/observations.csv}
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 replay.py "$observed" "$out"
cmp "$out" scores.csv
echo 'All 24 T135 port comparisons reproduced.'
