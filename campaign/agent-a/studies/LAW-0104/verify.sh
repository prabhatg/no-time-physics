#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.json *.cpp *.py *.sh *.md build.txt environment.txt *.lean checks.smt2 *.sha256 distribution.csv "$tmp/"
cd "$tmp"
bash reproduce.sh
sha256sum -c MANIFEST.sha256
