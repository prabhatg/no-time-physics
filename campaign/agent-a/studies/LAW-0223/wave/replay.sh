#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256 double.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lean Pole.lean |diff -u Pole.log -
python check.py |diff -u check.log -
bash generate.sh >"$tmp/test" 2>"$tmp/cal"
diff -u panels.csv "$tmp/test"
diff -u calibration.log "$tmp/cal"
python score.py |diff -u score.log -
bash mean.sh |diff -u mean.log -
python double.py |diff -u double.log -
echo 'Wave propagation, pole and residue checks passed'
