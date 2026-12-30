#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
python3 -B --version
python3 -B checks.py --version
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for s in atoms boundarycheck information checks score history kernels echo mathcheck ringcheck electroncheck; do
  python3 -B "$s.py" > "$temp/$s.log"
  diff -u "$s.log" "$temp/$s.log"
done
cp figure.py Xu2b.csv inputs.csv score.py echo.py "$temp/"
(cd "$temp" && python3 -B figure.py)
cmp history.svg "$temp/history.svg"
cmp contrast.svg "$temp/contrast.svg"
echo "Eleven logs and both SVGs reproduced"
if [[ "${1:-}" = "--skip-lean" ]]; then
  echo "Lean omitted in this run. See Work.log and linked Lean run."
else
  lean Work.lean > "$temp/full"
  grep "^.L495\." "$temp/full" > "$temp/proof"
  if grep -q sorryAx "$temp/full"; then exit 1; fi
  diff -u Work.log "$temp/proof"
  echo "50 declarations verified"
fi
