#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256 --quiet
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/work"
cd "$tmp/work"
sha256sum -c freeze.sha256
sha256sum -c gate.sha256
rm -f cohomology.csv veto.csv proton.csv tensors.csv extension.json
for f in model consistency smooth; do
 python "$f.py" | diff -u "$f.log" -
 echo VERIFIED "$f"
done
(cd stable155 && bash replay.sh)
echo VERIFIED stability
python gate.py | diff -u gate.log -
cmp veto.csv "$src/veto.csv"
echo VERIFIED veto
python gate.py filter | diff -u filter.log -
echo VERIFIED filter
for f in cups realize jump; do
 python "$f.py" | diff -u "$f.log" -
 echo VERIFIED "$f"
done
for f in cohomology.csv veto.csv proton.csv tensors.csv extension.json; do cmp "$src/$f" "$f"; done
lean Joined.lean | diff -u Joined.log -
(cd mix155 && bash replay.sh)
(cd phys155 && bash replay.sh)
echo 'VERIFIED LAW-0155 topology, spectrum, gates, tensors, 21 Lean implications, three internal audits'
