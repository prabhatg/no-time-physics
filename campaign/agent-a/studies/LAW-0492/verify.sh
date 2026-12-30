#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for s in checks fringes score profile mathcheck opticalcheck recordcheck rawcheck; do
  python3 -B "$s.py" > "$temp/$s.log"
  diff -u "$s.log" "$temp/$s.log"
done
cp *.csv figure.py score.py fringes.py "$temp/"
(cd "$temp" && python3 -B figure.py)
cmp fringes.svg "$temp/fringes.svg"
echo "Eight logs and SVG reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/full"
  grep "^.L492\." "$temp/full" > "$temp/proof"
  if grep -q sorryAx "$temp/full"; then exit 1; fi
  diff -u Work.log "$temp/proof"
  echo "20 declarations verified"
fi
