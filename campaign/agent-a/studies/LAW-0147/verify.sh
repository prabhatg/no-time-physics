#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.lean *.md *.txt *.cpp *.sh *.sha256 p1_independent.out trace.log couplings.csv "$tmp/"
cd "$tmp"
bash simulate.sh
sha256sum -c MANIFEST.sha256
