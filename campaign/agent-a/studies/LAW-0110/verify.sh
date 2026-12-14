#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.md *.sh *.py *.lean *.smt2 *.sha256 initial-solver.log environment.txt "$tmp/"
cd "$tmp"
bash simulate.sh
sha256sum -c MANIFEST.sha256
