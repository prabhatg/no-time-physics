#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Color.lean|diff -u Color.log -
python color.py|diff -u color.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp panel.py color.py "$tmp"
(cd "$tmp" && python panel.py)|diff -u panel.log -
diff -u panel.csv "$tmp/panel.csv"
echo 'Verified color singlet path moments, split counts, Wilson controls and Poisson panels'
