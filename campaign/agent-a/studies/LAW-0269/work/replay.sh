#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.cpp *.py build.sh "$d/"
(cd "$d"; export TMPDIR="$d"; bash build.sh; python reproduce.py)
python check.py "$d"
