#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/study"
cd "$tmp/study"
rm -f ./*.csv
check() { python "$1.py" | diff -u "$1.log" -; }
check choices & first=$!
check direct & second=$!
for f in selection challenge screen geometry stable census trace residue dimension bound rate; do
 check "$f"
 echo "VERIFIED $f"
done
wait "$first"
wait "$second"
for f in choices direct dirac wilson; do cmp "$src/$f.csv" "$f.csv"; done
echo 'VERIFIED two direct reduction tests and four CSV tables'
python certificates.py | diff -u Tests.lean -
for f in Coverage Tests Flavor; do
 lean "$f.lean" | diff -u "$f.log" -
 echo "VERIFIED $f.lean"
done
echo 'VERIFIED LAW-0157 replay · 68 Lean statements · physical lifetime unresolved'
