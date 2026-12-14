#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.sh *.py *.lean *.md *.sha256 *.txt *.out "$tmp/"
cd "$tmp"
bash simulate.sh
sha256sum -c MANIFEST.sha256
