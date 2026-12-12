#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.sh *.py *.md *.lean *.smt2 *.sha256 *.json distribution.csv cases.csv environment.txt "$tmp/"
cd "$tmp"
bash simulate.sh
bash finish.sh
sha256sum -c MANIFEST.sha256
