#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sourcefile=()
if [[ $# -gt 0 ]]; then sourcefile=("$(realpath "$1")"); fi
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256 --quiet
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/work"
cd "$tmp/work"
sha256sum -c freeze.sha256
sha256sum -c extension.sha256
if [[ $# -gt 0 ]]; then python model.py "$sourcefile"
else echo 'CONDITIONAL pinned Oxford inputs'; fi
python model.py | diff -u equations.json -
for f in local smooth distinguish test; do
 python "$f.py" | diff -u "$f.log" -
 echo VERIFIED "$f"
done
for f in supports.csv partial.csv bases.csv; do cmp "$f" "$src/$f"; done
lean Local.lean | diff -u Local.log -
(cd audit154 && bash replay.sh "${sourcefile[@]}")
(cd phys154 && python page.py | diff -u page.log - && lean Flat.lean | diff -u Flat.log -)
echo 'VERIFIED LAW-0154 source tables, smoothness, cups, local checks and both internal audits'
