#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 frame.sha256 overlap.sha256
lean Tile.lean |diff -u Tile.log -
python check.py |diff -u check.log -
echo 'Verified tile integral, two-residue checks, diagonal lifts and middle boost bounds'
