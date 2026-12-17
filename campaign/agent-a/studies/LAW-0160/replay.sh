#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
for f in freeze double correction full-design inputs; do sha256sum -c "$f.sha256"; done
(cd physics && sha256sum -c forecast.sha256 boundary-design.sha256)
(cd geometry && sha256sum -c design.sha256 deck-design.sha256 deck-extra.sha256)
src=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp -r . "$d/law"
cd "$d/law"
rm -f indices.csv Residue.lean Separable.lean
check() {
 python "$1.py" > "$2.fresh"
 diff -u "$2.log" "$2.fresh"
 mv "$2.fresh" "$2.log"
 echo "VERIFIED $1"
}
check ward ward
cmp indices.csv "$src/indices.csv"
(cd physics && check audit audit)
(cd geometry && check tetra exact && check deck deck)
for p in 10009 10039; do
 for a in x y; do
   python flags.py "$p" "$a"
   python pole.py "$p" "$a" > "$a$p.fresh"
   diff -u "$a$p.log" "$a$p.fresh"
   mv "$a$p.fresh" "$a$p.log"
   echo "VERIFIED $a$p"
 done
done
check score score
check full full
for f in Ward geometry/Pair Residue Separable; do
 cmp "$f.lean" "$src/$f.lean"
 lean "$f.lean" | diff -u "$f.log" -
 echo "VERIFIED $f.lean"
done
echo 'VERIFIED LAW-0160 · 85 Lean statements, 39 Z3 queries, both primes and orientations. Physical scope in README.md.'
