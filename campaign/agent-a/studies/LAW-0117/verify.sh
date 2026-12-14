#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.md *.sha256 *.py *.sh Receiver.lean environment.txt "$d/"
cd "$d"
bash simulate.sh
sha256sum -c MANIFEST.sha256
