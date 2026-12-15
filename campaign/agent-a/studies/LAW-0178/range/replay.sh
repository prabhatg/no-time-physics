#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --check freeze.sha256
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
if python first.py > "$temp/first.log" 2> "$temp/first.err"; then
    echo 'Expected the original contaminated control to fail' >&2
    exit 1
fi
grep -qx 'AssertionError' "$temp/first.err"
python evaluate.py > "$temp/score.log"
python attack.py > "$temp/attack.log"
if command -v lean >/dev/null; then lean Shape.lean > "$temp/Shape.log"
else /tmp/lean-4.19.0-linux/bin/lean Shape.lean > "$temp/Shape.log"
fi
for log in first score attack Shape; do
    cmp "$log.log" "$temp/$log.log"
done
echo 'Passive incidence reader and adversarial controls reproduced'
