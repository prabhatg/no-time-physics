#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extension.sha256 old.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -B direct.py | diff -u direct.log -
python -B wide.py "$tmp/pairs.txt" | diff -u wide.log -
cmp "$tmp/pairs.txt" wide-pairs.txt
if [[ ${1:-} != --skip-lean ]];then
    bash ../proof.sh DirectBasis | diff -u DirectBasis.log -
fi
echo 'Direct pair and endpoint sums passed'
