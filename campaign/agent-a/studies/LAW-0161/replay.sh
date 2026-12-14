#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
for f in freeze jump obstruction next align; do sha256sum -c "$f.sha256"; done
(cd geometry && sha256sum -c design.sha256 wall.sha256 escape.sha256)
(cd physics && sha256sum -c design.sha256 ward-extra.sha256 kinetic.sha256)
src=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp -r . "$d/law"
cd "$d/law"
rm -f curves.csv jump.csv Factor.lean
check() {
  python "$1.py" > "$1.fresh"
  diff -u "$1.log" "$1.fresh"
  mv "$1.fresh" "$1.log"
  echo "VERIFIED $1"
}
check transfer
check exact
cmp jump.csv "$src/jump.csv"
check factor
g++ -O3 -std=c++17 conic.cpp -o conic.tmp
check conic
cmp curves.csv "$src/curves.csv"
check align
check mirror
check branch
(cd geometry && check wall)
(cd physics && check audit)
python certify.py > Factor.lean
cmp Factor.lean "$src/Factor.lean"
for f in Branch Factor physics/Kinetic; do
 lean "$f.lean" | diff -u "$f.log" -
 echo "VERIFIED $f.lean"
done
echo 'VERIFIED LAW-0161 · 61 Lean statements, 43 Z3 checks, two Cech orders and conic lift. Physical amplitudes unresolved.'
