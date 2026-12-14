#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
for i in freeze drift curve map-symmetry; do sha256sum -c "$i.sha256"; done
(cd physics && sha256sum -c forecast.sha256)
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
rm jet.csv symmetry.csv mapsym.csv
check() {
 python "$1.py" | diff -u "$1.log" -
 echo "VERIFIED $1"
}
check drift & j1=$!
check jetreview & j2=$!
check curve & j3=$!
for f in geometry stable certify mathreview normalizer mapsym obstruction physics/audit matching; do check "$f"; done
wait "$j1"
wait "$j2"
wait "$j3"
for table in jet symmetry mapsym; do cmp "$table.csv" "$src/$table.csv"; done
grep '^LN,' dirac.csv | diff -u physics/LN.csv -
python kernel.py | diff -u Certificates.lean -
for f in Selection Certificates; do
 lean "$f.lean" | diff -u "$f.log" -
 echo "VERIFIED $f.lean"
done
echo 'VERIFIED LAW-0158 · 39 Lean statements, both geometry primes, third-prime jet, Z3 and retained tables'
