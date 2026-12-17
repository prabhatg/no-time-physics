#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
args=()
if [[ $# -gt 0 ]]; then args=("$(realpath "$1")"); fi
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/work"
cd "$tmp/work"
bash ox156/replay.sh "${args[@]}"
bash physics156/replay.sh
echo VERIFIED Wilson, topology, ambient surjectivity and slope audit
rm -f wilson.csv planes.csv couplings.csv bases.json exchange.csv
for f in pairing atlas trace strata attack; do
 python "$f.py" | diff -u "$f.log" -
 echo VERIFIED "$f"
done
for f in wilson.csv planes.csv couplings.csv bases.json exchange.csv; do cmp "$src/$f" "$f"; done
python det.py | diff -u Ranks.lean -
for f in Jump Ranks; do lean "$f.lean" | diff -u "$f.log" -; done
bash math156/replay.sh
echo VERIFIED independent full monomial quotients and two quartic traces
echo VERIFIED LAW-0156 with 29 Lean results and 72 modular determinants
