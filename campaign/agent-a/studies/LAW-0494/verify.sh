#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for s in checks clocks score fringes transfer mathcheck metriccheck mattercheck sweepcheck; do
  python3 -B "$s.py" > "$temp/$s.log"
  diff -u "$s.log" "$temp/$s.log"
done
cp figure.py Zheng4.csv Xu2a.csv Panda2.csv score.py inputs.csv fringes.py "$temp/"
(cd "$temp" && python3 -B figure.py)
cmp geometry.svg "$temp/geometry.svg"
echo "Nine logs and SVG reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/full"
  grep "^.L494\." "$temp/full" > "$temp/proof"
  if grep -q sorryAx "$temp/full"; then exit 1; fi
  diff -u Work.log "$temp/proof"
  echo "31 declarations verified"
fi
