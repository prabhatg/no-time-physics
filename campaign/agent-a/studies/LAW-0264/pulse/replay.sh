#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++17 -ffp-contract=off -O3 source.cpp -o "$d/test"
"$d/test" | diff -u source.log -
echo 'Finite-band backreaction passed'
