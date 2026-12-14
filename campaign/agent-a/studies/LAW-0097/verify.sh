#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp inputs.json *.py *.cpp *.sh *.md *.txt *.lean *.smt2 *.sha256 "$tmp/"
cd "$tmp"
bash reproduce.sh
python figure.py
sha256sum -c MANIFEST.sha256
