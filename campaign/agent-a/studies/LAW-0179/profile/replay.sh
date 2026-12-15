#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 second.sha256 final.sha256 hybrid.sha256 sharp.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
function runProfile() {
    python -B "$1.py" "$tmp/$2.jsonl" > "$tmp/$3.log"
    cmp "$tmp/$2.jsonl" "$2.jsonl"
    cmp "$tmp/$3.log" "$3.log"
}
runProfile evaluate raw results
runProfile next unseen unseen
for test in final hybrid sharp; do runProfile "$test" "$test" "$test"; done
python -B guards.py | diff -u guards.log -
echo 'Profile review reproduced'
