#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c prior.sha256 challenge.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
cp audit.py dirac.csv "$dir/"
(cd "$dir" && python3 -B audit.py) | diff -u audit.log -
cmp charges.csv "$dir/charges.csv"
echo "VERIFIED micro, seven Z3 queries and full lower-action table"
