#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.md *.sha256 *.lean *.smt2 *.py *.sh environment.txt initial.log "$tmp/"
cd "$tmp"
bash simulate.sh
sha256sum -c MANIFEST.sha256
