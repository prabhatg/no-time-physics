#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp benchmark.json candidate64.json inputs.json *.py *.sh *.md *.txt *.lean *.smt2 *.sha256 "$tmp/"
cd "$tmp"
bash reproduce.sh
sha256sum -c MANIFEST.sha256
