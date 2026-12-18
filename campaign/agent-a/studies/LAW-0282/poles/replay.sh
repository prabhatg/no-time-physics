#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --check design.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 poles.py > "$tmp/poles.log"
diff -u poles.log "$tmp/poles.log"
cat "$tmp/poles.log"
if [[ ${1:-} != --skip-lean ]]; then
  bash ../proof.sh Pole > "$tmp/lean.log"
  diff -u lean.log "$tmp/lean.log"
  cat "$tmp/lean.log"
fi
