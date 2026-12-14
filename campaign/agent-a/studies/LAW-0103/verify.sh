#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.json *.cpp *.py *.sh *.md build.txt environment.txt *.lean *.smt2 *.sha256 cosmos.csv distribution.csv "$tmp/"
cd "$tmp"
rm -f rates.py
bash reproduce.sh
sha256sum -c MANIFEST.sha256
