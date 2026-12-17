#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
for f in freeze freeze-math boundary-freeze mixed-trace hidden-freeze gate variations rfreeze orbit-freeze minkowski-freeze; do sha256sum -c "$f.sha256"; done
(cd physics && sha256sum -c forecast.sha256)
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
rm -f graphs.csv traces.csv lines.json mixedtraces.csv hidden.csv jets.csv fixed.csv charges.csv
check() {
 python "$1.py" > "$1.fresh"
 diff -u "$1.log" "$1.fresh"
 mv "$1.fresh" "$1.log"
 echo "VERIFIED $1"
}
for f in axis residue lines mixed order physics/check physics/boundary trace159 reverse hidden tuning solver glsm mirror symmetry variations rtest orbits minkowski; do check "$f"; done
for f in graphs.csv traces.csv lines.json mixedtraces.csv hidden.csv jets.csv fixed.csv charges.csv; do cmp "$src/$f" "$f"; done
python certificates.py | diff -u Certificates.lean -
for f in Selection Certificates Gate; do
 lean "$f.lean" | diff -u "$f.log" -
 echo "VERIFIED $f.lean"
done
echo 'VERIFIED LAW-0159 · geometric and residue tests, Z3 and 73 Lean statements. Physical measure unresolved.'
