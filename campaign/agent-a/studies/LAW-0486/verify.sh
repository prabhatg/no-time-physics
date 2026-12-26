#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
python3 --version
python3 checks.py --version
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for s in checks machine mathcheck physicalcheck score; do
  python3 "$s.py" > "$temp/$s.log"
  diff -u "$s.log" "$temp/$s.log"
done
cp figure.py inputs.csv "$temp/"
(cd "$temp" && python3 figure.py)
cmp contrast.svg "$temp/contrast.svg"
echo "Five logs and SVG reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/proof"
  diff -u Work.log "$temp/proof"
  echo "14 declarations verified"
fi
