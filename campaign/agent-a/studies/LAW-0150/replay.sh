#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest matched'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lean Joint150.lean > "$tmp/lean"
diff -u Joint150.log "$tmp/lean"
echo 'Lean matched'
for name in proof selection/compare; do
 python "$name.py" >"$tmp/test"
 diff -u "$name.log" "$tmp/test"
 echo "$name matched"
done
bash run-core.sh "${1:-certificate}"
echo "LAW-0150 ${1:-certificate} matched"
